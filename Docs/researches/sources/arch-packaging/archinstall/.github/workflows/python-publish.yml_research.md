# Research: sources/arch-packaging/archinstall/.github/workflows/python-publish.yml

## Purpose
Publishes archinstall to PyPI on release publication using trusted publishing (OIDC).

## Important Symbols / Config
- Workflow name: `Upload archinstall to PyPi`.
- Trigger: release event `types: [published]`.
- Job `deploy`:
  - Permissions include mandatory `id-token: write`.
  - Runs in privileged Arch container.
  - Prepares system with Python/uv and runtime dependencies.
  - Builds wheel: `uv build --no-build-isolation --wheel`.
  - Publishes: `uv publish --trusted-publishing always`.

## Dependencies
- PyPI trusted publisher relationship configured for this repository.
- Valid release process producing publishable metadata/version.
- Availability of `uv` and build-time requirements.

## Integration Role
Implements release-distribution endpoint from GitHub Releases to PyPI.

## Risks
- Publishing is directly tied to release event; mistaken releases can trigger unwanted publish attempts.
- No pre-publish test step in this workflow itself (relies on other CI jobs).

## Study Notes
- OIDC trusted publishing removes need for long-lived PyPI API tokens, improving secret management posture.
