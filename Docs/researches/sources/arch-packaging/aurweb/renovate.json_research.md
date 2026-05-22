# Research: sources/arch-packaging/aurweb/renovate.json

## Purpose
`renovate.json` defines automated dependency-update behavior for Renovate Bot in the `aurweb` repository.

## Important Symbols / Config
- `"$schema": "https://docs.renovatebot.com/renovate-schema.json"`
- `"extends": ["config:base", "group:allNonMajor"]`
- `packageRules`:
- Group `fastapi` updates under `"groupName": "fastapi"`.
- Disable updates for `"python"` package declarations (`"enabled": false`).

## Dependencies / Update Policy
- Non-major updates are broadly grouped via preset configuration.
- FastAPI receives explicit grouping, likely to simplify review of framework-layer changes.
- Python version bumps are intentionally blocked from Renovate automation, implying manual governance for interpreter policy.

## Integration Role
This file governs automated PR churn and review shape for dependency maintenance. It directly influences how often lock/manifest updates appear and how concentrated update PRs are, especially for core framework dependencies.

## Risks
- Disabling automated `python` bumps can delay awareness of interpreter-policy updates unless tracked manually.
- Grouped non-major updates can hide individual package regression signals if PR review is shallow.

## Study Notes
- The configuration is intentionally minimal and conservative.
- Strategy appears to favor reduced PR noise while preserving targeted control over high-impact dependencies.
