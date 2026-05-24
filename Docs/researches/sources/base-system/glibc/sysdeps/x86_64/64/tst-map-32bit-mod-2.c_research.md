# Research: sources/base-system/glibc/sysdeps/x86_64/64/tst-map-32bit-mod-2.c

Source group: `group-003231-3a39b6570f09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/x86_64/64/Implies-after`

- **Purpose**: Declares that this sysdeps layer implies `wordsize-64` after selection, anchoring this directory to 64-bit word-size behavior.
- **Important symbols/config**: Single token `wordsize-64`.
- **Dependencies**: Glibc sysdeps resolution mechanism (implicit dependency ordering).
- **Integration role**: Ensures x86_64/64 variant inherits 64-bit assumptions in build/config selection.
- **Risks**: Low; mis-ordering or wrong implication would cause subtle ABI/config mismatches.
- **Study notes**: Useful when tracing why 64-bit-only tests/tunables are active in this subtree.

## `sources/base-system/glibc/sysdeps/x86_64/64/Makefile`

- **Purpose**: Registers and wires x86_64 ELF tests for 32-bit-preferred executable mappings, including module dependencies and per-test environment.
- **Important symbols/config**:
  - `tests-map-32bit`: `tst-map-32bit-1a`, `1b`, `2`.
  - `*-no-pie = yes`: disables PIE for these tests.
  - `modules-map-32bit`: shared objects `tst-map-32bit-mod`, `-mod-2`.
  - Env injection:
    - `tst-map-32bit-1a-ENV = LD_PREFER_MAP_32BIT_EXEC=1`
    - `tst-map-32bit-1b-ENV = GLIBC_TUNABLES=glibc.cpu.prefer_map_32bit_exec=1`
    - `tst-map-32bit-2-ENV = LD_PREFER_MAP_32BIT_EXEC=1`
  - `LDFLAGS-tst-map-32bit-mod-2.so += -Wl,-z,max-page-size=0x200000`.
- **Dependencies**: `subdir == elf`, `$(libsupport)`, glibc test harness conventions (`tests +=`, `modules-names +=`).
- **Integration role**: Connects tunable/env pathways to runtime mapping behavior checks in executable and DSO contexts.
- **Risks**:
  - Environment-sensitive tests can be flaky if launcher/env isolation is wrong.
  - Non-PIE requirement is deliberate; changing default link mode may invalidate assertions.
  - Large page-size linker flag in `-mod-2` specifically stress-tests mapping logic.
- **Study notes**: This file is the control plane for scenario coverage; source `.c` files are mostly shared bodies.

## `sources/base-system/glibc/sysdeps/x86_64/64/dl-tunables.list`

- **Purpose**: Defines x86-64-specific dynamic loader tunable `glibc.cpu.prefer_map_32bit_exec`.
- **Important symbols/config**:
  - Path: `glibc.cpu.prefer_map_32bit_exec`
  - `type: INT_32`, `minval: 0`, `maxval: 1`
  - `env_alias: LD_PREFER_MAP_32BIT_EXEC`
- **Dependencies**: Glibc tunables parser/runtime loader.
- **Integration role**: Bridges legacy env var (`LD_PREFER_MAP_32BIT_EXEC`) and tunables interface used by tests.
- **Risks**:
  - Range constrained to boolean-like 0/1; invalid values should be sanitized/rejected by tunables framework.
  - Security-sensitive area (loader env handling), so behavior differences under secure execution modes matter.
- **Study notes**: `tst-map-32bit-1a` and `1b` are paired to validate alias and direct tunable paths.

## `sources/base-system/glibc/sysdeps/x86_64/64/tst-map-32bit-1a.c`

- **Purpose**: Main test body verifying code placement below 4GiB when preference is enabled, for both main executable function and DSO function.
- **Important symbols/config**:
  - `do_test()` prints and verifies address of `do_test`.
  - `TEST_VERIFY ((uintptr_t) do_test < 0xffffffffUL)`.
  - Calls external `dso_check_map_32bit()`.
  - Includes `<support/test-driver.c>` for glibc test entry.
- **Dependencies**: `support/check.h`, glibc test driver, linked module exporting `dso_check_map_32bit`.
- **Integration role**: Core assertion logic reused by multiple test variants (`1a`, `1b`, `2` via include reuse).
- **Risks**:
  - Hard threshold `0xffffffffUL` is strict `<`; exact boundary behavior is intentional but brittle if expectations change.
  - Address-layout assumptions are architecture/toolchain/runtime dependent.
- **Study notes**: This is the canonical test logic file; other variants mostly alter launch/link conditions.

## `sources/base-system/glibc/sysdeps/x86_64/64/tst-map-32bit-1b.c`

- **Purpose**: Reuses `tst-map-32bit-1a.c` test body for tunables-based configuration path.
- **Important symbols/config**: Single include of shared source file.
- **Dependencies**: Build-system-provided env (`GLIBC_TUNABLES=glibc.cpu.prefer_map_32bit_exec=1`) from Makefile.
- **Integration role**: Confirms tunable path is equivalent to env alias path in behavior.
- **Risks**: Include-based test cloning can hide variant-specific differences if not tracked in Makefile env settings.
- **Study notes**: Behavior difference is externalized entirely in Makefile, not C code.

## `sources/base-system/glibc/sysdeps/x86_64/64/tst-map-32bit-2.c`

- **Purpose**: Reuses `tst-map-32bit-1a.c` for second scenario variant.
- **Important symbols/config**: Single include of shared source.
- **Dependencies**: Paired with `tst-map-32bit-mod-2.so` and linker flag `-z max-page-size=0x200000` via Makefile.
- **Integration role**: Exercises same assertions under altered shared-object page-size/link characteristics.
- **Risks**: Scenario relies on exact build/link flags; accidental flag drift weakens coverage.
- **Study notes**: Variant exists to test loader mapping behavior under different segment/page constraints.

## `sources/base-system/glibc/sysdeps/x86_64/64/tst-map-32bit-mod-2.c`

- **Purpose**: Second module variant that reuses base DSO test implementation.
- **Important symbols/config**: Includes `tst-map-32bit-mod.c`.
- **Dependencies**: Distinct link flags set in Makefile (`max-page-size=0x200000`).
- **Integration role**: Provides alternate-built DSO artifact for `tst-map-32bit-2`.
- **Risks**: Same source, different link config; easy to misread as redundant if Makefile context is missed.
- **Study notes**: Functional logic identical; value is in build-time ELF layout differences.

## `sources/base-system/glibc/sysdeps/x86_64/64/tst-map-32bit-mod.c`

- **Purpose**: DSO-side assertion helper ensuring library text/function address is below 4GiB when preference is active.
- **Important symbols/config**:
  - Internal `static void dso_do_test(void) {}` as address probe target.
  - Exported `dso_check_map_32bit()` prints and verifies address:
    - `TEST_VERIFY ((uintptr_t) dso_do_test < 0xffffffffUL)`.
- **Dependencies**: `support/check.h`, linked into test modules loaded by executable tests.
- **Integration role**: Complements executable-side check to validate mapping policy applies to shared libraries too.
- **Risks**:
  - Empty function used purely for address probe; optimization/link transformations could matter if build flags change aggressively.
  - Same strict `< 0xffffffffUL` threshold sensitivity as executable test.
- **Study notes**: Keep paired with `tst-map-32bit-1a.c` when reasoning about end-to-end mapping guarantees.

