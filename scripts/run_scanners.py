#!/usr/bin/env python3
"""Safe, explicit-authorization scanner runner for AI Security Engineer."""

import argparse
import json
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

SECRET_ASSIGN_RE = re.compile(
    r"(?i)(api[_-]?key|secret|token|password|passwd|authorization)\s*[:=]\s*['\"]?[^\s'\";]+['\"]?"
)
BEARER_RE = re.compile(r"(?i)(bearer\s+)[a-z0-9._\-+/=]+")
URL_USERINFO_RE = re.compile(r"(https?://)([^/@\s]+@)")
SENSITIVE_QUERY_KEYS = {
    "token",
    "access_token",
    "api_key",
    "apikey",
    "key",
    "secret",
    "password",
    "passwd",
    "auth",
}


@dataclass(frozen=True)
class ToolSpec:
    tool_id: str
    executables: List[str]
    category: str  # "static_local" | "network_dynamic"
    network_capable: bool
    supported_for_execution: bool


TOOL_CATALOG: Dict[str, ToolSpec] = {
    "semgrep": ToolSpec("semgrep", ["semgrep"], "static_local", True, True),
    "gitleaks": ToolSpec("gitleaks", ["gitleaks"], "static_local", False, True),
    "trivy": ToolSpec("trivy", ["trivy"], "static_local", True, True),
    "checkov": ToolSpec("checkov", ["checkov"], "static_local", False, True),
    "npm_audit": ToolSpec("npm_audit", ["npm"], "static_local", True, True),
    "pip_audit": ToolSpec("pip_audit", ["pip-audit"], "static_local", True, True),
    "firebase_emulator": ToolSpec("firebase_emulator", ["firebase"], "static_local", False, False),
    "owasp_zap": ToolSpec("owasp_zap", ["zap.sh", "zaproxy"], "network_dynamic", True, False),
    "nuclei": ToolSpec("nuclei", ["nuclei"], "network_dynamic", True, False),
    "playwright": ToolSpec("playwright", ["playwright"], "network_dynamic", True, False),
    "mobsf": ToolSpec("mobsf", ["mobsf"], "static_local", False, False),
    "owasp_dependency_check": ToolSpec(
        "owasp_dependency_check", ["dependency-check", "dependency-check.sh"], "static_local", True, False
    ),
}


def redact_url(url: str) -> str:
    """Redact userinfo and sensitive query parameters from a URL."""
    parsed = urlparse(url)
    netloc = parsed.netloc
    if "@" in netloc:
        netloc = "[REDACTED]@" + netloc.split("@", 1)[1]
    query_pairs = parse_qsl(parsed.query, keep_blank_values=True)
    redacted_pairs = [
        (k, "[REDACTED]" if k.lower() in SENSITIVE_QUERY_KEYS else v)
        for k, v in query_pairs
    ]
    return urlunparse(parsed._replace(netloc=netloc, query=urlencode(redacted_pairs)))


def redact_output(text: str) -> str:
    """Redact secrets, bearer tokens, URL userinfo, and sensitive query params."""
    text = URL_USERINFO_RE.sub(r"\1[REDACTED]@", text)
    text = BEARER_RE.sub(r"\1[REDACTED]", text)
    text = SECRET_ASSIGN_RE.sub(r"\1=[REDACTED]", text)
    for key in SENSITIVE_QUERY_KEYS:
        text = re.sub(rf"(?i)({key}=)[^&\s'\"]+", r"\1[REDACTED]", text)
    return text


def find_executable(spec: ToolSpec) -> Optional[str]:
    for exe in spec.executables:
        found = shutil.which(exe)
        if found:
            return found
    return None


def get_inventory() -> Dict[str, Dict[str, object]]:
    return {
        tool_id: {
            "category": spec.category,
            "network_capable": spec.network_capable,
            "supported_for_execution": spec.supported_for_execution,
            "available": find_executable(spec) is not None,
        }
        for tool_id, spec in TOOL_CATALOG.items()
    }


def validate_url(url: str) -> Tuple[bool, str]:
    try:
        parsed = urlparse(url)
        port = parsed.port
    except ValueError:
        return False, "Malformed URL or invalid port."
    if parsed.scheme not in ("http", "https") or not parsed.netloc or not parsed.hostname:
        return False, "Malformed URL; http/https scheme and host required."
    if port is not None and (port < 1 or port > 65535):
        return False, "Invalid URL port."
    if parsed.username or parsed.password:
        return False, "URL userinfo credentials are not permitted."
    for k, _ in parse_qsl(parsed.query, keep_blank_values=True):
        if k.lower() in SENSITIVE_QUERY_KEYS:
            return False, "Credential-bearing query parameters are not permitted in scan targets."
    return True, ""


