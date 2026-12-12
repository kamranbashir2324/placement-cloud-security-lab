# Cloud Security & DevSecOps Lab

A hands-on Cloud Security and DevSecOps project focused on threat modeling, repository security, secret detection, and synthetic security event monitoring.

## Project Objectives

- Identify common cloud and application security threats.
- Prevent accidental exposure of sensitive files.
- Detect exposed secrets using Gitleaks.
- Generate synthetic security monitoring events.
- Validate security event generation using Python tests.
- Document vulnerability reporting and security controls.

## Technologies Used

- Linux (Ubuntu)
- Python 3
- Git and GitHub
- Gitleaks
- JSON
- Bash

## Project Structure

```text
placement-cloud-security-lab/
├── .gitignore
├── .gitleaks.toml
├── README.md
├── SECURITY.md
├── docs/
│   └── threat-model.md
├── scripts/
│   └── generate_logs.py
├── tests/
│   └── test_log_generator.py
└── sample-logs/
    └── security-events.json
```

## Security Features

- **Repository Hygiene:** Ignore environment files, private keys, and sensitive configuration files.
- **Secret Scanning:** Use Gitleaks to identify accidentally exposed credentials.
- **Threat Modeling:** Document potential security threats and mitigation strategies.
- **Security Policy:** Define vulnerability reporting and responsible disclosure guidelines.
- **Synthetic Monitoring:** Generate authentication and unauthorized-access security events.
- **Automated Testing:** Validate generated security events using Python unittest.

## Prerequisites

- Ubuntu Linux
- Python 3
- Git
- Gitleaks

## Setup and Usage

Clone the repository:

```bash
git clone https://github.com/kamranbashir2324/placement-cloud-security-lab.git
cd placement-cloud-security-lab
```

Run the Gitleaks scan:

```bash
gitleaks detect --source . --no-git --verbose
```

Generate synthetic security logs:

```bash
python3 scripts/generate_logs.py
```

View generated events:

```bash
cat sample-logs/security-events.json
```

Run automated tests:

```bash
python3 -m unittest discover -s tests -v
```

## Validation Results

- Gitleaks scan completed with no leaks found.
- Python automated tests: 3/3 passed.
- Sensitive file ignore rules verified.
- Synthetic security events generated successfully.
- Git formatting check completed successfully.

## Repository Protection

The `main` branch is protected with a rule requiring pull requests before merging.

Additional recommendations include reviewing changes before merging and enabling automated security checks.

## Security Scope

This is an educational security lab. All security events and user information are synthetic. No production systems or third-party services are targeted.

See [SECURITY.md](SECURITY.md) for vulnerability reporting guidelines and [docs/threat-model.md](docs/threat-model.md) for the threat analysis.

## Author

**Kamran Bashir**

GitHub: [kamranbashir2324](https://github.com/kamranbashir2324)
