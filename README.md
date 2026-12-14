# VaultDesk

**Status: Work in Progress**

**An Intentionally Vulnerable Web Application for Penetration Testing Practice**

VaultDesk is a document management web application developed with Python and Django. It simulates a SaaS platform where users can register, authenticate, upload, manage, and share documents.

The application is intentionally designed with security vulnerabilities to provide a practical environment for learning and demonstrating web application penetration testing techniques.

The project focuses on understanding how vulnerabilities occur in real applications, how they can be exploited, and how they can be properly remediated.

## Project Objectives

- Develop a realistic web application using Python and Django.
- Understand common web application vulnerabilities through practical implementation.
- Perform manual penetration testing using Burp Suite and other security tools.
- Explore authentication, authorization, file handling, and session security.
- Document vulnerabilities with technical details and proof of concept.
- Implement security fixes and compare vulnerable and secure implementations.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript |
| Database | PostgreSQL |
| Version Control | Git, GitHub |
| Penetration Testing | Burp Suite, Kali Linux |

## Application Features

- User registration and authentication
- User dashboard
- Document upload and download
- Document management (rename, delete, organize)
- Folder management
- Document sharing
- Access permissions
- User profile and settings

## Security Testing Scope

The application will be used to practice identifying and exploiting common web application vulnerabilities, including:

- Broken Access Control
- Authentication and Session Management weaknesses
- SQL Injection
- Cross-Site Scripting (XSS)
- Cross-Site Request Forgery (CSRF)
- File Upload Vulnerabilities
- Security Misconfiguration
- Path Traversal
- Insecure Direct Object References (IDOR)

Additional vulnerabilities may be introduced as the application develops.

## Project Structure

```text
vaultdesk-security-lab/
│
├── accounts/
├── documents/
├── dashboard/
├── config/
├── templates/
├── static/
│
├── security/
│   ├── findings/
│   ├── reports/
│   └── test-cases/
│
├── docs/
│   ├── architecture.md
│   └── development-plan.md
│
├── README.md
└── requirements.txt
```

## Vulnerability Documentation

Each identified vulnerability will include:

- Vulnerability description
- Affected functionality
- Severity assessment
- Steps to reproduce
- Proof of concept
- Security impact
- Recommended remediation
- Retesting results

## Vulnerable and Secure Implementations

The project will maintain separate vulnerable and remediated implementations to demonstrate the impact of security weaknesses and the effectiveness of security controls.

## Disclaimer

VaultDesk is an educational cybersecurity project.

The application is intentionally vulnerable and must only be deployed in an isolated local environment or another explicitly authorized testing environment.

It must never be exposed publicly with its intentionally vulnerable configuration.

All penetration testing activities are limited to environments controlled by the project author.
