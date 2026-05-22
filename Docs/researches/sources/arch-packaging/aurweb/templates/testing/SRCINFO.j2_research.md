# Research: sources/arch-packaging/aurweb/templates/testing/SRCINFO.j2

## Purpose
Jinja2 template for generating `.SRCINFO` metadata during test commits, representing package base/package fields in a simplified AUR-like structure.

## Important Symbols and Config
- `pkgbase = {{ pkg.PackageBase.name }}` and `pkgname = {{ pkg.Name }}`: base/package identity split.
- `pkgver`, `pkgrel = 1`, `pkgdesc`, `url`: core metadata fields.
- `arch='any'`: fixed architecture for deterministic tests.
- `license = {{ pkg.package_licenses | join(", ", attribute="License.Name") }}`: attribute-based join across relations.
- `depends = {{ pkg.package_dependencies | join(", ", attribute="DepName") }}`: dependency names extracted from relationship objects.

## Dependencies
- Rendered through `base_template("testing/SRCINFO.j2")` in `aurweb/testing/git.py`.
- Requires package relationship collections `package_licenses` and `package_dependencies` to be present.
- Jinja environment must support `join(..., attribute=...)` behavior.

## Integration Role
- Generated alongside test `PKGBUILD`, then staged and committed in `GitRepository.commit`.
- Provides structured metadata for tests that inspect repository content or simulate AUR parsing flows.

## Risks
- Mixed quoting style (`arch='any'` with other unquoted assignments) may differ from conventional `.SRCINFO` formatting.
- Comma-separated `license`/`depends` differs from canonical multi-line field repetition; parser assumptions in tests should stay aligned.
- Uses lowercase `pkg.PackageBase.name`, which must stay valid with model field naming.

## Study Notes
- Template is concise and optimized for fixture generation rather than strict fidelity to all `.SRCINFO` edge cases.
- Relationship-driven rendering reduces manual context assembly compared with `PKGBUILD.j2`.
