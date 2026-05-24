# Folder Research: sources/base-system/bash/examples/shellmath

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 10
- Recursive files: 10
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bash/examples/shellmath/LICENSE`

- Status: `OK`
- Contains the full GNU General Public License v3 text used by the shellmath example package. It defines redistribution, modification, patent, warranty, and liability terms.
- - Header line: `Shellfloat is copyright (c) 2020 by Michael Wood.`

### `sources/base-system/bash/examples/shellmath/README.md`

- Status: `OK`
- Project overview and usage guide for a Bash decimal arithmetic library (`shellmath`) plus demos and performance discussion.
- - Basic API: `_shellmath_add`, `_shellmath_subtract`, `_shellmath_multiply`, `_shellmath_divide`.

### `sources/base-system/bash/examples/shellmath/assert.sh`

- Status: `OK`
- Provides assertion helpers for shellmath tests, validating either returned string values or Bash return codes.
- - Functions: `_shellmath_assert_returnCode`, `_shellmath_assert_returnString`, `_shellmath_assert_functionReturn`.

### `sources/base-system/bash/examples/shellmath/faster_e_demo.sh`

- Status: `OK`
- Demonstrates computing Euler's number `e` with shellmath using the optimized no-subshell return-value flow.
- - `source shellmath.sh`

### `sources/base-system/bash/examples/shellmath/image.png`

- Status: `OK`
- Binary illustration asset referenced by `README.md` (`![image info](./image.png)`) for project presentation.
- - Path: `sources/base-system/bash/examples/shellmath/image.png`

### `sources/base-system/bash/examples/shellmath/runTests.sh`

- Status: `OK`
- Line-oriented test runner that parses `testCases.in`, maps each case to assertion calls, and prints per-line pass/fail results.
- - Entrypoint: `_main()`.

### `sources/base-system/bash/examples/shellmath/shellmath.sh`

- Status: `OK`
- Core Bash library implementing decimal arithmetic (`add`, `subtract`, `multiply`, `divide`) using shell builtins and integer math decomposition.
- - Constants/maps:

### `sources/base-system/bash/examples/shellmath/slower_e_demo.sh`

- Status: `OK`
- Reference/demo script computing `e` via Maclaurin series using conventional command substitution for shellmath calls.
- - `source shellmath.sh`

### `sources/base-system/bash/examples/shellmath/testCases.in`

- Status: `OK`
- Declarative test specification consumed by `runTests.sh` for validating shellmath helper and arithmetic behavior.
- - Syntax: `assertionType expectedValue functionUnderTest [args ...]`

### `sources/base-system/bash/examples/shellmath/timingData.txt`

- Status: `OK`
- Captured benchmark transcript comparing optimized shellmath arithmetic loops against `bc` for repeated operations.
- - Explicit setup in transcript: `__shellmath_isOptimized=1`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
