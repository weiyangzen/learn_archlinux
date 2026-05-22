# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/package_function.sh.in

- Purpose: Enforces correct presence/absence of `package()` vs `package_<pkg>()` functions.
- Important symbols/config: `lint_package_function`; checks split vs single package logic using `have_function`, `pkgname[@]`, `pkgbase`, `BUILDFILE`.
- Dependencies: `util/pkgbuild.sh` for function introspection; `util/message.sh` for error reporting.
- Integration role: Structural gate ensuring makepkg has the expected packaging entry points.
- Risks: Relies on parsed function map; unusual shell constructs in PKGBUILD function definitions could affect detection.
- Study notes: Single-package mode flags conflicting dual definitions and missing package function when `build()` exists.
