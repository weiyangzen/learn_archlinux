# Research: sources/arch-packaging/devtools/Makefile

## Purpose
Primary build orchestration file for `devtools`: generates scripts/manpages/config payloads, installs/uninstalls artifacts, runs lint/tests/coverage, and supports release tagging/distribution.

## Important Symbols / Config
- Versioning:
  - `V=1.5.0`
  - `BUILDTOOLVER ?= $(V)` used for reproducibility/version stamping.
- Paths:
  - `PREFIX`, `MANDIR`, `DATADIR`, `BUILDDIR=build`
- Source discovery:
  - `BINPROGS_SRC = src/*.in`
  - recursive library discovery via `rwildcard` under `src/lib`
  - config collections from `config/makepkg`, `config/pacman`, `config/git`
- Generation helpers:
  - `edit` sed template replaces `@pkgdatadir@` and `@buildtoolver@`
  - `buildInScript` macro generates files, enforces syntax check with `bash -n`
- Guardrails:
  - hard `$(error ...)` checks for legacy file locations/patterns.
- Key targets:
  - `all`, `binprogs`, `library`, `completion`, `man`, `conf`, `data`
  - `install` creates binaries, symlinks (`COMMITPKG_LINKS`, `ARCHBUILD_LINKS`), completions, man pages.
  - `uninstall` removes installed artifacts.
  - `check` runs `shellcheck`.
  - `test` runs `bats` and writes JUnit-style report.
  - `coverage` runs `kcov` + `jq` reporting.
  - `tag`, `release`, `dist` automate changelog/tag/tarball/signing flow.

## Dependencies
- Build/doc tools: `make`, `sed`, `asciidoctor`, `install`, `cp`, `bash`.
- QA tools: `shellcheck`, `bats`, `kcov`, `jq`.
- Release tools: `git`, `gpg`, `git-cliff`, `glab`.
- Runtime packaging context: Arch toolchain and config directories.

## Integration Role
This file is the operational center connecting source templates (`src/*.in`, library scripts, completions), documentation (`doc/man/*.asciidoc`), CI jobs, and release publishing. CI scripts call its targets directly.

## Risks
- `tag` target is interactive (`read -p`), so fully automated release pipelines need wrappers.
- `release` pushes to `origin master`; branch naming assumptions may break on repositories using `main`.
- Heavy reliance on external command availability can cause environment-specific failures.
- Symlink-based command surface (`commitpkg`/`archbuild` aliases) means missing base binaries can cascade failures.

## Study Notes
- Makefile enforces migration away from legacy file layout through immediate errors.
- Design favors generated artifacts in `build/` then staged install, matching CI container workflow.
