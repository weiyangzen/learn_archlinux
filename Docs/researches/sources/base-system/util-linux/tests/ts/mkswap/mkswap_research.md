# Research: sources/base-system/util-linux/tests/ts/mkswap/mkswap

Source group: `group-009476-7707af4e7b01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/mkswap/BE-4096.img.xz`
- **Purpose**: Golden test fixture (XZ-compressed swap image) for `mkswap` output validation.
- **Key configuration encoded by filename**: `BE` (big-endian header/layout) + `4096` page size.
- **Dependencies**: Consumed by the `mkswap` test script via `xz -dc` and compared with `cmp`.
- **Integration role**: Baseline artifact for subtests that run `mkswap -e big -p 4096` (and native mode when host byte order is big-endian).
- **Risks**: Binary fixture opacity; if `mkswap` format rules evolve, fixture drift causes hard-to-debug compare failures.
- **Study notes**: Treat as immutable expected output; inspect decompressed bytes only when diagnosing exact header mismatch.

## `sources/base-system/util-linux/tests/ts/mkswap/BE-8192.img.xz`
- **Purpose**: Golden fixture for big-endian swap image with larger page size.
- **Key configuration encoded by filename**: `BE` + `8192`.
- **Dependencies**: `xz` for decompression, `cmp` for byte-for-byte validation in test harness.
- **Integration role**: Validates `mkswap` behavior for non-default page size (`-p 8192`) under big-endian mode.
- **Risks**: Platform/test-env mismatch if page-size handling changes or `mkswap` output includes unstable fields.
- **Study notes**: Use alongside `BE-4096` to isolate page-size-specific regressions from endianness regressions.

## `sources/base-system/util-linux/tests/ts/mkswap/LE-4096.img.xz`
- **Purpose**: Golden fixture for little-endian swap image at 4096-byte page size.
- **Key configuration encoded by filename**: `LE` + `4096`.
- **Dependencies**: Same fixture pipeline (`xz -dc` + `cmp`) in `tests/ts/mkswap/mkswap`.
- **Integration role**: Baseline for `mkswap -e little -p 4096` and native mode on little-endian hosts.
- **Risks**: Any deterministic-field assumption (UUID/label/header layout) must stay aligned with script parameters.
- **Study notes**: Most common host-path fixture (little-endian systems), so failures here are high-signal.

## `sources/base-system/util-linux/tests/ts/mkswap/LE-8192.img.xz`
- **Purpose**: Golden fixture for little-endian swap image at 8192-byte page size.
- **Key configuration encoded by filename**: `LE` + `8192`.
- **Dependencies**: Decompressed and compared in test runtime.
- **Integration role**: Extends coverage to alternate page size in little-endian mode.
- **Risks**: Storage-format or metadata changes can invalidate fixture without obvious source-level clues.
- **Study notes**: Pair with `LE-4096` to verify page-size logic independently of byte order.

## `sources/base-system/util-linux/tests/ts/mkswap/mkswap`
- **Purpose**: End-to-end regression script for `mkswap`, validating deterministic image output across endianness/page-size modes plus offset and existing-file behavior.
- **Important symbols/configuration**:
  - `TS_TOPDIR`, `TS_DESC`, `. "$TS_TOPDIR"/functions.sh`: test harness wiring.
  - Required commands: `mkswap`, `sysinfo` helper, `xz`, `cmp`, `truncate`.
  - Fixed `UUID=4c08e1cd-3c82-46bf-a55b-0c3270d6dfeb`, fixed label `label` for deterministic comparisons.
  - Matrix: `PAGESIZE in {4096,8192}` × `ENDIANNESS in {native,little,big}`.
  - Uses `-F -s` path (create sized file via `mkswap`) and pre-truncated file path.
  - Extra subtests: `offset` (`-o`) and `file-existing` (repeat `-F` on existing file).
- **Dependencies**:
  - Harness functions: `ts_init`, `ts_init_subtest`, `ts_finalize_subtest`, `ts_log`, `ts_finalize`.
  - Fixture files `${BYTE_ORDER}-${PAGESIZE}.img.xz`.
  - `TS_HELPER_SYSINFO byte-order` for native mapping.
- **Integration role**: Guards `mkswap` output format stability and option semantics in util-linux test suite.
- **Risks**:
  - Strict byte-for-byte fixture compare is brittle to intentional format/metadata changes.
  - Suppressed stderr (`2>/dev/null` in many calls) can hide diagnostics.
  - Native-endian branch depends on helper correctness.
- **Study notes**:
  - Failures are easiest to triage by identifying which subtest name failed (`NATIVE-*`, `LE-*`, `BE-*`, `offset`, `file-existing`).
  - If updating expected format intentionally, regenerate all four `.img.xz` fixtures consistently with script parameters.

