# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/optdepends.sh.in

- Purpose: Validates `optdepends` package references and optional version pinning.
- Important symbols/config: `lint_optdepends`; strips descriptions via `${optdepends_list[@]%%:[[:space:]]*}`, then parses name/version with extglob.
- Dependencies: `fullpkgver.sh`, `pkgname.sh`, `util/pkgbuild.sh`, `util/message.sh`.
- Integration role: Ensures optional dependency metadata remains syntactically valid while allowing human-readable descriptions.
- Risks: Description stripping assumes `:<space>` separator; unconventional formatting might alter parse behavior.
- Study notes: Does not restore extglob state because it does not enable it locally; relies on shell option context in caller environment.
