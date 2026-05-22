# Research: sources/arch-packaging/devtools/src/lib/util/makepkg.sh

## Purpose
Encapsulates common `makepkg`-driven workflows for source package generation, integrity checksum regeneration, and loading `makepkg.conf` into the calling shell environment.

## Important Symbols / Config
- `DEVTOOLS_INCLUDE_UTIL_MAKEPKG_SH`: include guard.
- `makepkg_source_package()`: runs `makepkg -F --source --nosign`; re-enters under `fakeroot` when not root.
- `makepkg_generate_integrity()`: runs `makepkg --geninteg`, with recursion guard `DEVTOOLS_GENERATE_INTEGRITY` to avoid re-entry loops.
- `makepkg_load_config()`: one-time config loader using `_makepkg_config_loaded` sentinel and `/usr/share/makepkg/util/config.sh`.
- Overrides in subshell:
  - `lint_pkgbuild()` no-op via `LIBMAKEPKG_LINT_PKGBUILD_SH=1`.
  - `write_srcinfo()` redirected to `print_srcinfo` via `LIBMAKEPKG_SRCINFO_SH=1`.

## Dependencies
- Internal: `lib/common.sh` (`setup_workdir`), `lib/util/srcinfo.sh` (`print_srcinfo`).
- External binaries/files: `fakeroot`, `makepkg`, `/usr/share/makepkg/util/config.sh`.

## Integration Role
Acts as a controlled bridge into `makepkg` internals while forcing tool-specific behavior (no signing, custom `.SRCINFO` writer, suppressed lint) required by higher-level packaging automation.

## Risks
- Relies on sourcing `/usr/bin/makepkg`; upstream implementation changes can alter expected side effects.
- Function overrides and exported `LIBMAKEPKG_*` flags are coupling points to makepkg internals.
- Uses shell `set +e -- ...` argument injection before sourcing makepkg; fragile if invocation semantics change.

## Study Notes
- Root/non-root split for `makepkg_source_package` is deliberate to preserve ownership/permission behavior while still using fakeroot emulation.
- Config loading is intentionally idempotent for library-like reuse.
