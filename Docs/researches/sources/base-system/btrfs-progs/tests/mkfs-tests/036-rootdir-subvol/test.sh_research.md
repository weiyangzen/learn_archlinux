# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/036-rootdir-subvol/test.sh

Source group: `group-001129-83c768758c2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/btrfs-progs/tests/mkfs-tests/036-rootdir-subvol/test.sh`

**Purpose**
- Regression/behavior test for `mkfs.btrfs --rootdir` combined with `--subvol`.
- Verifies subvolume creation semantics, read-only/default flags, and hardlink handling when importing a directory tree into a fresh filesystem image.

**Important symbols and flow**
- Shared test harness setup:
  - `source "$TEST_TOP/common"` imports helpers and globals.
  - `check_prereq mkfs.btrfs` / `check_prereq btrfs` gate execution.
  - `setup_root_helper`, `prepare_test_dev` prepare privileged execution and a disposable block device (`$TEST_DEV`).
  - Temporary staging dir: `tmp=$(_mktemp_dir mkfs-rootdir)`.
- `basic(mode)`:
  - Builds a tree with `dir/subvol`.
  - Runs `mkfs` with `--rootdir "$tmp"` and `--subvol [mode:]dir/subvol`.
  - Checks FS consistency (`btrfs check`), mounts top-level (`subvolid=5`), and asserts:
    - Subvolume appears in `subvolume list`.
    - `ro` property matches mode (`ro` / `default-ro` => `true`; else `false`).
    - Default subvolume ID is `256` for `default`/`default-ro`, otherwise `5`.
- `basic_hardlinks()`:
  - Creates 3 hardlinks within one root tree and ensures link count remains `3` after mkfs/import.
- `split_by_subvolume_hardlinks(mode)`:
  - Creates hardlinks spanning root and would-be subvolume path.
  - After mkfs with `--subvol`, asserts split behavior:
    - Root file link count becomes `2`.
    - File inside subvolume becomes independent (`1`).
- Main loop:
  - Tests modes: `""`, `ro`, `rw`, `default`, `default-ro`.
  - Executes `basic` + `split_by_subvolume_hardlinks` for each, then `basic_hardlinks` once.

**Dependencies**
- External binaries: `mkfs.btrfs`, `btrfs`, `stat`, `cut`, coreutils.
- Test framework functions from `common`:
  - `run_check*`, `run_check_mkfs_test_dev`, mount/umount helpers, `_fail`.
- Requires privileged operations (filesystem creation/mount/check), mediated via `$SUDO_HELPER`.

**Integration role**
- Part of mkfs test suite for btrfs-progs.
- Specifically validates correctness of rootdir population with subvolume boundary semantics, including metadata flags and inode link behavior.
- Acts as guard against regressions in `mkfs.btrfs` import logic and subvolume option parsing.

**Risks / fragility**
- Assumes fixed default subvolume ID (`256`) for created subvol; could be brittle if internal ID allocation changes.
- Output parsing via `cut -d ' ' -f9` on `subvolume list` is format-sensitive.
- Relies on mount/check behavior and helper environment; failures may be environmental rather than functional.
- Mode string interpolation (`--subvol $1:path`) depends on shell word-splitting safety; current mode set is controlled and safe.

**Study notes**
- This test implicitly documents option semantics:
  - `ro:` and `rw:` control subvolume read-only property.
  - `default:` and `default-ro:` additionally set default subvolume.
- Hardlink split checks capture a key filesystem rule: links cannot span subvolume boundaries after import.
- Good companion areas to read next: mkfs rootdir importer implementation and parser for `--subvol` mode prefixes to connect expected IDs/properties to code paths.

