#!/usr/bin/env python3
"""Universal provider-adapter contract and compatibility registry (Phase 5 foundation)."""

import argparse
import json
from abc import ABC, abstractmethod
from dataclasses import asdict, dataclass, field
from enum import Enum
from pathlib import Path
from pathlib import PureWindowsPath
from typing import Dict, List, Optional


class CapabilityState(str, Enum):
    SUPPORTED = "SUPPORTED"
    PARTIALLY_SUPPORTED = "PARTIALLY_SUPPORTED"
    UNSUPPORTED = "UNSUPPORTED"
    UNAVAILABLE = "UNAVAILABLE"


class CheckMode(str, Enum):
    STATIC_CONFIG = "STATIC_CONFIG"
    DYNAMIC_PROVIDER = "DYNAMIC_PROVIDER"


class CredentialState(str, Enum):
    NOT_REQUIRED = "NOT_REQUIRED"
    AVAILABLE = "AVAILABLE"
    MISSING = "MISSING"
    UNKNOWN = "UNKNOWN"


@dataclass
class DetectionEvidence:
    source_path: str
    matched_pattern: str
    confidence: str  # "high" | "medium" | "low"
    rationale: str


@dataclass
class CapabilityCheck:
    check_id: str
    description: str
    mode: CheckMode
    state: CapabilityState
    required_tools: List[str] = field(default_factory=list)
    limitations: str = ""


@dataclass
class ProviderReport:
    provider_id: str
    category: str
    capability_state: CapabilityState
    credential_state: CredentialState
    evidence: List[DetectionEvidence] = field(default_factory=list)
    checks: List[CapabilityCheck] = field(default_factory=list)
    required_permissions: List[str] = field(default_factory=list)
    safe_test_modes: List[str] = field(default_factory=list)
    approval_required: bool = False
    limitations: List[str] = field(default_factory=list)


class ProviderAdapter(ABC):
    """Minimal adapter interface for built-in and custom provider integrations."""

    provider_id: str
    category: str

    @abstractmethod
    def detect(self, project_root: Path) -> List[DetectionEvidence]:
        """Inspect project files read-only and return detection evidence."""

    @abstractmethod
    def evaluate(
        self, project_root: Path, available_tools: Dict[str, bool]
    ) -> ProviderReport:
        """Evaluate supported checks and prerequisites without network side effects."""


class ProviderRegistry:
    """Extensible registry for provider adapters without core-engine rewrites."""

    def __init__(self) -> None:
        self._adapters: Dict[str, ProviderAdapter] = {}

    def register(self, adapter: ProviderAdapter) -> None:
        self._adapters[adapter.provider_id] = adapter

    def get(self, provider_id: str) -> Optional[ProviderAdapter]:
        return self._adapters.get(provider_id)

    def list_providers(self) -> List[Dict[str, str]]:
        return [
            {"provider_id": a.provider_id, "category": a.category}
            for a in self._adapters.values()
        ]

    def evaluate_all(
        self, project_root: Path, available_tools: Dict[str, bool]
    ) -> List[ProviderReport]:
        reports: List[ProviderReport] = []
        for adapter in self._adapters.values():
            reports.append(adapter.evaluate(project_root, available_tools))
        return reports

    @staticmethod
    def unknown_or_ambiguous(
        provider_id: str,
        category: str,
        evidence: List[DetectionEvidence],
        reason: str = "No dedicated provider adapter is implemented.",
    ) -> ProviderReport:
        """Represent a detected provider without claiming it was tested.

        Unsupported-provider reports must retain concrete, root-relative
        detection evidence. Rejecting incomplete evidence here prevents a
        technology name alone from being presented as a verified discovery.
        """
        if not isinstance(evidence, list) or not evidence:
            raise ValueError("Unknown-provider reports require non-empty detection evidence.")
        for item in evidence:
            if not isinstance(item, DetectionEvidence):
                raise ValueError("Unknown-provider evidence entries must be DetectionEvidence records.")
            source_path = item.source_path.strip() if isinstance(item.source_path, str) else ""
            matched_pattern = item.matched_pattern.strip() if isinstance(item.matched_pattern, str) else ""
            rationale = item.rationale.strip() if isinstance(item.rationale, str) else ""
            confidence = item.confidence.strip().lower() if isinstance(item.confidence, str) else ""
            path_parts = Path(source_path).parts
            if (
                not source_path
                or Path(source_path).is_absolute()
                or PureWindowsPath(source_path).is_absolute()
                or bool(PureWindowsPath(source_path).drive)
                or ".." in path_parts
                or ".." in PureWindowsPath(source_path).parts
            ):
                raise ValueError("Unknown-provider evidence source_path must be root-relative and remain in-root.")
            if not matched_pattern or not rationale:
                raise ValueError("Unknown-provider evidence requires a matched pattern and rationale.")
            if confidence not in {"high", "medium", "low"}:
                raise ValueError("Unknown-provider evidence confidence must be high, medium, or low.")
        return ProviderReport(
            provider_id=provider_id,
            category=category,
            capability_state=CapabilityState.UNSUPPORTED,
            credential_state=CredentialState.UNKNOWN,
            evidence=evidence,
            limitations=[reason],
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Universal provider-adapter registry foundation (read-only)."
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List registered provider adapters as JSON.",
    )
    args = parser.parse_args()

    registry = ProviderRegistry()
    if args.list:
        print(json.dumps({"registered_providers": registry.list_providers()}, indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
