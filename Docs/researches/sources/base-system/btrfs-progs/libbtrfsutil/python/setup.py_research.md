# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/setup.py

## Purpose
Build/install script for the `btrfsutil` CPython extension, including code generation for constants and version gating.

## Important Symbols / Config
- `get_version()`:
  - Imports generated `version.py` (`btrfs_util_py_version`).
  - Falls back to `0.0` only for `clean` or no-command invocation.
- `out_of_date(dependencies, target)` checks mtimes.
- `gen_constants()` parses `../btrfsutil.h` for `BTRFS_UTIL_ERROR_*` constants and generates `constants.c` with `PyModule_AddIntConstant` calls.
- `my_build_ext.run()`:
  - Regenerates `constants.c` when header is present and newer.
  - Validates fallback case when building from dist without git tree.
- Extension config:
  - Sources: `constants.c`, `error.c`, `filesystem.c`, `module.c`, `qgroup.c`, `subvolume.c`.
  - Include dirs: `['..']`; library dirs: `['../..']`; link lib: `btrfsutil`.

## Dependencies
- Requires setuptools and a compilable `libbtrfsutil` development environment.
- Depends on generated `version.py` (from `version.py.in`) and header path `../btrfsutil.h` when in source tree.

## Integration Role
Primary packaging/build orchestrator; ensures exported Python constants stay synchronized with C error enums.

## Risks
- Regex only captures `BTRFS_UTIL_ERROR_*` names; newly needed non-error constants would require script changes.
- Relative path assumptions (`../btrfsutil.h`, `../..`) can break if directory layout changes.

## Study Notes
- Script explicitly supports two modes: full source tree (regenerate constants) and distribution artifact (reuse pre-generated constants.c).
