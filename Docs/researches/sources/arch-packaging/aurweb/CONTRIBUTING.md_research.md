# Research: sources/arch-packaging/aurweb/CONTRIBUTING.md

## Purpose
Defines contribution channels, coding/testing expectations, and local development entry points.

## Important symbols/config
- Submission paths: aur-dev mailing list or GitLab merge requests.
- Coding rules: coverage must not decrease, 80-column preference, 4-space indentation, conventional commits, DRY, good/bad case testing.
- Tooling: Ruff + pre-commit with references to repo configs.
- Environment setup options: Docker or INSTALL-based bare metal.

## Dependencies
- Depends on Ruff/pre-commit setup and linked docs (`TESTING`, `INSTALL`, `test/README.md`).

## Integration role
Sets contributor contract that aligns developer behavior with CI checks.

## Risks
- Rule text acknowledges legacy inconsistency, so contributor expectations may differ from existing code.

## Study notes
Important onboarding map; should be read before changing code or CI-sensitive files.
