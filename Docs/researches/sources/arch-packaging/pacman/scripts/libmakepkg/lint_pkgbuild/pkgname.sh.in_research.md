# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/pkgname.sh.in

- Purpose: Defines canonical package-name lint rules and validates `pkgname` array.
- Important symbols/config: `lint_one_pkgname`, `lint_pkgname`; rejects empty names, leading `-`/`.`, non-ASCII chars, and disallowed character classes.
- Dependencies: `util/message.sh` for formatted diagnostics.
- Integration role: Foundational validator reused by many modules (`depends`, `provides`, `pkgbase`, etc.).
- Risks: Character policy is strict ASCII; any future Unicode-friendly naming policy would require coordinated updates.
- Study notes: Distinguishes hard failures (`return 1`) for some checks vs accumulated `ret=1` for others to improve messaging flow.
