# Contributing to AI Security Engineer

Thank you for your interest in contributing to **AI Security Engineer**!

## Development Rules

1. **Modular Architecture**: Keep `SKILL.md` concise; place domain-specific guidance in `references/`.
2. **Python 3.9+**: Helper scripts in `scripts/` must be Python 3.9+ compatible and avoid unnecessary third-party dependencies.
3. **Secure Defaults**: Never hardcode credentials, tokens, or personal file paths.
4. **No Unverified Claims**: Test every script and fixture change before submitting a pull request.
5. **Agent Compatibility**: Avoid assuming every AI coding agent has identical tools or shell permissions.

## How to Contribute

1. Fork the repository and create a feature branch.
2. Make your changes following the repository structure.
3. Run validation tests in `tests/`.
4. Update `CHANGELOG.md` if appropriate.
5. Submit a Pull Request with a clear summary of your changes.
