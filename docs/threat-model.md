# Threat Model - Cloud Security Lab

## 1. Project Overview

This project demonstrates basic security monitoring,
threat identification, and repository security practices
through a synthetic security lab.

All events and user information are simulated.

## 2. Assets to Protect

- GitHub repository and source code
- Environment configuration files
- Private keys and credentials
- User authentication data
- Application resources
- Security event logs

## 3. Potential Threats

| Threat | Description | Mitigation |
|---|---|---|
| Secret Exposure | Accidental commit of credentials | .gitignore and Gitleaks |
| Brute Force | Repeated failed login attempts | Authentication monitoring |
| IDOR | Unauthorized access to another user's resource | Access control checks |
| Unauthorized Changes | Unapproved repository modifications | Branch protection |
| Information Disclosure | Exposure of sensitive logs or data | Safe logging practices |

## 4. Security Monitoring

The synthetic log generator simulates:

- Successful authentication
- Failed authentication
- Repeated login failures
- Unauthorized resource access attempts

Each event includes a timestamp, source IP,
severity, status, and event description.

## 5. Security Controls

- Ignore sensitive files using .gitignore.
- Scan repository content using Gitleaks.
- Maintain a vulnerability disclosure policy.
- Test security event generation with Python unittest.
- Recommend protected branches and pull request reviews.

## 6. Assumptions and Limitations

- All security events are synthetic.
- No real credentials or personal information are used.
- This project does not connect to a production SIEM.
- Security controls are demonstrated in an educational environment.

## 7. Conclusion

This threat model identifies common repository and
application security risks and documents practical
controls to reduce them.