def _normalize_url_key(url: str) -> Tuple[str, str, int, str, Tuple[Tuple[str, str], ...]]:
    parsed = urlparse(url)
    scheme = parsed.scheme.lower()
    host = (parsed.hostname or "").lower()
    port = parsed.port or (443 if scheme == "https" else 80)
    path = parsed.path.rstrip("/")
    query = tuple(sorted(parse_qsl(parsed.query, keep_blank_values=True)))
    return (scheme, host, port, path, query)


def is_loopback_url(url: str) -> bool:
    host = (urlparse(url).hostname or "").lower()
    return host in ("localhost", "127.0.0.1", "::1")


def build_tool_command(
    tool_id: str,
    exe: str,
    target: str,
    emulator_config: Optional[str] = None,
    emulator_test_cmd: Optional[str] = None,
) -> Tuple[Optional[List[str]], Optional[str], Optional[str]]:
    """Return (cmd_args, cwd, error_reason) for a supported tool."""
    if tool_id in ("semgrep", "gitleaks", "trivy", "checkov", "npm_audit", "pip_audit", "firebase_emulator"):
        path = Path(target).resolve()
        if not path.is_dir():
            return None, None, "Local target must be an existing directory."
        cwd = str(path)
        if tool_id == "semgrep":
            return [exe, "--config", "auto", "--quiet", cwd], cwd, None
        if tool_id == "gitleaks":
            return [exe, "detect", "--no-git", "--source", cwd], cwd, None
        if tool_id == "trivy":
            return [exe, "fs", "--quiet", cwd], cwd, None
        if tool_id == "checkov":
            return [exe, "-d", cwd], cwd, None
        if tool_id == "npm_audit":
            return [exe, "audit", "--json"], cwd, None
        if tool_id == "pip_audit":
            return [exe, "--format", "json"], cwd, None
        if tool_id == "firebase_emulator":
            if not emulator_config or not emulator_test_cmd:
                return None, None, "Firebase Emulator requires explicit --emulator-config and --emulator-test-cmd."
            cfg = Path(emulator_config).resolve()
            if not cfg.is_file():
                return None, None, "Firebase --emulator-config must be an existing file."
            return [exe, "emulators:exec", "--config", str(cfg), "--only", "firestore", emulator_test_cmd], cwd, None

    if tool_id == "owasp_zap":
        return [exe, "-quickurl", target], None, None
    if tool_id == "nuclei":
        return [exe, "-u", target], None, None
    if tool_id == "playwright":
        return [exe, "test"], None, None

    return None, None, "Unsupported tool command builder."


