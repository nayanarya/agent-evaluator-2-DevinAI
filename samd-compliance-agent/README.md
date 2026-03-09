# SAMD Compliance Agent

A Software as a Medical Device (SAMD) compliance checking agent that validates software projects against global regulatory standards.

## Standards Covered

| Standard | Description |
|----------|-------------|
| **IEC 62304** | Medical device software lifecycle processes |
| **ISO 14971** | Risk management for medical devices |
| **FDA 21 CFR Part 11** | Electronic records and electronic signatures |
| **EU MDR 2017/745** | European Medical Device Regulation |
| **IEC 82304-1** | Health software - General requirements for product safety |

## Compliance Checks (18 Total)

### IEC 62304 - Software Lifecycle
- **5.1.1** Version Control System
- **5.2** Software Requirements Documentation
- **5.3** Software Architecture Documentation
- **5.5.2** Unit Testing
- **5.5.3** Error Handling
- **5.6** Integration Testing / CI/CD
- **5.8** Release Management
- **6.1** Change Control Process
- **8.1.2** Dependency Management (SOUP)

### ISO 14971 - Risk Management
- **4.1** Risk Management Plan
- **5.4** Hazard Analysis

### FDA 21 CFR Part 11 - Electronic Records
- **11.10(a)** Data Integrity & Validation
- **11.10(d)** Access Controls
- **11.10(e)** Audit Trail

### EU MDR 2017/745
- **Annex I, Section 23** Software Labeling & Documentation
- **Article 2** Intended Use Documentation
- **License** License Documentation

### IEC 82304-1 - Health Software
- **7.1** Cybersecurity Measures

## Usage

### Command Line
```bash
# Console output
python compliance_checker.py --project-dir /path/to/project

# JSON output
python compliance_checker.py --project-dir /path/to/project --output json

# Markdown report
python compliance_checker.py --project-dir /path/to/project --output markdown --output-file report.md
```

### GitHub Actions
The agent runs automatically on every push and PR via `.github/workflows/samd-compliance.yml`.
It posts the compliance report as a comment on pull requests.

## Scoring

- **PASS** = 1.0 point
- **WARNING** = 0.5 points
- **FAIL** = 0.0 points

**Compliance Score** = (Total Points / Total Checks) x 100%

| Score | Result |
|-------|--------|
| >= 80% | COMPLIANT |
| 50-79% | PARTIALLY COMPLIANT |
| < 50% | NON-COMPLIANT |
