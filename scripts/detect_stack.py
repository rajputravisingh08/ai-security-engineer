#!/usr/bin/env python3
"""Detect project technology stack, provider evidence, and available CLI tools (read-only)."""

import argparse
import json
import shutil
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Dict, List, Set

sys.path.insert(0, str(Path(__file__).resolve().parent))
from provider_registry import (  # noqa: E402
    CapabilityCheck,
    CapabilityState,
    CheckMode,
    CredentialState,
    DetectionEvidence,
    ProviderAdapter,
    ProviderRegistry,
    ProviderReport,
)

MAX_READ_BYTES = 256 * 1024

IGNORE_DIRS: Set[str] = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    "dist",
    "build",
    ".next",
    ".dart_tool",
    "target",
}

EXTENSION_LANGUAGES: Dict[str, str] = {
    ".py": "Python",
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".go": "Go",
    ".java": "Java",
    ".kt": "Kotlin",
    ".swift": "Swift",
    ".dart": "Dart",
    ".php": "PHP",
    ".cs": "C#/.NET",
    ".rb": "Ruby",
    ".rs": "Rust",
}

MANIFEST_STACKS: Dict[str, str] = {
    "package.json": "Node.js",
    "requirements.txt": "Python (pip)",
    "pyproject.toml": "Python (pyproject)",
    "pubspec.yaml": "Flutter/Dart",
    "go.mod": "Go",
    "pom.xml": "Java (Maven)",
    "build.gradle": "Android/Java (Gradle)",
    "build.gradle.kts": "Android/Kotlin (Gradle)",
    "Podfile": "iOS (CocoaPods)",
    "Package.swift": "Swift Package",
    "composer.json": "PHP (Composer)",
}

INFRA_MARKERS: Dict[str, str] = {
    "Dockerfile": "Docker",
    "docker-compose.yml": "Docker Compose",
    "docker-compose.yaml": "Docker Compose",
    "firebase.json": "Firebase",
    "nginx.conf": "Nginx",
    ".htaccess": "Apache",
    "terraform.tf": "Terraform",
    "serverless.yml": "Serverless/AWS",
}

SECURITY_TOOLS: Dict[str, List[str]] = {
    "semgrep": ["semgrep"],
    "gitleaks": ["gitleaks"],
    "trivy": ["trivy"],
    "owasp_zap": ["zap.sh", "zaproxy"],
    "nuclei": ["nuclei"],
    "mobsf": ["mobsf"],
    "npm_audit": ["npm"],
    "pip_audit": ["pip-audit"],
    "checkov": ["checkov"],
    "playwright": ["playwright"],
    "owasp_dependency_check": ["dependency-check", "dependency-check.sh"],
    "firebase_emulator": ["firebase"],
}

NODE_FRAMEWORKS: Dict[str, str] = {
    "react": "React",
    "next": "Next.js",
    "vue": "Vue",
    "@angular/core": "Angular",
    "express": "Express",
    "@nestjs/core": "NestJS",
    "react-native": "React Native",
}

PYTHON_FRAMEWORKS: Dict[str, str] = {
    "django": "Django",
    "flask": "Flask",
    "fastapi": "FastAPI",
}

EXACT_DB_PACKAGES: Dict[str, str] = {
    "pg": "PostgreSQL",
    "pg-pool": "PostgreSQL",
    "postgres": "PostgreSQL",
    "pg-promise": "PostgreSQL",
    "psycopg": "PostgreSQL",
    "psycopg2": "PostgreSQL",
    "psycopg2-binary": "PostgreSQL",
    "asyncpg": "PostgreSQL",
    "mysql": "MySQL",
    "mysql2": "MySQL",
    "pymysql": "MySQL",
    "mongodb": "MongoDB",
    "mongoose": "MongoDB",
    "pymongo": "MongoDB",
    "sqlite3": "SQLite",
    "better-sqlite3": "SQLite",
    "redis": "Redis",
    "ioredis": "Redis",
    "firebase": "Firebase",
    "firebase-admin": "Firebase",
    "@supabase/supabase-js": "Supabase",
    "supabase": "Supabase",
}


def _safe_read_text(path: Path) -> str:
    try:
        with path.open("rb") as fh:
            data = fh.read(MAX_READ_BYTES)
        return data.decode("utf-8", errors="ignore")
    except OSError:
        return ""


def _iter_safe_files(root: Path) -> List[Path]:
    files: List[Path] = []
    resolved_root = root.resolve()
    for path in root.rglob("*"):
        if path.is_symlink():
            continue
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        try:
            if resolved_root not in path.resolve().parents and path.resolve() != resolved_root:
                continue
        except OSError:
            continue
        if path.is_file():
            files.append(path)
    return files


