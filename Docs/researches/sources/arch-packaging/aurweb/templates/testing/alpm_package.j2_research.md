# Research: sources/arch-packaging/aurweb/templates/testing/alpm_package.j2

## Purpose
Jinja2 template for fake ALPM package `desc` records used to build a mock pacman repository database in tests.

## Important Symbols and Config
- `%FILENAME%`: `{{ pkgname }}-{{ pkgver }}-{{ arch }}.pkg.tar.xz` file naming pattern.
- `%NAME%`, `%VERSION%`, `%ARCH%`: key metadata sections.
- `{{ pkgver }}-1`: fixed package release suffix.
- Optional `%PROVIDES%` block rendered only when `provides` list is non-empty.

## Dependencies
- Used by `AlpmDatabase.add` via `base_template("testing/alpm_package.j2")`.
- Context keys: `pkgname`, `pkgver`, `arch`, `provides`.
- Output consumed by `bsdtar` archive creation in `AlpmDatabase.compile` to form `test.db`.

## Integration Role
- Writes each package’s `desc` file under `<remote>/<repo>/<pkgname>-<pkgver>-1/`.
- Acts as the metadata source for test-side dependency/provides resolution scenarios against a synthetic ALPM DB.

## Risks
- Default argument `provides: list[str] = []` in caller can cause shared-mutable-state bugs if mutated later.
- Fixed release number and archive suffix may not match all real-world repository variants.
- Template assumes simple string lists; malformed `provides` entries can break record structure.

## Study Notes
- Structure mirrors pacman DB field sections sufficiently for tests while omitting nonessential keys.
- Conditional `PROVIDES` block is the primary behavior toggle exercised by dependency tests.
