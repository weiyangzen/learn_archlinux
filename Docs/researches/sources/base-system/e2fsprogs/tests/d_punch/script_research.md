# Research: sources/base-system/e2fsprogs/tests/d_punch/script

Source group: `group-001588-8714b740eb04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/d_punch/expect`

**Purpose**
- Golden output for the `d_punch` regression test.
- Captures the full lifecycle: mkfs + initial fsck clean pass, debugfs extent dumps after punch operations, then fsck repair/optimization pass.

**Important symbols / configuration reflected in output**
- Filesystem shape: `65536` 1k blocks, `4096` inodes.
- Extent inspection via `debugfs ex /<file>` for `a`, `sample`, `b8..b15`, `c24..c31`, `d`, `e`, `f`.
- Repeated `Uninit` extent flags indicate intentionally uninitialized extents.
- Second fsck reports:
  - extent trees “could be shorter” (inodes 15–30), then auto-optimizes.
  - free-block count mismatches and fixes.
  - final `FILE SYSTEM WAS MODIFIED` and exit status `1` (expected for `-fy` repair run).

**Dependencies**
- Output format is tightly coupled to `debugfs` extent-print formatting and `e2fsck` diagnostic wording/order.
- Also depends on sed filtering used by the harness (`filter.sed`) to normalize volatile text.

**Integration role**
- Acts as the assertion target for `cmp` in the test script.
- Encodes expected behavior for punch-hole edge cases and fsck post-processing semantics.

**Risks**
- Very brittle to upstream wording/format changes in `debugfs`/`e2fsck`.
- Numeric block placement assumptions can drift with allocator behavior changes.
- A legitimate algorithm improvement may fail test due to textual delta, not correctness regression.

**Study notes**
- This test intentionally expects fsck to mutate metadata after crafted extent trees.
- The `b*`/`c*` families model start/end sparse punching patterns; `f` models very large sparse behavior with manually shaped mapping.

---

### `sources/base-system/e2fsprogs/tests/d_punch/name`

**Purpose**
- Human-readable test description: “punch sparse files and big files”.

**Important symbols / configuration**
- No logic; single-line label consumed by harness/UI output.

**Dependencies**
- Read by test framework variables (`test_description` pattern in script output).

**Integration role**
- Improves test report readability (`ok/failed` lines).

**Risks**
- Minimal; only risk is ambiguity if description no longer matches script behavior.

**Study notes**
- Description aligns with file families in script (`b*`, `c*`, and large file `f`).

---

### `sources/base-system/e2fsprogs/tests/d_punch/script`

**Purpose**
- End-to-end test driver that creates an ext4 image, crafts punched sparse/extents via debugfs commands, runs fsck before/after, filters output, and diffs against `expect`.

**Important symbols / configuration**
- Early skip if `DEBUGFS_EXE` missing.
- `FSCK_OPT=-fy`; first fsck expected clean (`exit 0`), second expected modifications (`exit 1` in golden file).
- Custom mkfs config (`$TMPFILE.conf`):
  - ext4 features include `extent`, `uninit_bg`, `64bit`, etc.
  - block size `1024`, inode size `256`, no `bigalloc`.
- `make_file()` helper writes a file, preallocates 40 blocks, then punches fixed holes (`10`, `13`, `26`, `29`).
- Test cases:
  - `a`: fully punched 40k file.
  - `sample`: baseline patterned file.
  - `b8..b15`: additional front-range punching (`punch /b$i $i 39`).
  - `c24..c31`: additional tail-range punching (`punch /c$i 0 $i`).
  - `d`, `e`: middle-range and partial-cluster scenarios.
  - `f`: large sparse layout using low-level debugfs extent/bmap operations then massive punch (`1..8998`).
- Normalization: `sed -f $cmd_dir/filter.sed`.

**Dependencies**
- External tools: `mke2fs`, `e2fsck`, `debugfs`, `gunzip`, `sed`, `cmp`, `diff`.
- Harness-provided env vars: `DEBUGFS_EXE`, `MKE2FS`, `FSCK`, `TMPFILE`, `test_name`, `test_dir`, `cmd_dir`, etc.
- Depends on debugfs command language (`fallocate`, `punch`, `ex`, `set_bmap`, `setb`, etc.).

**Integration role**
- Regression coverage for extent punching corner cases and fsck extent-tree optimization behavior.
- Produces deterministic log for compare-based CI gating.

**Risks**
- Likely bug/typo: in `expect.gz` branch, gunzip writes to `$EXP1` but `EXP` is set to `$test_name.tmp`; mismatch suggests wrong variable target.
- `make_file` parameters `start`/`flag` are unused; misleading API can confuse maintainers.
- Highly format-sensitive compare may fail across tool version output shifts.

**Study notes**
- Core invariant is not “no fsck changes,” but “specific, expected fsck repairs after crafted extents.”
- If updating tools changes diagnostics, update `filter.sed`/`expect` carefully rather than weakening coverage.

