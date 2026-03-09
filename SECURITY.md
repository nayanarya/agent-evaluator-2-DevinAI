# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 1.0.x   | Yes       |

## Reporting a Vulnerability

If you discover a security vulnerability in this project, please report it responsibly:

1. **Do NOT** open a public GitHub issue for security vulnerabilities
2. Email the maintainer with details of the vulnerability
3. Include steps to reproduce the issue
4. Allow reasonable time for the issue to be addressed before public disclosure

## Security Measures

### Application Security
- **Input Validation**: All API inputs validated via Pydantic models
- **CORS**: Configured to control cross-origin requests
- **Error Handling**: Errors are caught and sanitized before returning to users
- **No Persistent Storage**: User prompts are not stored; stateless API design
- **Dependencies**: Managed via Poetry (backend) and npm (frontend) with lockfiles

### Infrastructure Security
- **HTTPS**: All deployed endpoints use HTTPS/TLS encryption
- **Environment Variables**: API keys and secrets stored as environment variables
- **CI/CD**: Automated compliance checking via GitHub Actions

### Coding Practices
- No secrets or credentials committed to version control
- Dependencies regularly reviewed for known vulnerabilities
- React auto-escaping prevents XSS in frontend rendering

## Recommended Production Hardening
- Enable rate limiting on all API endpoints
- Implement authentication (JWT/OAuth2)
- Add audit logging for all API operations
- Configure Content Security Policy (CSP) headers
- Run SAST/DAST scanning in CI pipeline
- Enable dependency vulnerability scanning (e.g., Dependabot)
