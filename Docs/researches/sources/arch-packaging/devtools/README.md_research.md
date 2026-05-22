# Research: sources/arch-packaging/devtools/README.md

## Purpose
Contributor-facing overview of the Arch `devtools` repository: build usage, development workflow, commit policy, release steps, dependency inventory, and licensing note.

## Important Symbols / Config
- Reproducible build guidance:
  - `BUILDTOOLVER="${pkgver}-${pkgrel}-${arch}" make all`
- Local development wrapper:
  - `./test/bin/pkgctl --help`
- Conventional commit policy with allowed groups:
  - `chore`, `feat`, `fix`, `doc`, `perf`, `test`
- Changelog scope override via commit trailer:
  - `Component: ...`
- Release process (manual sequence): bump Makefile version, commit/tag, push, `make dist upload`, update package.
- Dependency sections:
  - runtime, optional, development lists.

## Dependencies
- Documents expected runtime tools (e.g., `arch-install-scripts`, `git`, `rsync`, `systemd`, VCS clients).
- Documents dev/testing tools (`asciidoctor`, `make`, `shellcheck`, `bats`).
- Aligns with Makefile and CI dependency sets.

## Integration Role
Human-readable contract for contributors/maintainers. It ties together commit semantics, reproducible build metadata expectations, and release mechanics reflected in `Makefile` and `cliff.toml`.

## Risks
- Release instructions mention `make dist upload`, but Makefile in this snapshot does not define `upload`; this can confuse maintainers.
- README lists process expectations that may drift from automated CI behavior unless continuously synchronized.

## Study Notes
- README is concise but operationally dense.
- Strong consistency with conventional-commit + changelog tooling in `cliff.toml`.
