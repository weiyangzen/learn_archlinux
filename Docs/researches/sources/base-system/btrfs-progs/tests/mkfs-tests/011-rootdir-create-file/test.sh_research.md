# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/011-rootdir-create-file/test.sh

Source group: `group-001104-e8ccf8fa7233`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/011-rootdir-create-file/test.sh`

**Purpose**
- Regression test for `mkfs.btrfs --rootdir` behavior when output image path does not already exist.
- Verifies expected behavior from the comment: `mkfs.btrfs` should create a new file.
- Tracks regression tied to commit `460e93f25754` (noted in script comment).

**Important symbols / configuration**
- `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.
- `check_prereq mkfs.btrfs`: skips/fails early if required binary is unavailable.
- `tmp=$(_mktemp_dir mkfs-rootdir)`: creates temp dir (likely for harness bookkeeping; not otherwise referenced in this file).
- `img=$(_mktemp mkfs-rootdir)`: allocates a temp file path used as image target.
- `run_check "$TOP/mkfs.btrfs" -f --rootdir "$INTERNAL_BIN/Documentation/" "$img"`:
  - `-f`: force overwrite/create behavior.
  - `--rootdir ...`: seed filesystem from documentation directory.
  - `"$img"`: destination file expected to be created/used.
- `rm -rf -- "$img"`: cleanup of the image path.

**Dependencies**
- Bash test runtime.
- Harness variables/functions from `common`: `check_prereq`, `_mktemp_dir`, `_mktemp`, `run_check`, and env vars like `TEST_TOP`, `TOP`, `INTERNAL_BIN`.
- `mkfs.btrfs` binary under test.
- Source directory `$INTERNAL_BIN/Documentation/` must exist in test environment.

**Integration role**
- Part of `mkfs-tests` regression suite in `btrfs-progs`.
- Validates CLI file-target handling for non-device output paths (explicitly avoiding `TEST_DEV`).
- Helps guard against regressions in mkfs path status checks and rootdir image creation logic.

**Risks / edge considerations**
- Test relies on harness semantics of `_mktemp`: if it pre-creates the file, this may not fully exercise “non-existent destination” unless mkfs or harness removes it before use.
- Uses `rm -rf` on a path variable; safe here with quoted var and temp helper, but correctness depends on helper guarantees.
- No explicit assertion besides `run_check` exit status; behavior validation is coarse (success/failure only).

**Study notes**
- Compare with neighboring mkfs rootdir tests to see if there is a stricter assertion for “created file vs reused existing file.”
- Inspect harness `run_check` and `_mktemp` implementations to confirm exact preconditions this test establishes.
- Useful anchor when studying mkfs output target lifecycle and regression history around path status checks.