def run_tool(
    tool_id: str,
    target: str,
    dry_run: bool,
    authorized_target: Optional[str] = None,
    scope: Optional[str] = None,
    target_env: Optional[str] = None,
    production_authorized: bool = False,
    network_authorized: bool = False,
    timeout_sec: int = 120,
    emulator_config: Optional[str] = None,
    emulator_test_cmd: Optional[str] = None,
) -> Dict[str, object]:
    if timeout_sec < 1 or timeout_sec > 3600:
        return {"tool": tool_id, "status": "blocked", "reason": "Timeout must be between 1 and 3600 seconds."}

    spec = TOOL_CATALOG.get(tool_id)
    if not spec:
        return {"tool": tool_id, "status": "skipped", "reason": "Unknown tool ID."}

    if not spec.supported_for_execution:
        return {"tool": tool_id, "status": "skipped", "reason": "Execution recipe unsupported/unverified."}

    exe = find_executable(spec)
    if not exe:
        return {"tool": tool_id, "status": "unavailable", "reason": "Executable not found in PATH."}

    if spec.category == "network_dynamic":
        ok, err = validate_url(target)
        if not ok:
            return {"tool": tool_id, "status": "blocked", "reason": err}
        if not authorized_target or not scope or not scope.strip():
            return {
                "tool": tool_id,
                "status": "blocked",
                "reason": "Network/dynamic tool requires --authorized-target and nonempty --scope.",
            }
        ok_auth, err_auth = validate_url(authorized_target)
        if not ok_auth:
            return {"tool": tool_id, "status": "blocked", "reason": f"Authorized target invalid: {err_auth}"}
        if _normalize_url_key(target) != _normalize_url_key(authorized_target):
            return {
                "tool": tool_id,
                "status": "blocked",
                "reason": "Target does not match --authorized-target (scheme, host, port, or path mismatch).",
            }
        resolved_env = target_env or ("local" if is_loopback_url(target) else None)
        if not resolved_env:
            return {
                "tool": tool_id,
                "status": "blocked",
                "reason": "Non-loopback network target requires explicit --target-env (staging|production).",
            }
        if resolved_env == "local" and not is_loopback_url(target):
            return {
                "tool": tool_id,
                "status": "blocked",
                "reason": "Non-loopback URL cannot use target_env='local'; specify 'staging' or 'production'.",
            }
    else:
        resolved_env = target_env or ("local" if Path(target).resolve().is_dir() else None)
        if not resolved_env:
            return {"tool": tool_id, "status": "skipped", "reason": "Local target must be an existing directory."}

    if resolved_env == "production" and not production_authorized:
        return {
            "tool": tool_id,
            "status": "blocked",
            "reason": "Production target requires explicit --production-authorized confirmation.",
        }

    if spec.network_capable and not network_authorized:
        return {
            "tool": tool_id,
            "status": "blocked",
            "reason": "Network-capable tool requires explicit --network-authorized confirmation.",
        }

    cmd, cwd, err = build_tool_command(tool_id, exe, target, emulator_config, emulator_test_cmd)
    if err or not cmd:
        return {"tool": tool_id, "status": "skipped", "reason": err or "Invalid command configuration."}

    sanitized_cmd = [redact_output(part) for part in cmd]
    if dry_run:
        return {
            "tool": tool_id,
            "status": "skipped",
            "dry_run": True,
            "command": sanitized_cmd,
            "cwd": cwd,
            "reason": "Dry-run mode; planned command not executed.",
        }

    try:
        proc = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=timeout_sec,
            shell=False,
        )
        return {
            "tool": tool_id,
            "status": "executed" if proc.returncode == 0 else "failed",
            "exit_code": proc.returncode,
            "stdout": redact_output(proc.stdout[:1000]),
            "stderr": redact_output(proc.stderr[:1000]),
        }
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"tool": tool_id, "status": "failed", "reason": redact_output(str(exc))}


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Safe security scanner runner (defaults to inventory/non-executing)."
    )
    parser.add_argument("--inventory", action="store_true", help="List tool availability (default).")
    parser.add_argument("--tools", nargs="+", help="Explicit tool IDs to run or dry-run.")
    parser.add_argument("--target", default=".", help="Local directory path or authorized URL.")
    parser.add_argument("--dry-run", action="store_true", help="Show planned commands without executing.")
    parser.add_argument("--execute", action="store_true", help="Execute selected tools.")
    parser.add_argument("--authorized-target", help="Explicitly authorized target URL for dynamic tools.")
    parser.add_argument("--scope", help="Defined scope description for dynamic/authorized testing.")
    parser.add_argument(
        "--target-env",
        choices=["local", "staging", "production"],
        default=None,
        help="Target environment (required for non-loopback network targets).",
    )
    parser.add_argument("--production-authorized", action="store_true", help="Explicit production approval.")
    parser.add_argument("--network-authorized", action="store_true", help="Explicit network-access approval.")
    parser.add_argument("--emulator-config", help="Path to firebase.json for Firebase Emulator.")
    parser.add_argument("--emulator-test-cmd", help="Explicit test command for Firebase Emulator.")
    parser.add_argument("--timeout", type=int, default=120, help="Per-tool timeout in seconds (1-3600).")
    args = parser.parse_args()

    if not args.tools or (not args.dry_run and not args.execute):
        print(json.dumps({"inventory": get_inventory()}, indent=2))
        return

    results = [
        run_tool(
            tool_id=t,
            target=args.target,
            dry_run=args.dry_run or not args.execute,
            authorized_target=args.authorized_target,
            scope=args.scope,
            target_env=args.target_env,
            production_authorized=args.production_authorized,
            network_authorized=args.network_authorized,
            timeout_sec=args.timeout,
            emulator_config=args.emulator_config,
            emulator_test_cmd=args.emulator_test_cmd,
        )
        for t in args.tools
    ]
    print(json.dumps({"results": results}, indent=2))


if __name__ == "__main__":
    main()
