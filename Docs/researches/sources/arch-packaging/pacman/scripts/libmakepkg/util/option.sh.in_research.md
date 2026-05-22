# Research: `option.sh.in`

## Purpose
Implements option resolution logic for makepkg build/package flags across config and PKGBUILD scopes.

## Important Symbols / Config
- `in_opt_array(needle, haystack...)`:
  - Returns `0` if `needle` found, `1` if `!needle` found, `127` if absent.
  - Iterates from end to start so later entries override earlier ones.
- `check_opt_array(option, expected[y|n], haystack...)`: compares effective state to expectation.
- `check_option(option, expected)`: resolves precedence across `OPTIONS`, PKGBUILD `options`, and `options_$CARCH` (nameref).
- `check_buildenv(option, expected)`: checks `BUILDENV` only.
- `check_buildoption(option, expected)`: resolves across `BUILDENV` and PKGBUILD `options` with PKGBUILD precedence.

## Dependencies
- Requires globals populated by config/PKGBUILD parsing: `OPTIONS`, `BUILDENV`, `options`, `CARCH`, `options_$CARCH`.
- No direct sourced modules in this file.

## Integration Role
Policy engine used by packaging flow to decide behaviors like stripping, debugging, docs retention, etc.

## Risks
- Return code `127` means “not specified,” which callers must handle explicitly; treating it as generic failure may cause logic bugs.
- Nameref use (`declare -n`) ties compatibility to Bash versions supporting it.

## Study Notes
- The forward-facing helpers encode precedence rules; callers should avoid reimplementing option merge logic.
