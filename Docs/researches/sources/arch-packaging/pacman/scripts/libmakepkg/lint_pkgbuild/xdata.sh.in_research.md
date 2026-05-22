# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/xdata.sh.in

- Purpose: Validates extended metadata entries in `xdata`.
- Important symbols/config: `lint_xdata`; requires exact `key=value` form, non-empty key, and reserves key `pkgtype`.
- Dependencies: `util/pkgbuild.sh` (merged split attributes), `util/message.sh`.
- Integration role: Enforces structural correctness for arbitrary metadata channel without allowing collisions with makepkg-reserved semantics.
- Risks: Current rule-set is minimal and syntactic; value validation and key namespace governance beyond `pkgtype` are not enforced.
- Study notes: Equality-sign check is strict (`exactly one`) to avoid ambiguous parser outcomes.