def _parse_python_req_token(line: str) -> str:
    stripped = line.strip()
    if not stripped or stripped.startswith("#"):
        return ""
    token = stripped
    for sep in ("==", "~=", ">=", "<=", "!=", "[", ";", " "):
        token = token.split(sep, 1)[0]
    return token.strip().strip('"\'')


class PostgresAdapter(ProviderAdapter):
    provider_id = "postgresql"
    category = "database"

    def detect(self, project_root: Path) -> List[DetectionEvidence]:
        evidence: List[DetectionEvidence] = []
        pg_node_pkgs = {"pg", "pg-pool", "postgres", "pg-promise"}
        pg_py_pkgs = ("psycopg", "psycopg2", "psycopg2-binary", "asyncpg")
        for f in _iter_safe_files(project_root):
            if f.name == "package.json":
                try:
                    data = json.loads(_safe_read_text(f))
                except json.JSONDecodeError:
                    continue
                if isinstance(data, dict):
                    deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
                    matched = [p for p in pg_node_pkgs if p in deps]
                    if matched:
                        evidence.append(
                            DetectionEvidence(
                                source_path=f.relative_to(project_root).as_posix(),
                                matched_pattern=", ".join(sorted(matched)),
                                confidence="high",
                                rationale="Exact PostgreSQL driver package declared in package.json.",
                            )
                        )
            elif f.name in ("requirements.txt", "pyproject.toml"):
                for line in _safe_read_text(f).lower().splitlines():
                    pkg_token = _parse_python_req_token(line)
                    if pkg_token in pg_py_pkgs:
                        evidence.append(
                            DetectionEvidence(
                                source_path=f.relative_to(project_root).as_posix(),
                                matched_pattern=pkg_token,
                                confidence="high",
                                rationale="Exact PostgreSQL Python driver declared in manifest.",
                            )
                        )
        return evidence

    def evaluate(self, project_root: Path, available_tools: Dict[str, bool]) -> ProviderReport:
        ev = self.detect(project_root)
        return ProviderReport(
            provider_id=self.provider_id,
            category=self.category,
            capability_state=CapabilityState.PARTIALLY_SUPPORTED if ev else CapabilityState.UNAVAILABLE,
            credential_state=CredentialState.UNKNOWN,
            evidence=ev,
            checks=[
                CapabilityCheck(
                    check_id="db-static-sql-review",
                    description="Static review of SQL parameterization and role config",
                    mode=CheckMode.STATIC_CONFIG,
                    state=CapabilityState.SUPPORTED,
                )
            ],
            limitations=["Live PostgreSQL server inspection is NOT TESTED without authorized connection."],
        )


class FirebaseAdapter(ProviderAdapter):
    provider_id = "firebase"
    category = "database_storage_backend"

    def detect(self, project_root: Path) -> List[DetectionEvidence]:
        evidence: List[DetectionEvidence] = []
        for f in _iter_safe_files(project_root):
            if f.name in ("firebase.json", "firestore.rules", "database.rules.json", "storage.rules"):
                evidence.append(
                    DetectionEvidence(
                        source_path=f.relative_to(project_root).as_posix(),
                        matched_pattern=f.name,
                        confidence="high",
                        rationale="Firebase configuration or security rules file present.",
                    )
                )
        return evidence

    def evaluate(self, project_root: Path, available_tools: Dict[str, bool]) -> ProviderReport:
        ev = self.detect(project_root)
        emu_avail = available_tools.get("firebase_emulator", False)
        return ProviderReport(
            provider_id=self.provider_id,
            category=self.category,
            capability_state=CapabilityState.PARTIALLY_SUPPORTED if ev else CapabilityState.UNAVAILABLE,
            credential_state=CredentialState.NOT_REQUIRED,
            evidence=ev,
            checks=[
                CapabilityCheck(
                    check_id="firebase-static-rules",
                    description="Static review of Firestore/RTDB/Storage rules",
                    mode=CheckMode.STATIC_CONFIG,
                    state=CapabilityState.SUPPORTED,
                ),
                CapabilityCheck(
                    check_id="firebase-emulator-tests",
                    description="Firebase Emulator Suite rules testing",
                    mode=CheckMode.DYNAMIC_PROVIDER,
                    state=CapabilityState.UNAVAILABLE if not emu_avail else CapabilityState.PARTIALLY_SUPPORTED,
                    required_tools=["firebase_emulator"],
                    limitations="Requires explicit emulator config and test suite.",
                ),
            ],
            limitations=["Production Firebase project inspection requires explicit authorization."],
        )


