# Research: sources/base-system/util-linux/tests/ts/sfdisk/movedata

Source group: `group-009495-21c2bd948181`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/sfdisk/dos`
- **Purpose:** Exercises `sfdisk` DOS/MBR behavior: input grammar variants, dump/json output, partition activation, resizing (primary/extended/logical), and gap/default-placement logic.
- **Important symbols/configuration:**
  - `TS_DESC="MBR"`, `ts_scsi_debug_init dev_size_mb=50 sector_size=512 physblk_exp=3`
  - Heavy use of `--unit S`, `--no-reread`, `-N<partno>`, `--activate`, `--dump`, `--json`
  - Subtests include parser edge cases (`simple-commas`, `simple-space`, `read-dump-case`) and layout semantics (`default-vs-gap*`, `sizes-vs-gaps`)
- **Dependencies:** `functions.sh` harness APIs, `sfdisk`, `wipefs`, `udevadm`, root privileges, `scsi_debug` test device.
- **Integration role:** Regression coverage for libfdisk DOS label parsing/writing and resize logic; validates compatibility with old/new dump formats in MBR mode.
- **Risks:** Sensitive to kernel/udev timing (`udevadm settle`), and to subtle parser/output changes; many tests rely on textual command behavior rather than explicit in-script assertions.
- **Study notes:** Good map of accepted DOS script syntax (commas, spaces, case-insensitive keys, default fields) plus tricky extended/logical partition resize scenarios.

### `sources/base-system/util-linux/tests/ts/sfdisk/dump`
- **Purpose:** Verifies `sfdisk --dump` script compatibility across historical formats and round-trip restore behavior.
- **Important symbols/configuration:**
  - Subtests: `v2.32`, `v2.35`, `current`, `no-device-names`, `no-device-names-json`
  - GPT dump inputs differ by presence of `sector-size` field
  - Validation via `sfdisk --list -o START,END,SIZE,UUID,TYPE,NAME`
- **Dependencies:** `functions.sh`, `sfdisk`, `wipefs`, `udevadm`, root, `scsi_debug` (100 MB).
- **Integration role:** Backward-compatibility guard for persisted partition scripts and tooling that consumes/produces dump formats.
- **Risks:** Output-format drift in `--list`/`--dump` can break expected baselines; relies on deterministic UUID/geometry handling.
- **Study notes:** Captures a clear evolution path of dump schema and tests that modern `sfdisk` still accepts older script variants.

### `sources/base-system/util-linux/tests/ts/sfdisk/gpt`
- **Purpose:** Broad GPT-focused coverage: defaults, per-partition metadata APIs, attribute parsing (valid/invalid), dump/json/list, resize, and partition reordering.
- **Important symbols/configuration:**
  - `TS_DESC="GPT"`, `ts_scsi_debug_init ... dev_size_mb=50`
  - Metadata commands: `--part-uuid`, `--part-label`, `--part-type`, `--part-attrs`
  - Attribute syntax variants: named flags, spaced/comma-separated, `GUID:<n>`, numeric, hex, reserved/invalid tokens
  - Uses `fdisk` (`echo -ne 'x\nD\n'`) to display/verify GPT attributes
- **Dependencies:** `functions.sh`, `sfdisk`, `fdisk`, `wipefs`, `udevadm`, root.
- **Integration role:** Core regression suite for GPT control-plane features and parser resilience in util-linux/libfdisk.
- **Risks:** Very format-sensitive around attribute naming/error handling; comments indicate known behavior ambiguity (`--reorder` reread note).
- **Study notes:** Best single file for understanding accepted `--part-attrs` grammar and edge-case handling policy.

### `sources/base-system/util-linux/tests/ts/sfdisk/movedata`
- **Purpose:** Tests `sfdisk --move-data` correctness by moving partition start/size and checking data integrity.
- **Important symbols/configuration:**
  - `TS_DESC="movedata"`, `ts_scsi_debug_init dev_size_mb=100 sector_size=512`
  - Creates ext4 on `${TS_DEVICE}1`, stores baseline `CHECKSUM` from `TS_HELPER_MD5`
  - Subtests: `up` (`+1000,`), `down` (`-500,`), `non-overlay` (`+30M,`)
  - Local `checksum()` reports mismatch to `TS_OUTPUT`
- **Dependencies:** `functions.sh`, `sfdisk`, helper md5 tool (`TS_HELPER_MD5`), `mkfs.ext4`, `udevadm`, root.
- **Integration role:** Data-safety regression for online partition relocation logic.
- **Risks:** Integrity check is coarse (single md5 pass); assumes partition node remains valid after geometry edits.
- **Study notes:** Useful minimal pattern for validating destructive partition operations with content checks, not just metadata checks.

### `sources/base-system/util-linux/tests/ts/sfdisk/resize`
- **Purpose:** Matrix-test of `sfdisk -N` resize/move syntax across DOS and GPT labels, plus unsorted DOS layout edge case.
- **Important symbols/configuration:**
  - Arrays `COMM[]` and `NAME[]` define command vectors: absolute/relative moves, grow/shrink, `,+` max-grow, combined move+resize
  - `test_label_resize()` runs the same matrix for `dos` then `gpt`
  - Extra scenarios after appending partitions: middle reduction and max-grow of last
  - Final `dos-unsorted` checks free-space detection by offset/size rather than partition number
- **Dependencies:** `functions.sh`, `sfdisk`, `wipefs`, `udevadm`, root, `scsi_debug` (100 MB).
- **Integration role:** Systematic coverage of resize semantics and partition ordering assumptions in libfdisk.
- **Risks:** Command quoting inconsistency (`echo $cmd` once unquoted) and typo-like subtest names can reduce clarity; still effective for behavior coverage.
- **Study notes:** Strong reference for `sfdisk` resize command grammar and expected behavior across label types.

### `sources/base-system/util-linux/tests/ts/sfdisk/script`
- **Purpose:** Validates parser robustness for `sfdisk` script input syntax (field names, separators, spacing, quotes) and rejection of malformed lines.
- **Important symbols/configuration:**
  - Positive subtests: `type-and-id`, `separator`, `quotes`
  - Negative subtests: `broken-1`..`broken-5` for malformed assignment/quote/tokenization
  - Case-variant keys tested (`Id`, `id`, `type`, `Type`)
- **Dependencies:** `functions.sh`, `sfdisk`, `wipefs`, `udevadm`, root, `scsi_debug`.
- **Integration role:** Protects CLI/script UX compatibility and parser error handling for machine-generated or hand-written partition scripts.
- **Risks:** Parser behavior may shift with stricter/looser token rules; negative tests are especially sensitive to lexer/parser refactors.
- **Study notes:** Good source to infer what script syntax is intentionally permissive vs intentionally rejected.

### `sources/base-system/util-linux/tests/ts/sfdisk/wipe`
- **Purpose:** Tests wipe policy interactions when creating/overwriting partition tables and filesystem signatures.
- **Important symbols/configuration:**
  - `SFDISK_OPTS="--no-tell-kernel --no-reread"`
  - Subtests: `gpt-to-dos`, `gpt-to-dos-auto`, `fs-to-dos`, `partition`
  - Uses `--wipe=always` and `--wipe-partition=always`; validates residual signatures via `wipefs -O OFFSET,TYPE`
- **Dependencies:** `functions.sh`, `sfdisk`, `wipefs`, `mkswap`, `udevadm`, root, `scsi_debug`.
- **Integration role:** Regression checks for safe table transitions and signature cleanup behavior on whole-disk and partition scopes.
- **Risks:** Depends on signature detection behavior of `wipefs`; kernel/udev timing can affect visibility of new/removed signatures.
- **Study notes:** Clarifies expected automatic wiping when switching PT labels, even without explicit `--wipe=always` in some flows.

