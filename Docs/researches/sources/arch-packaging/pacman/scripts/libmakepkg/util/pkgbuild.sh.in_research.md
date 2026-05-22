# Research: `pkgbuild.sh.in`

## Purpose
Provides PKGBUILD introspection and attribute extraction helpers, including split-package overrides, source aggregation, and version/arch helpers.

## Important Symbols / Config
- Introspection:
  - `have_function`, `grep_function` for PKGBUILD function detection/content matching.
- Data extraction/copy:
  - `array_build(dest, src)` robustly copies indexed/associative arrays.
  - `extract_global_variable`, `extract_function_variable`, `exists_function_variable`.
  - `get_pkgbuild_attribute(pkgname, attr, isarray, outputvar)` applies override rules.
  - `get_pkgbuild_all_split_attributes(attr, outputvar)` aggregates global + arch + split-package forms.
- Package metadata helpers:
  - `get_full_version()` handles epoch.
  - `get_pkg_arch([pkg])` resolves `any`/`CARCH` with `IGNOREARCH` and split-package relevance checks.
  - `print_all_package_names()` renders output package filenames and optional debug package variant.
- Source/integrity helpers:
  - `get_all_sources`, `get_all_sources_for_arch`.
  - `get_integlist()` detects hash algorithms from `*sums*` vars or falls back to `INTEGRITY_CHECK`.

## Dependencies
- Sources `util/schema.sh` (known hash algos and schema arrays).
- Implicit reliance on utilities (e.g., `in_array` from util module) and many global vars set by PKGBUILD/config context (`pkgname`, `arch`, `PKGDEST`, `PKGEXT`, `options`, etc.).

## Integration Role
Primary bridge between raw PKGBUILD shell variables/functions and structured decisions made by build/download/package stages.

## Risks
- Heavy use of `eval`/dynamic variable names; safe in trusted PKGBUILD execution model but fragile for untrusted input.
- Parsing function bodies via `declare -f`+regex can be sensitive to unusual formatting.
- Behavior depends on current shell state (e.g., extglob toggling and restoration).

## Study Notes
- Split-package override order: global first, then `package_<name>` overrides.
- Arch-specific arrays are merged explicitly, enabling per-architecture source/checksum declarations.
