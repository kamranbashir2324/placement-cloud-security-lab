# Cloud Security & DevSecOps Lab

A hands-on Cloud Security and DevSecOps project focused on
threat modeling, repository security, secret detection,
and synthetic security event monitoring.

## Project Objectives

- Identify common cloud and application security threats.
- Prevent accidental exposure of sensitive files.
- Scan repository content using Gitleaks.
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
