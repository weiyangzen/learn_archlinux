# Group Research Trace: group-000222-f609fd0dcadb

## Scope summary
This group covers `devtools/src/lib` shell libraries that provide shared primitives (`common.sh`, cache/config helpers, btrfs/chroot helpers), command-family dispatchers (`aur`, `auth`, `db`, `license`, `repo`, `release`, `search`, `version`), and static validation enums (`valid-*.sh`).

## Cross-cutting integration notes
- Dispatcher files are thin routers that source deeper submodules under `@pkgdatadir@/lib/...` and rely on common utilities like `die`, `msg`, and `in_array`.
- `common.sh` is the foundational dependency providing environment setup, lock/trap lifecycle, package metadata parsing, and logging.
- `release.sh` and `search.sh` contain stronger policy/runtime orchestration and have the highest operational coupling (GitLab API, pacman repo metadata, commit/upload flows).

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/devtools/src/lib/archroot.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/aur.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/auth.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/cache.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/common.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/config.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/db.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/license.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/release.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/repo.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/search.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/valid-build-install.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/valid-inspect.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/valid-issue.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/valid-repos.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/valid-search.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/valid-tags.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/valid-version.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/version.sh_research.md`
