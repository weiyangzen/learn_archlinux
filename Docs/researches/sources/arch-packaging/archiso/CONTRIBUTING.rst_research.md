# Research: sources/arch-packaging/archiso/CONTRIBUTING.rst

## Purpose
Defines contribution expectations for formatting, linting, changelog updates, merge workflow, and testing.

## Important Symbols/Config
- Contributions fall under GPL-3.0-or-later.
- Requires adherence to top-level EditorConfig.
- States shell linting with ShellCheck and instructs running `make lint`.
- Requires changelog updates in top unreleased section.
- Describes signed-commit/merge policy: maintainers may rebase, default branch tip must be signed by maintainers.
- Testing expectation: build releng profile and boot with `run_archiso`.

## Dependencies
- Project Make targets and shell lint tooling.
- Maintainer-controlled signed merge process.

## Integration Role
Sets contributor process contract linking code quality checks, release notes, and practical runtime testing.

## Risks
- Instruction drift: document references `make lint`, while `Makefile` currently exposes `make check`/`shellcheck`.
- Testing guidance is expectation-level, not strictly automated enforcement.

## Study Notes
Treat this file as policy intent; verify command names against `Makefile` during onboarding.
