# Folder Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 25
- Recursive files: 25
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/arch.sh.in`

- Status: `OK`
- - Purpose: Validates PKGBUILD `arch` semantics for global and per-package overrides.
- - Important symbols/config: `validate_arch_entries`, `validate_arch_global`, `validate_arch_override`, `lint_arch`; uses `IGNOREARCH`, `CARCH`, `pkgbase`, `pkgname`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/arch_specific.sh.in`

- Status: `OK`
- - Purpose: Ensures only schema-approved variables can be architecture-specific (`*_x86_64`, etc.).
- - Important symbols/config: `lint_arch_specific`; loops over `pkgbuild_schema_arch_arrays`, `pkgbuild_schema_arrays`, `pkgbuild_schema_strings`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/backup.sh.in`

- Status: `OK`
- - Purpose: Validates `backup` entries across global scope and split package overrides.
- - Important symbols/config: `lint_backup`; merges `backup[@]` with `extract_function_variable "package_$name" backup 1 list`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/changelog.sh.in`

- Status: `OK`
- - Purpose: Verifies referenced `changelog` files exist as regular files.
- - Important symbols/config: `lint_changelog`; temporarily rebinds loop variable `pkgname` to align `extract_function_variable` behavior.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/checkdepends.sh.in`

- Status: `OK`
- - Purpose: Lints `checkdepends` entries (name validity and optional version constraints).
- - Important symbols/config: `lint_checkdepends`; parses with extglob (`name=${entry%%@(<|>|=|>=|<=)*}`) and validates with `lint_one_pkgname`/`check_fullpkgver`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/conflicts.sh.in`

- Status: `OK`
- - Purpose: Validates `conflicts` array entries for package-name syntax and full-version grammar.
- - Important symbols/config: `lint_conflicts`; extglob-based name/operator/version split; `lint_one_pkgname`, `check_fullpkgver`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/depends.sh.in`

- Status: `OK`
- - Purpose: Lints runtime `depends` entries across merged package attributes.
- - Important symbols/config: `lint_depends`; extglob parse flow; special-case around empty version string (`FS#58776` reference in comment).

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/epoch.sh.in`

- Status: `OK`
- - Purpose: Provides epoch integer validation and top-level lint for `epoch`.
- - Important symbols/config: `check_epoch`, `lint_epoch`; accepts optional `type` for contextual error text.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/fullpkgver.sh.in`

- Status: `OK`
- - Purpose: Validates full package version expressions in EVR style (`epoch:pkgver-pkgrel`).
- - Important symbols/config: `check_fullpkgver`; split policy follows `version.c:parseEVR()` semantics (first colon, last hyphen).

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/install.sh.in`

- Status: `OK`
- - Purpose: Checks `install` script references exist for global and split-package scopes.
- - Important symbols/config: `lint_install`; builds `install_list` from global `install` plus `package_<pkg>()` overrides.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/makedepends.sh.in`

- Status: `OK`
- - Purpose: Lints `makedepends` entries (package-name grammar and optional version constraints).
- - Important symbols/config: `lint_makedepends`; extglob parser and `check_fullpkgver` validation chain.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/meson.build`

- Status: `OK`
- - Purpose: Build/install manifest for lint-pkgbuild module scripts.
- - Important symbols/config: `libmakepkg_module = 'lint_pkgbuild'`, `sources` list, `custom_target(...)`, `SCRIPT_EDITOR`, install path `datadir/makepkg/lint_pkgbuild`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/optdepends.sh.in`

- Status: `OK`
- - Purpose: Validates `optdepends` package references and optional version pinning.
- - Important symbols/config: `lint_optdepends`; strips descriptions via `${optdepends_list[@]%%:[[:space:]]*}`, then parses name/version with extglob.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/options.sh.in`

- Status: `OK`
- - Purpose: Validates `options` entries against known build/packaging options.
- - Important symbols/config: `lint_options`; accepted set is `packaging_options[@]` and `build_options[@]`, with optional `!` negation.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/package_function.sh.in`

- Status: `OK`
- - Purpose: Enforces correct presence/absence of `package()` vs `package_<pkg>()` functions.
- - Important symbols/config: `lint_package_function`; checks split vs single package logic using `have_function`, `pkgname[@]`, `pkgbase`, `BUILDFILE`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/package_function_variable.sh.in`

- Status: `OK`
- - Purpose: Restricts variable assignments inside `package_<pkg>()` to schema-approved override set.
- - Important symbols/config: `lint_package_function_variable`; checks both plain and arch-suffixed vars; skip list `pkgbuild_schema_package_overrides`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/pkgbase.sh.in`

- Status: `OK`
- - Purpose: Validates optional `pkgbase` naming rules.
- - Important symbols/config: `lint_pkgbase`; no-op if `pkgbase` unset, otherwise delegates to `lint_one_pkgname`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/pkgname.sh.in`

- Status: `OK`
- - Purpose: Defines canonical package-name lint rules and validates `pkgname` array.
- - Important symbols/config: `lint_one_pkgname`, `lint_pkgname`; rejects empty names, leading `-`/`.`, non-ASCII chars, and disallowed character classes.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/pkgrel.sh.in`

- Status: `OK`
- - Purpose: Validates `pkgrel` format and non-empty requirement.
- - Important symbols/config: `check_pkgrel`, `lint_pkgrel`; accepted pattern is `integer` or `integer.integer`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/pkgver.sh.in`

- Status: `OK`
- - Purpose: Validates `pkgver` string constraints.
- - Important symbols/config: `check_pkgver`, `lint_pkgver`; disallows empty values, whitespace, `/`, `:`, `-`, and non-ASCII characters.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/provides.sh.in`

- Status: `OK`
- - Purpose: Lints `provides` entries with package-name checks and optional `=version` validation.
- - Important symbols/config: `lint_provides`; explicitly rejects `<`/`>` comparators, allows only name or `name=version`.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/source.sh.in`

- Status: `OK`
- - Purpose: Detects sparse indexing in `source` arrays.
- - Important symbols/config: `lint_source`; compares highest index (`${idx[@]: -1}`) against array length.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/util.sh.in`

- Status: `OK`
- - Purpose: Shared utility helpers for lint modules.
- - Important symbols/config: `check_files_exist(kind, files...)` verifies each non-empty path is a regular file.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/variable.sh.in`

- Status: `OK`
- - Purpose: Enforces variable type discipline (array vs scalar) and disallows empty array members in schema arrays.
- - Important symbols/config: `lint_variable`, `lint_array`; uses `pkgbuild_schema_arrays`, `pkgbuild_schema_arch_arrays`, `pkgbuild_schema_strings` and split-package extraction helpers.

### `sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/xdata.sh.in`

- Status: `OK`
- - Purpose: Validates extended metadata entries in `xdata`.
- - Important symbols/config: `lint_xdata`; requires exact `key=value` form, non-empty key, and reserves key `pkgtype`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
