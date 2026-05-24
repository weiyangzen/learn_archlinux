# Research: sources/base-system/e2fsprogs/tests/i_bitmaps/image.bz2

Source group: `group-001827-9a90b7d46d43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/i_bitmaps/expect`

- **Purpose**
  - This is the golden expected output for the `i_bitmaps` test, used by `cmp -s $OUT $EXP` in the test script.
  - The shown content is a diff-style fragment (`46,52d45`) indicating specific journal-related lines are expected to be absent from a compared output.

- **Important symbols / configuration**
  - Diff command notation `46,52d45` means lines 46–52 from one side are deleted to match line 45 on the other side.
  - Removed fields include:
    - `Journal features`
    - `Total journal size/blocks`
    - `Max transaction length`
    - `Fast commit length`
    - `Journal sequence/start`

- **Dependencies**
  - Consumed indirectly by the shell `script` via `cmp`/`diff`.
  - Depends on stable formatting from `dumpe2fs` output after filtering.

- **Integration role**
  - Final pass/fail oracle for the test: if runtime log differs from this file, test fails and `.failed` diff is generated.

- **Risks**
  - Fragile against `dumpe2fs` output format/version changes.
  - Journal metadata behavior differences across ext4 feature sets can cause false failures.

- **Study notes**
  - Treat this file as a compatibility contract for output text, not filesystem semantics.
  - The deleted journal lines suggest this test intentionally normalizes or ignores journal detail mismatch in this scenario.

---

### `sources/base-system/e2fsprogs/tests/i_bitmaps/image.bz2`

- **Purpose**
  - Compressed test fixture filesystem image used as input to the bitmap read/write test.

- **Important symbols / configuration**
  - Binary `bzip2` payload; no human-readable structure is available from the provided snippet.
  - Decompressed in script to `$TMPFILE` before test execution.

- **Dependencies**
  - Requires `bzip2 -d` at runtime.
  - Consumed by `e2image` and `dumpe2fs` in subsequent test steps.

- **Integration role**
  - Provides deterministic on-disk filesystem state for reproducing bitmap behavior under test.

- **Risks**
  - Opaque fixture: hard to audit changes without decompressing and inspecting metadata.
  - Potential brittleness if toolchain behavior changes for old/new ext filesystem features encoded in the image.

- **Study notes**
  - For deeper analysis, decompress and inspect with `dumpe2fs`, `debugfs`, and checksum tracking in version control.

---

### `sources/base-system/e2fsprogs/tests/i_bitmaps/script`

- **Purpose**
  - End-to-end regression test for **e2image bitmap read/write** fidelity by comparing `dumpe2fs` views of original FS vs generated `.e2i` image.

- **Important symbols / configuration**
  - `test_description="e2image bitmap read/write test"`
  - Key vars:
    - `IMAGE=$test_dir/image.bz2`
    - `OUT=$test_name.log`
    - `EXP=$test_dir/expect`
    - `TMPFILE`, `test_dir`, `cmd_dir`, `E2IMAGE`, `DUMPE2FS` come from harness environment.
  - Command flow:
    1. Decompress fixture to `$TMPFILE`.
    2. Run `$E2IMAGE $TMPFILE $TMPFILE.e2i`.
    3. Dump metadata from source and image (`$DUMPE2FS`, `$DUMPE2FS -i`).
    4. `diff` the two dumps into log.
    5. Normalize log via `filter.sed` and temp-path substitution.
    6. Compare normalized log with expected file; emit `ok` or `.failed`.

- **Dependencies**
  - External tools: `bzip2`, `diff`, `sed`, `mv`, `cmp`, `rm`, `touch`.
  - e2fsprogs tools in env: `e2image`, `dumpe2fs`.
  - Shared filter script: `$cmd_dir/filter.sed`.

- **Integration role**
  - Standard e2fsprogs test-harness style script producing deterministic pass/fail artifacts (`.ok` / `.failed`) and cleanup.

- **Risks**
  - Minimal shell quoting (`$TMPFILE`, etc.) could break with spaces/special chars.
  - Output-text comparison is sensitive to benign formatting changes.
  - Cleanup uses `rm -rf` on computed paths; correctness depends on safe harness-provided `TMPFILE`.

- **Study notes**
  - Core invariant: `dumpe2fs(original)` should match `dumpe2fs(-i e2image-output)` after normalization.
  - If failures appear, inspect:
    1. raw `$OUT` before filtering,
    2. `filter.sed` transformations,
    3. journaling-related expected differences in `expect`.

