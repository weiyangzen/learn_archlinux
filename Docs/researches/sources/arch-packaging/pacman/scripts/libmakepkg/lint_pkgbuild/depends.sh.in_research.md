# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/depends.sh.in

- Purpose: Lints runtime `depends` entries across merged package attributes.
- Important symbols/config: `lint_depends`; extglob parse flow; special-case around empty version string (`FS#58776` reference in comment).
- Dependencies: `fullpkgver.sh`, `pkgname.sh`, `util/pkgbuild.sh`, `util/message.sh`.
- Integration role: Core dependency metadata validation pass used by makepkg lint stage.
- Risks: Intentionally skips validating empty version when comparator present; avoids false failures but allows odd dependency forms through.
- Study notes: Name syntax and version syntax are validated separately for clearer error paths.
