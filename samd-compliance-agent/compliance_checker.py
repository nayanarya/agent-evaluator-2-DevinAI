"""
SAMD (Software as a Medical Device) Compliance Agent
=====================================================

This agent checks software projects for compliance with key SAMD regulatory
standards including:

- IEC 62304: Medical device software lifecycle processes
- ISO 14971: Risk management for medical devices
- FDA 21 CFR Part 11: Electronic records and signatures
- EU MDR 2017/745: European Medical Device Regulation
- IEC 82304-1: Health software - General requirements for product safety

The agent scans the repository and generates a compliance report with:
- Pass/Fail/Warning status for each check
- Severity levels (Critical, Major, Minor, Info)
- Remediation guidance for failed checks
- Overall compliance score

Usage:
    python compliance_checker.py [--project-dir PATH] [--output FORMAT]
"""

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field, asdict
from enum import Enum
from pathlib import Path
from typing import Optional


# ─── Enums & Data Models ───────────────────────────────────────────────────────

class Severity(str, Enum):
    CRITICAL = "CRITICAL"
    MAJOR = "MAJOR"
    MINOR = "MINOR"
    INFO = "INFO"


class Status(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    WARNING = "WARNING"
    SKIPPED = "SKIPPED"


class Standard(str, Enum):
    IEC_62304 = "IEC 62304"
    ISO_14971 = "ISO 14971"
    FDA_21CFR11 = "FDA 21 CFR Part 11"
    EU_MDR = "EU MDR 2017/745"
    IEC_82304 = "IEC 82304-1"


@dataclass
class ComplianceCheck:
    check_id: str
    name: str
    description: str
    standard: str
    severity: str
    status: str = Status.SKIPPED.value
    details: str = ""
    remediation: str = ""


@dataclass
class ComplianceReport:
    project_name: str
    project_path: str
    total_checks: int = 0
    passed: int = 0
    failed: int = 0
    warnings: int = 0
    skipped: int = 0
    compliance_score: float = 0.0
    checks: list = field(default_factory=list)


# ─── SAMD Compliance Agent ─────────────────────────────────────────────────────

class SAMDComplianceAgent:
    """
    Agent that performs SAMD compliance checks on a software project.
    Implements checks based on IEC 62304, ISO 14971, FDA 21 CFR Part 11,
    EU MDR 2017/745, and IEC 82304-1 standards.
    """

    def __init__(self, project_dir: str):
        self.project_dir = Path(project_dir).resolve()
        self.project_name = self.project_dir.name
        self.report = ComplianceReport(
            project_name=self.project_name,
            project_path=str(self.project_dir),
        )
        self.all_files: list[Path] = []
        self.source_files: list[Path] = []
        self._scan_files()

    def _scan_files(self) -> None:
        """Scan project directory for all relevant files."""
        skip_dirs = {
            "node_modules", ".git", "__pycache__", ".venv", "venv",
            "dist", "build", ".next", ".cache", "coverage",
        }
        for root, dirs, files in os.walk(self.project_dir):
            dirs[:] = [d for d in dirs if d not in skip_dirs]
            for f in files:
                filepath = Path(root) / f
                self.all_files.append(filepath)
                if filepath.suffix in (
                    ".py", ".ts", ".tsx", ".js", ".jsx", ".java",
                    ".cs", ".go", ".rs", ".cpp", ".c", ".h",
                ):
                    self.source_files.append(filepath)

    def _file_exists(self, *patterns: str) -> Optional[Path]:
        """Check if a file matching any of the given patterns exists."""
        for f in self.all_files:
            rel = f.relative_to(self.project_dir)
            name_lower = str(rel).lower()
            for pat in patterns:
                if re.search(pat, name_lower):
                    return f
        return None

    def _file_contains(self, filepath: Path, *patterns: str) -> bool:
        """Check if a file contains any of the given patterns."""
        try:
            content = filepath.read_text(errors="ignore").lower()
            return any(re.search(p.lower(), content) for p in patterns)
        except Exception:
            return False

    def _add_check(self, check: ComplianceCheck) -> None:
        """Add a check result to the report."""
        self.report.checks.append(asdict(check))

    # ─── IEC 62304: Software Lifecycle Checks ──────────────────────────────

    def check_version_control(self) -> None:
        """IEC 62304 5.1.1 - Software development planning: version control."""
        git_dir = self.project_dir / ".git"
        check = ComplianceCheck(
            check_id="IEC62304-5.1.1",
            name="Version Control System",
            description="Project must use a version control system (e.g., Git) for traceability.",
            standard=Standard.IEC_62304.value,
            severity=Severity.CRITICAL.value,
        )
        if git_dir.exists():
            check.status = Status.PASS.value
            check.details = "Git repository detected."
        else:
            check.status = Status.FAIL.value
            check.details = "No version control system detected."
            check.remediation = "Initialize a Git repository: git init"
        self._add_check(check)

    def check_software_requirements(self) -> None:
        """IEC 62304 5.2 - Software requirements analysis."""
        check = ComplianceCheck(
            check_id="IEC62304-5.2",
            name="Software Requirements Documentation",
            description="Project must have documented software requirements.",
            standard=Standard.IEC_62304.value,
            severity=Severity.CRITICAL.value,
        )
        req_file = self._file_exists(
            r"requirements?\.md", r"requirements?\.txt", r"srs\.md",
            r"software.requirements", r"specs?\.md", r"prd\.md",
        )
        if req_file:
            check.status = Status.PASS.value
            check.details = f"Requirements document found: {req_file.relative_to(self.project_dir)}"
        else:
            check.status = Status.FAIL.value
            check.details = "No software requirements document found."
            check.remediation = (
                "Create a requirements document (e.g., docs/requirements.md) covering: "
                "functional requirements, performance requirements, interface requirements, "
                "and safety requirements per IEC 62304 Section 5.2."
            )
        self._add_check(check)

    def check_software_architecture(self) -> None:
        """IEC 62304 5.3 - Software architectural design."""
        check = ComplianceCheck(
            check_id="IEC62304-5.3",
            name="Software Architecture Documentation",
            description="Project must have documented software architecture.",
            standard=Standard.IEC_62304.value,
            severity=Severity.MAJOR.value,
        )
        arch_file = self._file_exists(
            r"architecture\.md", r"design\.md", r"system.design",
            r"technical.design", r"software.design",
        )
        if arch_file:
            check.status = Status.PASS.value
            check.details = f"Architecture document found: {arch_file.relative_to(self.project_dir)}"
        else:
            check.status = Status.FAIL.value
            check.details = "No software architecture document found."
            check.remediation = (
                "Create an architecture document (e.g., docs/architecture.md) describing: "
                "software structure, components, interfaces, data flows, and external "
                "interfaces per IEC 62304 Section 5.3."
            )
        self._add_check(check)

    def check_unit_testing(self) -> None:
        """IEC 62304 5.5.2 - Software unit verification."""
        check = ComplianceCheck(
            check_id="IEC62304-5.5.2",
            name="Unit Testing",
            description="Project must have unit tests for software verification.",
            standard=Standard.IEC_62304.value,
            severity=Severity.CRITICAL.value,
        )
        test_file = self._file_exists(
            r"test_", r"_test\.", r"\.test\.", r"\.spec\.",
            r"tests/", r"__tests__/", r"pytest", r"jest",
        )
        if test_file:
            check.status = Status.PASS.value
            check.details = f"Test files detected: {test_file.relative_to(self.project_dir)}"
        else:
            check.status = Status.FAIL.value
            check.details = "No unit test files found."
            check.remediation = (
                "Add unit tests using a testing framework (e.g., pytest, jest). "
                "Tests must cover critical functionality per IEC 62304 Section 5.5.2."
            )
        self._add_check(check)

    def check_integration_testing(self) -> None:
        """IEC 62304 5.6 - Software integration and integration testing."""
        check = ComplianceCheck(
            check_id="IEC62304-5.6",
            name="Integration Testing",
            description="Project should have integration tests.",
            standard=Standard.IEC_62304.value,
            severity=Severity.MAJOR.value,
        )
        ci_file = self._file_exists(
            r"\.github/workflows", r"\.gitlab-ci", r"jenkinsfile",
            r"\.circleci", r"azure-pipelines", r"integration.test",
        )
        if ci_file:
            check.status = Status.PASS.value
            check.details = f"CI/CD or integration testing detected: {ci_file.relative_to(self.project_dir)}"
        else:
            check.status = Status.WARNING.value
            check.details = "No CI/CD pipeline or integration tests detected."
            check.remediation = (
                "Set up a CI/CD pipeline (e.g., GitHub Actions) with integration tests "
                "per IEC 62304 Section 5.6."
            )
        self._add_check(check)

    def check_change_control(self) -> None:
        """IEC 62304 6.1 - Software configuration management: change control."""
        check = ComplianceCheck(
            check_id="IEC62304-6.1",
            name="Change Control Process",
            description="Project must have a change control process (e.g., PR templates, CHANGELOG).",
            standard=Standard.IEC_62304.value,
            severity=Severity.MAJOR.value,
        )
        change_file = self._file_exists(
            r"changelog", r"changes\.md", r"pull_request_template",
            r"contributing\.md",
        )
        if change_file:
            check.status = Status.PASS.value
            check.details = f"Change control document found: {change_file.relative_to(self.project_dir)}"
        else:
            check.status = Status.FAIL.value
            check.details = "No change control documentation found."
            check.remediation = (
                "Create a CHANGELOG.md and/or PR template to document changes. "
                "Add CONTRIBUTING.md with change control procedures per IEC 62304 Section 6.1."
            )
        self._add_check(check)

    def check_release_management(self) -> None:
        """IEC 62304 5.8 - Software release."""
        check = ComplianceCheck(
            check_id="IEC62304-5.8",
            name="Release Management",
            description="Project should have release management documentation.",
            standard=Standard.IEC_62304.value,
            severity=Severity.MINOR.value,
        )
        release_file = self._file_exists(
            r"release", r"version", r"\.github/workflows/.*release",
            r"\.github/workflows/.*deploy",
        )
        if release_file:
            check.status = Status.PASS.value
            check.details = f"Release documentation found: {release_file.relative_to(self.project_dir)}"
        else:
            check.status = Status.WARNING.value
            check.details = "No release management process detected."
            check.remediation = (
                "Define a release process with versioning strategy (e.g., semantic versioning) "
                "per IEC 62304 Section 5.8."
            )
        self._add_check(check)

    # ─── ISO 14971: Risk Management Checks ─────────────────────────────────

    def check_risk_management(self) -> None:
        """ISO 14971 - Risk management file."""
        check = ComplianceCheck(
            check_id="ISO14971-4.1",
            name="Risk Management Plan",
            description="Project must have a risk management plan.",
            standard=Standard.ISO_14971.value,
            severity=Severity.CRITICAL.value,
        )
        risk_file = self._file_exists(
            r"risk", r"hazard", r"fmea", r"threat.model",
        )
        if risk_file:
            check.status = Status.PASS.value
            check.details = f"Risk management document found: {risk_file.relative_to(self.project_dir)}"
        else:
            check.status = Status.FAIL.value
            check.details = "No risk management documentation found."
            check.remediation = (
                "Create a risk management plan (e.g., docs/risk-management.md) including: "
                "risk analysis, risk evaluation, risk control, and residual risk assessment "
                "per ISO 14971."
            )
        self._add_check(check)

    def check_hazard_analysis(self) -> None:
        """ISO 14971 5.4 - Hazard identification."""
        check = ComplianceCheck(
            check_id="ISO14971-5.4",
            name="Hazard Analysis",
            description="Project should document potential hazards and their mitigations.",
            standard=Standard.ISO_14971.value,
            severity=Severity.MAJOR.value,
        )
        # Check if any source file documents safety/hazard considerations
        found = False
        for sf in self.source_files:
            if self._file_contains(sf, r"safety", r"hazard", r"risk.mitigation"):
                found = True
                check.status = Status.PASS.value
                check.details = f"Safety/hazard considerations found in: {sf.relative_to(self.project_dir)}"
                break
        if not found:
            check.status = Status.WARNING.value
            check.details = "No safety or hazard considerations found in source code."
            check.remediation = (
                "Document potential hazards in code comments or a dedicated hazard analysis "
                "document per ISO 14971 Section 5.4."
            )
        self._add_check(check)

    # ─── FDA 21 CFR Part 11: Electronic Records ───────────────────────────

    def check_audit_trail(self) -> None:
        """FDA 21 CFR Part 11.10(e) - Audit trail."""
        check = ComplianceCheck(
            check_id="FDA21CFR11-10e",
            name="Audit Trail",
            description="System should maintain an audit trail for data changes.",
            standard=Standard.FDA_21CFR11.value,
            severity=Severity.MAJOR.value,
        )
        found = False
        for sf in self.source_files:
            if self._file_contains(sf, r"audit", r"log.*change", r"history.*track"):
                found = True
                check.status = Status.PASS.value
                check.details = f"Audit trail implementation found in: {sf.relative_to(self.project_dir)}"
                break
        if not found:
            git_dir = self.project_dir / ".git"
            if git_dir.exists():
                check.status = Status.WARNING.value
                check.details = (
                    "Git provides basic audit trail via commit history, but "
                    "application-level audit logging is recommended."
                )
                check.remediation = (
                    "Implement application-level audit logging that records who made changes, "
                    "when, and what was changed per FDA 21 CFR Part 11.10(e)."
                )
            else:
                check.status = Status.FAIL.value
                check.details = "No audit trail mechanism detected."
                check.remediation = (
                    "Implement audit trail logging per FDA 21 CFR Part 11.10(e)."
                )
        self._add_check(check)

    def check_access_controls(self) -> None:
        """FDA 21 CFR Part 11.10(d) - Access controls."""
        check = ComplianceCheck(
            check_id="FDA21CFR11-10d",
            name="Access Controls",
            description="System should implement access controls for authorized users.",
            standard=Standard.FDA_21CFR11.value,
            severity=Severity.MAJOR.value,
        )
        found = False
        for sf in self.source_files:
            if self._file_contains(
                sf, r"auth", r"login", r"permission", r"role",
                r"access.control", r"jwt", r"oauth", r"session",
            ):
                found = True
                check.status = Status.PASS.value
                check.details = f"Access control implementation found in: {sf.relative_to(self.project_dir)}"
                break
        if not found:
            check.status = Status.WARNING.value
            check.details = "No access control implementation detected in source code."
            check.remediation = (
                "Implement authentication and authorization controls per "
                "FDA 21 CFR Part 11.10(d). Consider role-based access control (RBAC)."
            )
        self._add_check(check)

    def check_data_integrity(self) -> None:
        """FDA 21 CFR Part 11.10(a) - Data integrity validation."""
        check = ComplianceCheck(
            check_id="FDA21CFR11-10a",
            name="Data Integrity & Validation",
            description="System should validate input data for accuracy and integrity.",
            standard=Standard.FDA_21CFR11.value,
            severity=Severity.CRITICAL.value,
        )
        found = False
        for sf in self.source_files:
            if self._file_contains(
                sf, r"validat", r"pydantic", r"schema", r"sanitiz",
                r"input.check", r"type.check",
            ):
                found = True
                check.status = Status.PASS.value
                check.details = f"Data validation found in: {sf.relative_to(self.project_dir)}"
                break
        if not found:
            check.status = Status.FAIL.value
            check.details = "No data validation mechanisms found."
            check.remediation = (
                "Implement input validation and data integrity checks per "
                "FDA 21 CFR Part 11.10(a). Use schema validation (e.g., Pydantic, Zod)."
            )
        self._add_check(check)

    # ─── EU MDR & IEC 82304 Checks ─────────────────────────────────────────

    def check_labeling(self) -> None:
        """EU MDR Annex I, Chapter III, Section 23 - Labeling & instructions."""
        check = ComplianceCheck(
            check_id="EUMDR-AnnI-23",
            name="Software Labeling & Documentation",
            description="Software must include user-facing labeling and instructions for use.",
            standard=Standard.EU_MDR.value,
            severity=Severity.MAJOR.value,
        )
        readme = self._file_exists(r"readme\.md", r"readme\.txt", r"readme\.rst")
        if readme:
            check.status = Status.PASS.value
            check.details = f"README/documentation found: {readme.relative_to(self.project_dir)}"
        else:
            check.status = Status.FAIL.value
            check.details = "No README or user documentation found."
            check.remediation = (
                "Create a README.md with: product description, intended use, "
                "installation instructions, and user guide per EU MDR Annex I, Section 23."
            )
        self._add_check(check)

    def check_intended_use(self) -> None:
        """EU MDR Article 2 - Intended purpose/use documentation."""
        check = ComplianceCheck(
            check_id="EUMDR-Art2",
            name="Intended Use Documentation",
            description="Project must document the intended use/purpose of the software.",
            standard=Standard.EU_MDR.value,
            severity=Severity.CRITICAL.value,
        )
        found = False
        for f in self.all_files:
            if f.suffix in (".md", ".txt", ".rst"):
                if self._file_contains(f, r"intended.use", r"intended.purpose", r"indication"):
                    found = True
                    check.status = Status.PASS.value
                    check.details = f"Intended use documented in: {f.relative_to(self.project_dir)}"
                    break
        if not found:
            check.status = Status.FAIL.value
            check.details = "No intended use documentation found."
            check.remediation = (
                "Document the intended use/purpose of the software including: "
                "target users, clinical context, and any limitations per EU MDR Article 2."
            )
        self._add_check(check)

    def check_cybersecurity(self) -> None:
        """IEC 82304-1 - Cybersecurity requirements."""
        check = ComplianceCheck(
            check_id="IEC82304-7.1",
            name="Cybersecurity Measures",
            description="Project should implement cybersecurity measures.",
            standard=Standard.IEC_82304.value,
            severity=Severity.MAJOR.value,
        )
        security_file = self._file_exists(
            r"security\.md", r"security\.txt", r"security.policy",
            r"\.github/security",
        )
        found_in_code = False
        for sf in self.source_files:
            if self._file_contains(
                sf, r"encrypt", r"hash", r"https", r"tls",
                r"cors", r"csrf", r"xss", r"sanitiz",
            ):
                found_in_code = True
                break

        if security_file and found_in_code:
            check.status = Status.PASS.value
            check.details = "Security policy and code-level security measures detected."
        elif found_in_code:
            check.status = Status.WARNING.value
            check.details = "Code-level security measures found, but no security policy document."
            check.remediation = (
                "Create a SECURITY.md file documenting security practices and "
                "vulnerability reporting procedures per IEC 82304-1."
            )
        elif security_file:
            check.status = Status.WARNING.value
            check.details = "Security policy found, but no code-level security measures detected."
            check.remediation = (
                "Implement code-level security measures (e.g., input validation, "
                "encryption, secure communications) per IEC 82304-1."
            )
        else:
            check.status = Status.FAIL.value
            check.details = "No cybersecurity measures detected."
            check.remediation = (
                "Implement cybersecurity measures and create a SECURITY.md policy "
                "per IEC 82304-1 Section 7."
            )
        self._add_check(check)

    def check_error_handling(self) -> None:
        """IEC 62304 5.5.3 - Software unit acceptance criteria: error handling."""
        check = ComplianceCheck(
            check_id="IEC62304-5.5.3",
            name="Error Handling",
            description="Source code should implement proper error handling.",
            standard=Standard.IEC_62304.value,
            severity=Severity.MAJOR.value,
        )
        found = False
        for sf in self.source_files:
            if self._file_contains(
                sf, r"try\s*:", r"except\s", r"catch\s*\(",
                r"error.handling", r"raise\s", r"throw\s",
            ):
                found = True
                check.status = Status.PASS.value
                check.details = f"Error handling found in: {sf.relative_to(self.project_dir)}"
                break
        if not found:
            check.status = Status.FAIL.value
            check.details = "No error handling patterns found in source code."
            check.remediation = (
                "Implement proper error handling with try/catch blocks and "
                "meaningful error messages per IEC 62304 Section 5.5.3."
            )
        self._add_check(check)

    def check_dependency_management(self) -> None:
        """IEC 62304 8.1.2 - Software of unknown provenance (SOUP)."""
        check = ComplianceCheck(
            check_id="IEC62304-8.1.2",
            name="Dependency Management (SOUP)",
            description="All third-party dependencies (SOUP) must be documented.",
            standard=Standard.IEC_62304.value,
            severity=Severity.CRITICAL.value,
        )
        dep_file = self._file_exists(
            r"package\.json", r"pyproject\.toml", r"requirements\.txt",
            r"cargo\.toml", r"go\.mod", r"pom\.xml", r"build\.gradle",
        )
        if dep_file:
            check.status = Status.PASS.value
            check.details = f"Dependency manifest found: {dep_file.relative_to(self.project_dir)}"
        else:
            check.status = Status.FAIL.value
            check.details = "No dependency manifest file found."
            check.remediation = (
                "Document all third-party software (SOUP items) in a dependency manifest "
                "(e.g., package.json, pyproject.toml) per IEC 62304 Section 8.1.2."
            )
        self._add_check(check)

    def check_license_compliance(self) -> None:
        """General compliance - License documentation."""
        check = ComplianceCheck(
            check_id="LICENSE-1.0",
            name="License Documentation",
            description="Project should have a LICENSE file.",
            standard=Standard.EU_MDR.value,
            severity=Severity.MINOR.value,
        )
        license_file = self._file_exists(r"license", r"licence")
        if license_file:
            check.status = Status.PASS.value
            check.details = f"License file found: {license_file.relative_to(self.project_dir)}"
        else:
            check.status = Status.WARNING.value
            check.details = "No LICENSE file found."
            check.remediation = "Add a LICENSE file to the project root."
        self._add_check(check)

    # ─── Run All Checks ────────────────────────────────────────────────────

    def run_all_checks(self) -> ComplianceReport:
        """Execute all SAMD compliance checks and generate report."""
        # IEC 62304 checks
        self.check_version_control()
        self.check_software_requirements()
        self.check_software_architecture()
        self.check_unit_testing()
        self.check_integration_testing()
        self.check_change_control()
        self.check_release_management()
        self.check_error_handling()
        self.check_dependency_management()

        # ISO 14971 checks
        self.check_risk_management()
        self.check_hazard_analysis()

        # FDA 21 CFR Part 11 checks
        self.check_audit_trail()
        self.check_access_controls()
        self.check_data_integrity()

        # EU MDR checks
        self.check_labeling()
        self.check_intended_use()
        self.check_license_compliance()

        # IEC 82304-1 checks
        self.check_cybersecurity()

        # Calculate totals
        self.report.total_checks = len(self.report.checks)
        self.report.passed = sum(
            1 for c in self.report.checks if c["status"] == Status.PASS.value
        )
        self.report.failed = sum(
            1 for c in self.report.checks if c["status"] == Status.FAIL.value
        )
        self.report.warnings = sum(
            1 for c in self.report.checks if c["status"] == Status.WARNING.value
        )
        self.report.skipped = sum(
            1 for c in self.report.checks if c["status"] == Status.SKIPPED.value
        )

        # Compliance score: PASS=1, WARNING=0.5, FAIL/SKIPPED=0
        if self.report.total_checks > 0:
            score = (
                self.report.passed + self.report.warnings * 0.5
            ) / self.report.total_checks
            self.report.compliance_score = round(score * 100, 1)

        return self.report


# ─── Output Formatters ─────────────────────────────────────────────────────────

def format_console(report: ComplianceReport) -> str:
    """Format report for console/terminal output."""
    lines: list[str] = []
    sep = "=" * 80
    lines.append(sep)
    lines.append(f"  SAMD COMPLIANCE REPORT: {report.project_name}")
    lines.append(f"  Project: {report.project_path}")
    lines.append(sep)
    lines.append("")

    status_icons = {
        Status.PASS.value: "PASS",
        Status.FAIL.value: "FAIL",
        Status.WARNING.value: "WARN",
        Status.SKIPPED.value: "SKIP",
    }

    # Group by standard
    by_standard: dict[str, list] = {}
    for c in report.checks:
        std = c["standard"]
        by_standard.setdefault(std, []).append(c)

    for std, checks in by_standard.items():
        lines.append(f"  [{std}]")
        lines.append("-" * 80)
        for c in checks:
            icon = status_icons.get(c["status"], "????")
            lines.append(f"  [{icon}] {c['check_id']}: {c['name']} ({c['severity']})")
            lines.append(f"         {c['details']}")
            if c["remediation"]:
                lines.append(f"         Remediation: {c['remediation']}")
            lines.append("")
        lines.append("")

    lines.append(sep)
    lines.append(f"  SUMMARY")
    lines.append(sep)
    lines.append(f"  Total Checks:     {report.total_checks}")
    lines.append(f"  Passed:           {report.passed}")
    lines.append(f"  Failed:           {report.failed}")
    lines.append(f"  Warnings:         {report.warnings}")
    lines.append(f"  Skipped:          {report.skipped}")
    lines.append(f"  Compliance Score: {report.compliance_score}%")
    lines.append(sep)

    if report.compliance_score >= 80:
        lines.append("  RESULT: COMPLIANT (score >= 80%)")
    elif report.compliance_score >= 50:
        lines.append("  RESULT: PARTIALLY COMPLIANT (score 50-79%)")
    else:
        lines.append("  RESULT: NON-COMPLIANT (score < 50%)")
    lines.append(sep)
    return "\n".join(lines)


def format_json(report: ComplianceReport) -> str:
    """Format report as JSON."""
    return json.dumps(asdict(report), indent=2)


def format_markdown(report: ComplianceReport) -> str:
    """Format report as Markdown for GitHub."""
    lines: list[str] = []
    lines.append(f"# SAMD Compliance Report: {report.project_name}")
    lines.append("")
    lines.append(f"**Project Path:** `{report.project_path}`")
    lines.append("")

    # Summary table
    lines.append("## Summary")
    lines.append("")
    lines.append("| Metric | Value |")
    lines.append("|--------|-------|")
    lines.append(f"| Total Checks | {report.total_checks} |")
    lines.append(f"| Passed | {report.passed} |")
    lines.append(f"| Failed | {report.failed} |")
    lines.append(f"| Warnings | {report.warnings} |")
    lines.append(f"| Compliance Score | **{report.compliance_score}%** |")
    lines.append("")

    if report.compliance_score >= 80:
        lines.append("> **COMPLIANT** (score >= 80%)")
    elif report.compliance_score >= 50:
        lines.append("> **PARTIALLY COMPLIANT** (score 50-79%)")
    else:
        lines.append("> **NON-COMPLIANT** (score < 50%)")
    lines.append("")

    # Detailed results by standard
    status_emoji = {
        Status.PASS.value: "PASS",
        Status.FAIL.value: "FAIL",
        Status.WARNING.value: "WARN",
        Status.SKIPPED.value: "SKIP",
    }

    by_standard: dict[str, list] = {}
    for c in report.checks:
        std = c["standard"]
        by_standard.setdefault(std, []).append(c)

    for std, checks in by_standard.items():
        lines.append(f"## {std}")
        lines.append("")
        lines.append("| Status | ID | Check | Severity | Details |")
        lines.append("|--------|-----|-------|----------|---------|")
        for c in checks:
            emoji = status_emoji.get(c["status"], "?")
            lines.append(
                f"| {emoji} | {c['check_id']} | {c['name']} | "
                f"{c['severity']} | {c['details']} |"
            )
        lines.append("")

    # Failed checks with remediation
    failed = [c for c in report.checks if c["status"] == Status.FAIL.value]
    if failed:
        lines.append("## Remediation Required")
        lines.append("")
        for c in failed:
            lines.append(f"### {c['check_id']}: {c['name']}")
            lines.append(f"**Standard:** {c['standard']} | **Severity:** {c['severity']}")
            lines.append(f"\n{c['remediation']}")
            lines.append("")

    return "\n".join(lines)


# ─── CLI Entry Point ───────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="SAMD Compliance Agent - Check software for medical device compliance"
    )
    parser.add_argument(
        "--project-dir",
        default=".",
        help="Path to the project directory to check (default: current directory)",
    )
    parser.add_argument(
        "--output",
        choices=["console", "json", "markdown"],
        default="console",
        help="Output format (default: console)",
    )
    parser.add_argument(
        "--output-file",
        default=None,
        help="Write report to a file instead of stdout",
    )
    args = parser.parse_args()

    agent = SAMDComplianceAgent(args.project_dir)
    report = agent.run_all_checks()

    if args.output == "json":
        output = format_json(report)
    elif args.output == "markdown":
        output = format_markdown(report)
    else:
        output = format_console(report)

    if args.output_file:
        Path(args.output_file).write_text(output)
        print(f"Report written to {args.output_file}")
    else:
        print(output)

    # Exit with non-zero if critical failures
    critical_failures = [
        c for c in report.checks
        if c["status"] == Status.FAIL.value and c["severity"] == Severity.CRITICAL.value
    ]
    if critical_failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
