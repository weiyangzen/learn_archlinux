# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/fullpkgver.sh.in

- Purpose: Validates full package version expressions in EVR style (`epoch:pkgver-pkgrel`).
- Important symbols/config: `check_fullpkgver`; split policy follows `version.c:parseEVR()` semantics (first colon, last hyphen).
- Dependencies: `epoch.sh`, `pkgrel.sh`, `pkgver.sh` validators.
- Integration role: Shared utility used by multiple lint modules (`depends`, `conflicts`, `provides`, etc.) for consistent version parsing.
- Risks: Heuristic splitting can still produce secondary messages when input is severely malformed, though comments explain why this split strategy is chosen.
- Study notes: Preserves helpful diagnostics by preventing rel split from masking pkgver-specific issues (e.g., leading hyphen cases).
