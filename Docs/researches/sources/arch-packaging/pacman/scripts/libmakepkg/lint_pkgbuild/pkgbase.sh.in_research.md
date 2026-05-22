# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/pkgbase.sh.in

- Purpose: Validates optional `pkgbase` naming rules.
- Important symbols/config: `lint_pkgbase`; no-op if `pkgbase` unset, otherwise delegates to `lint_one_pkgname`.
- Dependencies: `lint_pkgbuild/pkgname.sh` (name grammar), `util/message.sh`.
- Integration role: Reuses canonical package-name validator to keep `pkgbase` and `pkgname` rules aligned.
- Risks: Empty `pkgbase` is accepted intentionally; tooling that expects explicit pkgbase must enforce separately.
- Study notes: Lightweight wrapper module, primarily for consistent lint registration and messaging context.
