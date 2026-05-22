# Research: sources/base-system/btrfs-progs/.github/workflows/python.yml

## Purpose
Validate Python bindings/build compatibility across selected Python versions.

## Important Symbols/Config
- Workflow name: `Python bindings tests`.
- Trigger: `push` on `ci/**`, `devel`, `release-test`, `master`.
- Matrix Python versions: `3.9`, `3.10`, `3.11`.
- Configure flags: `--disable-documentation --disable-programs --disable-static`.
- Build target includes explicit `mkfs.btrfs` despite disabled programs (`make ... all mkfs.btrfs`).
- Test command: `sudo make test-libbtrfsutil`.
- Comments document known ecosystem constraints for 3.6/3.12/3.13 and a FIXME about pass/fail behavior.

## Dependencies
- Actions: checkout, setup-python.
- APT deps: core build libs + `python3-setuptools`.
- Project build system/autotools for bindings.

## Integration Role
Covers language-binding stability separately from core CLI/tool test flows, reducing blind spots for Python consumers.

## Risks
- Workflow note indicates potential false-green behavior even with individual test failures.
- Limited Python version window may miss oldest/newest compatibility issues.
- Uses push-trigger only; lacks explicit PR enforcement.

## Study Notes
- The embedded FIXME is high-priority technical debt because it weakens CI trust.
