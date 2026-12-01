## Summary
<!-- Briefly describe what this PR adds or fixes. -->

## Type of Change
- [ ] Security reference or domain guidance
- [ ] Cross-cutting workflow, setup, or registry script
- [ ] Unit tests or fixture updates
- [ ] Documentation or link fix

## Checklist
- [ ] Python 3.9+ standard library only (no unnecessary third-party dependencies)
- [ ] No hardcoded credentials, secrets, `.env` values, or personal file paths
- [ ] `python -m unittest discover -s tests -v` passes
- [ ] `python scripts/check_markdown_links.py` passes
- [ ] `python scripts/structure_validator.py .` passes
