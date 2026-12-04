# Security policy

## Report a vulnerability

Use **Security → Report a vulnerability** on GitHub if private reporting is enabled. If the option is unavailable, open a public issue asking for a private contact. Keep vulnerability details, credentials, private payloads, and sensitive endpoint information out of the public issue.

In your private report, include:

- The tuneio version, Python version, and operating system
- A sanitized configuration and the affected feature
- The expected behavior, what happened, and the potential impact
- Any relevant logs with secrets and personal data removed

Use a disposable local project with synthetic data when investigating an issue. Keep the management listener on loopback.

## Deployment scope

tuneio is designed to run as a local, single-worker HTTP/1.x proxy. Bind the proxy and management listeners to a loopback address such as `127.0.0.1`.

Enable adaptive caching only for explicitly approved public GET endpoints. Review response cache headers and configure invalidation for writes that can change cached responses.
