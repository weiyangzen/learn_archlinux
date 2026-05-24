# Research: sources/base-system/util-linux/tests/ts/libfdisk/mkpart-full

Source group: `group-009448-9c56a45e15c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/libfdisk/gpt`

**Purpose**
- Bash test script for util-linux `libfdisk` GPT behavior, focused on partition attribute parsing, retrieval, and mutation on a temporary disk image.

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC="GPT"`: test-suite metadata/bootstrap.
- `. "$TS_TOPDIR"/functions.sh`, `ts_init "$*"`: pulls common test harness functions.
- `TESTPROG="$TS_HELPER_LIBFDISK_GPT"`: helper binary under test for GPT attr get/set.
- `ts_check_test_command "$TESTPROG"`, `ts_check_test_command "$TS_CMD_SFDISK"`: hard preflight dependency checks.
- `TEST_IMAGE_NAME=$(ts_image_init 10)`: creates 10MB test image.
- Subtests:
  - `all-defaults`: writes GPT with `sfdisk`, including named + numeric attrs.
  - `all-defaults-with-typo`: intentionally misspelled attr token (`RequiredPartiton`) to exercise parser/error path.
  - `getattr`: calls helper `--getattr` for partitions 1 and 2.
  - `setattr`: helper sets raw bitmasks (`0xff00000000000000`, `0x4`), validated via `sfdisk --part-attrs`.

**Dependencies**
- Test harness API from `functions.sh` (`ts_*` functions).
- Environment-provided commands/vars: `TS_HELPER_LIBFDISK_GPT`, `TS_CMD_SFDISK`.
- Here-doc GPT spec consumed by `sfdisk`.

**Integration role**
- Acts as a regression test layer between CLI partition authoring (`sfdisk`) and libfdisk helper operations.
- Verifies round-trip attribute semantics (definition -> read -> write -> readback) for GPT metadata handling.

**Risks / edge cases**
- No explicit expected-output assertions shown in-script; pass/fail likely delegated to helper exit codes/log diffs in harness.
- Typo-case behavior depends on `sfdisk` parser policy; subtle parser changes may alter expected outcomes.
- Heavy reliance on environment variables means misconfigured CI can produce false negatives unrelated to GPT logic.

**Study notes**
- Good file to map GPT attribute token handling vs raw bitmask handling.
- Compare helper output/error logs from typo and normal paths to understand validation strictness.

---

## FILE: `sources/base-system/util-linux/tests/ts/libfdisk/mkpart`

**Purpose**
- Non-interactive partition creation smoke tests using libfdisk helper with simpler positional args (not full sector triplets).

**Important symbols / configuration**
- `TS_DESC="mkpart"`.
- `TESTPROG="$TS_HELPER_LIBFDISK_MKPART"`.
- Required commands: `sfdisk`, `wipefs`.
- `TEST_IMAGE_NAME=$(ts_image_init 15)`: 15MB image reused across subtests, reset via `wipefs`.
- Subtests:
  - `mbr`: primary-partition creation path.
  - `mbr-logic`: adds logical partition scenario.
  - `mbr-nopartno`: tests auto-numbering (`--nopartno`).
  - `gpt`: GPT creation path with multiple partition specs.
- Pattern: run helper -> `sfdisk --list` dump -> `ts_fdisk_clean` -> `wipefs` before next scenario.

**Dependencies**
- Harness functions (`ts_init_subtest`, `ts_finalize_subtest`, etc.).
- Helper binary `TS_HELPER_LIBFDISK_MKPART`.
- Disk inspection/reset tools: `sfdisk`, `wipefs`.

**Integration role**
- Quick compatibility/regression coverage for libfdisk partition creation API in non-interactive mode across MBR and GPT.
- Bridges helper-generated layouts with `sfdisk` output verification surface.

**Risks / edge cases**
- Largely “execution + listing” style; explicit assertions are indirect.
- Reusing one image with repeated wipe/reset can mask state-leak issues if wipe behavior changes.
- Ambiguous positional args (`1M ... -`) require knowledge of helper CLI contract; brittle if interface evolves.

**Study notes**
- Use alongside `mkpart-full` to distinguish “minimal/implicit” vs “fully specified” creation semantics.
- `--nopartno` behavior is key for understanding auto-assignment logic.

---

## FILE: `sources/base-system/util-linux/tests/ts/libfdisk/mkpart-full`

**Purpose**
- Exhaustive non-interactive partition creation tests where each partition is explicitly specified as `partno,start,size` (sector-oriented full spec), including positive and negative scenarios.

**Important symbols / configuration**
- `TS_DESC="mkpart-full"`.
- `TESTPROG="$TS_HELPER_LIBFDISK_MKPART_FULLSPEC"`.
- `TEST_IMAGE_NAME=$(ts_image_init 15)`.
- Frequent reset cycle: `ts_fdisk_clean` + `wipefs --all --force`.
- MBR-focused subtests:
  - Valid: `mbr-primary`, `mbr-primary-nopartno`, `mbr-logical`, `mbr-nopartno`, `mbr-space-gap`.
  - Error-oriented: `mbr-err-primary` (partno >4 without extended), `mbr-err-nospace` (overlap/collision), `mbr-err-logical` (logical outside extended bounds).
- GPT-focused subtests:
  - Valid: `gpt`, `gpt-nopartno`, `gpt-partno-gap`, `gpt-space-gap`.
  - Error-oriented: `gpt-err-overlap`.
- `ts_run` wraps helper calls; `sfdisk --list` used for post-state visibility.

**Dependencies**
- Harness API from `functions.sh`.
- Helper binary `TS_HELPER_LIBFDISK_MKPART_FULLSPEC`.
- External tools: `sfdisk`, `wipefs`.

**Integration role**
- Core behavioral matrix for libfdisk full-spec partition placement rules.
- Encodes policy expectations for numbering gaps, space gaps, overlap rejection, MBR logical/extended constraints, and GPT flexibility.

**Risks / edge cases**
- Script comments indicate intended error semantics, but no inline explicit expected exit-status assertions are visible here; correctness may depend on harness conventions/log comparison.
- Sector constants are hard-coded; layout assumptions can become fragile if default alignment policy changes.
- Potential typo in header comment (`specifuied`) is harmless but signals low-level script maintenance noise.

**Study notes**
- Best single file to infer libfdisk geometry validation rules from test intent.
- Negative subtests are particularly useful for deriving invariants:
  - MBR numbering/extended constraints are stricter.
  - GPT permits numbering gaps and space gaps but rejects overlap.