class S3StorageAdapter(ProviderAdapter):
    provider_id = "aws_s3"
    category = "storage"

    def detect(self, project_root: Path) -> List[DetectionEvidence]:
        evidence: List[DetectionEvidence] = []
        for f in _iter_safe_files(project_root):
            if f.name in ("package.json", "requirements.txt", "pyproject.toml"):
                text = _safe_read_text(f).lower()
                if "@aws-sdk/client-s3" in text or "boto3" in text:
                    evidence.append(
                        DetectionEvidence(
                            source_path=f.relative_to(project_root).as_posix(),
                            matched_pattern="@aws-sdk/client-s3 or boto3",
                            confidence="medium",
                            rationale="AWS S3 SDK declared in manifest; bucket usage inferred.",
                        )
                    )
        return evidence

    def evaluate(self, project_root: Path, available_tools: Dict[str, bool]) -> ProviderReport:
        ev = self.detect(project_root)
        return ProviderReport(
            provider_id=self.provider_id,
            category=self.category,
            capability_state=CapabilityState.PARTIALLY_SUPPORTED if ev else CapabilityState.UNAVAILABLE,
            credential_state=CredentialState.UNKNOWN,
            evidence=ev,
            checks=[
                CapabilityCheck(
                    check_id="s3-static-presign-review",
                    description="Static review of presigned URL and object-key scoping",
                    mode=CheckMode.STATIC_CONFIG,
                    state=CapabilityState.SUPPORTED,
                )
            ],
            limitations=["Live AWS S3 bucket ACL/IAM policy inspection is NOT TESTED."],
        )


class CloudflareCdnAdapter(ProviderAdapter):
    provider_id = "cloudflare_cdn"
    category = "cdn"

    def detect(self, project_root: Path) -> List[DetectionEvidence]:
        evidence: List[DetectionEvidence] = []
        files = _iter_safe_files(project_root)
        names = {f.name for f in files}
        has_wrangler = "wrangler.toml" in names or "wrangler.jsonc" in names
        for f in files:
            if f.name == "cloudflare-cache.json" or (f.name == "_headers" and has_wrangler):
                evidence.append(
                    DetectionEvidence(
                        source_path=f.relative_to(project_root).as_posix(),
                        matched_pattern=f.name,
                        confidence="medium",
                        rationale="Cloudflare CDN/cache configuration corroborated by provider marker.",
                    )
                )
        return evidence

    def evaluate(self, project_root: Path, available_tools: Dict[str, bool]) -> ProviderReport:
        ev = self.detect(project_root)
        return ProviderReport(
            provider_id=self.provider_id,
            category=self.category,
            capability_state=CapabilityState.PARTIALLY_SUPPORTED if ev else CapabilityState.UNAVAILABLE,
            credential_state=CredentialState.UNKNOWN,
            evidence=ev,
            checks=[
                CapabilityCheck(
                    check_id="cdn-static-cache-headers",
                    description="Static review of Cache-Control and private-content headers",
                    mode=CheckMode.STATIC_CONFIG,
                    state=CapabilityState.SUPPORTED,
                )
            ],
            limitations=["Live Cloudflare edge cache/purge behavior is NOT TESTED."],
        )


def build_default_registry() -> ProviderRegistry:
    reg = ProviderRegistry()
    reg.register(PostgresAdapter())
    reg.register(FirebaseAdapter())
    reg.register(S3StorageAdapter())
    reg.register(CloudflareCdnAdapter())
    return reg


def _scan_package_json(path: Path, frameworks: Set[str], databases: Set[str]) -> None:
    text = _safe_read_text(path)
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return
    if not isinstance(data, dict):
        return
    deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
    for pkg, label in NODE_FRAMEWORKS.items():
        if pkg in deps:
            frameworks.add(label)
    for pkg in deps:
        low = str(pkg).lower()
        if low in EXACT_DB_PACKAGES:
            databases.add(EXACT_DB_PACKAGES[low])


def _scan_text_manifest(path: Path, frameworks: Set[str], databases: Set[str]) -> None:
    text = _safe_read_text(path).lower()
    for line in text.splitlines():
        token = _parse_python_req_token(line)
        if not token:
            continue
        if token in PYTHON_FRAMEWORKS:
            frameworks.add(PYTHON_FRAMEWORKS[token])
        if token in EXACT_DB_PACKAGES:
            databases.add(EXACT_DB_PACKAGES[token])


