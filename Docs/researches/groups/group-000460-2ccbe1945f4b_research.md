# Group Research Trace: group-000460-2ccbe1945f4b

## Scope Summary
- Group covers Arch Linux kernel packaging metadata/control files under `sources/arch-packaging/packages/linux`.
- File set spans build orchestration (`PKGBUILD`), generated metadata (`.SRCINFO`), automation support (`.nvchecker.toml`), legal/compliance (`LICENSE`, `REUSE.toml`), VCS plumbing (`.git`), and housekeeping (`.gitignore`).
- No binary/unreadable files in this manifest; all were parsed as text.

## Key Cross-File Findings
- `PKGBUILD` is the authoritative logic source; `.SRCINFO` mirrors its dependency/version/package split state.
- Trust chain is layered: checksums + detached signatures + pinned maintainer/upstream PGP keys.
- Compliance model is consistent: `REUSE.toml` declares 0BSD for packaging assets and `LICENSE` provides corresponding grant text.
- Repository layout confirms this package directory is a git submodule, affecting update and provenance workflows.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/linux/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/linux/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/linux/.gitignore_research.md`
- `Docs/researches/sources/arch-packaging/packages/linux/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/linux/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/linux/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/linux/REUSE.toml_research.md`
