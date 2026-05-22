# Research: sources/arch-packaging/aurweb/templates/testing/PKGBUILD.j2

## Purpose
Jinja2 template used by aurweb test utilities to generate a minimal `PKGBUILD` file for package git-commit simulation in test repositories.

## Important Symbols and Config
- `pkgname={{ pkg.PackageBase.Name }}`: package base name used as `pkgname`.
- `pkgver={{ pkg.Version }}` and `pkgrel=1`: fixed release number with variable version.
- `pkgdesc`, `url`: rendered from package model fields.
- `arch='any'`: hard-coded architecture for test simplicity.
- `license=({{ licenses | join(" ") }})`: expects pre-quoted license tokens.
- `depends=({{ depends | join(" ") }})`: expects pre-quoted dependency tokens.
- `package() { {{ body }} }`: allows optional package body injection.

## Dependencies
- Jinja2 rendering via `base_template("testing/PKGBUILD.j2")`.
- Context provided in `aurweb/testing/git.py` (`pkg`, `licenses`, `depends`; optionally `body`).
- Data originates from ORM model `Package` and related license/dependency relations.

## Integration Role
- Called in `GitRepository.commit` to materialize `PKGBUILD` in a temporary git repo.
- Paired with `.SRCINFO` generation so tests can mimic AUR-style package metadata commits.

## Risks
- Template references `pkg.PackageBase.Name` while peer template uses lowercase `pkg.PackageBase.name`; model aliasing must stay compatible.
- `body` is unescaped code insertion; safe in tests but unsuitable for untrusted inputs.
- Hard-coded `arch='any'` and empty `source/md5sums` can diverge from real package behavior.

## Study Notes
- License/dependency quoting is done before render (`[f"'{...}'"]`), so join output remains shell-array-safe.
- This template is intentionally minimal and test-focused, not a production PKGBUILD generator.