def detect_stack(root: Path) -> Dict[str, List[str]]:
    """Walk the project root to identify languages, frameworks, databases, and infra."""
    languages: Set[str] = set()
    manifests: Set[str] = set()
    frameworks: Set[str] = set()
    databases: Set[str] = set()
    cloud_infra: Set[str] = set()

    for path in _iter_safe_files(root):
        rel = path.relative_to(root).as_posix()
        name = path.name

        if name in MANIFEST_STACKS:
            manifests.add(MANIFEST_STACKS[name])
        if name in INFRA_MARKERS:
            cloud_infra.add(INFRA_MARKERS[name])
        if rel.startswith(".github/workflows/"):
            cloud_infra.add("GitHub Actions CI/CD")
        if name in ("firestore.rules", "database.rules.json"):
            databases.add("Firebase Firestore/RTDB")
        if rel == "supabase/config.toml":
            databases.add("Supabase")

        if name == "package.json":
            _scan_package_json(path, frameworks, databases)
        elif name in ("requirements.txt", "pyproject.toml"):
            _scan_text_manifest(path, frameworks, databases)

        lang = EXTENSION_LANGUAGES.get(path.suffix.lower())
        if lang:
            languages.add(lang)

    return {
        "languages": sorted(languages),
        "manifests": sorted(manifests),
        "frameworks": sorted(frameworks),
        "databases": sorted(databases),
        "cloud_infra": sorted(cloud_infra),
    }


def detect_available_tools() -> Dict[str, bool]:
    """Check which security and ecosystem CLI tools are available in PATH."""
    return {
        tool: any(shutil.which(cmd) is not None for cmd in cmds)
        for tool, cmds in SECURITY_TOOLS.items()
    }


def collect_unknown_providers(
    resolved: Path,
    stack: Dict[str, List[str]],
    reports: List[ProviderReport],
) -> List[Dict[str, object]]:
    unknown_or_ambiguous: List[Dict[str, object]] = []
    known_ids = {r.provider_id for r in reports}
    db_evidence: Dict[str, List[DetectionEvidence]] = {}
    for f in _iter_safe_files(resolved):
        rel = f.relative_to(resolved).as_posix()
        if f.name == "package.json":
            try:
                data = json.loads(_safe_read_text(f))
            except json.JSONDecodeError:
                data = None
            if isinstance(data, dict):
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
                for pkg in deps:
                    low = str(pkg).lower()
                    if low in EXACT_DB_PACKAGES:
                        db_evidence.setdefault(EXACT_DB_PACKAGES[low], []).append(
                            DetectionEvidence(rel, low, "high", "Exact database package in package.json.")
                        )
        elif f.name in ("requirements.txt", "pyproject.toml"):
            for line in _safe_read_text(f).lower().splitlines():
                tok = _parse_python_req_token(line)
                if tok in EXACT_DB_PACKAGES:
                    db_evidence.setdefault(EXACT_DB_PACKAGES[tok], []).append(
                        DetectionEvidence(rel, tok, "high", "Exact database package in Python manifest.")
                    )
        elif rel == "supabase/config.toml":
            db_evidence.setdefault("Supabase", []).append(
                DetectionEvidence(
                    rel,
                    "supabase/config.toml",
                    "high",
                    "Supabase project configuration marker identifies the database platform; provider checks were not run.",
                )
            )

    for db in stack["databases"]:
        if db.lower() not in known_ids and "firebase" not in db.lower():
            unknown_or_ambiguous.append(
                asdict(
                    ProviderRegistry.unknown_or_ambiguous(
                        provider_id=db.lower().replace(" ", "_"),
                        category="database",
                        evidence=db_evidence.get(db, []),
                        reason=f"Detected '{db}' via manifest, but no dedicated provider adapter is implemented.",
                    )
                )
            )
    for f in _iter_safe_files(resolved):
        if f.name in ("wrangler.toml", "wrangler.jsonc"):
            unknown_or_ambiguous.append(
                asdict(
                    ProviderRegistry.unknown_or_ambiguous(
                        provider_id="cloudflare_workers",
                        category="cloud_platform",
                        evidence=[
                            DetectionEvidence(
                                source_path=f.relative_to(resolved).as_posix(),
                                matched_pattern=f.name,
                                confidence="medium",
                                rationale="Wrangler config indicates Cloudflare Workers/platform, not CDN caching.",
                            )
                        ],
                        reason="Cloudflare Workers platform detected; no dedicated Workers/CDN adapter evidence.",
                    )
                )
            )
    return unknown_or_ambiguous


def main() -> None:
    parser = argparse.ArgumentParser(description="Detect project stack and available security tools.")
    parser.add_argument("path", nargs="?", default=".", help="Project root directory (default: current directory)")
    args = parser.parse_args()

    root = Path(args.path)
    if not root.exists() or not root.is_dir():
        print(json.dumps({"error": f"Invalid or non-directory project root: {args.path}"}), file=sys.stderr)
        sys.exit(1)

    resolved = root.resolve()
    stack = detect_stack(resolved)
    tools = detect_available_tools()
    registry = build_default_registry()
    reports = [r for r in registry.evaluate_all(resolved, tools) if r.evidence]
    unknown_or_ambiguous = collect_unknown_providers(resolved, stack, reports)

    result = {
        "project_root": resolved.name,
        **stack,
        "available_tools": tools,
        "provider_discoveries": [asdict(r) for r in reports],
        "unknown_or_ambiguous_providers": unknown_or_ambiguous,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
