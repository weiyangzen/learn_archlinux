# Group Research Trace: group-000537-0c187ae80f63

## Scope summary
This group covers `libmakepkg/source` handlers in pacman’s makepkg subsystem, including VCS backends (`bzr`, `fossil`, `git`, `hg`, `svn`), file/local source handling, and the Meson installation manifest.

## Cross-file integration highlights
- Shared architecture: handlers expose `download_*` and `extract_*` functions; some also provide `calc_checksum_*`.
- Shared utilities: message/error output and PKGBUILD parsing helpers from `util/*.sh`.
- Common lifecycle: cache/fetch in `$SRCDEST`, then materialize build input in `$srcdir`.
- Reproducibility model: checksums for pinned refs (`git`, `hg`, `bzr`) and direct files; unpinned VCS refs often resolve to `SKIP`.
- Safety posture: explicit repository identity checks in `git` and `fossil`; offline-tolerant update warnings across several handlers.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/source/bzr.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/source/file.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/source/fossil.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/source/git.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/source/hg.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/source/local.sh.in_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/source/meson.build_research.md`
- `Docs/researches/sources/arch-packaging/pacman/scripts/libmakepkg/source/svn.sh.in_research.md`
