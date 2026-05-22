# Research: sources/base-system/btrfs-progs/tests/misc-tests/039-receive-clone-from-current-subvolume/test.sh

## Purpose
This regression test validates `btrfs receive` clone-root selection when a received subvolume UUID already exists in the target filesystem. It ensures cloning uses the incoming subvolume context rather than an unrelated pre-existing subvolume, covering the bug described as: `receive: don't lookup clone root for received subvolume`.

## Important Symbols And Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and environment.
- `check_prereq btrfs`, `check_prereq mkfs.btrfs`: hard-gates required binaries.
- `setup_root_helper`, `prepare_test_dev`: establishes privileged execution and isolated test block device.
- `run_check_*` helpers: enforce fail-fast execution for mkfs, mount, command steps, and unmount.
- `TEST_MNT`: mountpoint where test dataset is created.
- `SUDO_HELPER`, `TOP/btrfs`: execute the project’s built `btrfs` tool under configured privilege wrapper.
- Send/receive artifacts:
- `subvol` is created, modified, set read-only, then exported with `btrfs send -f send.data subvol`.
- `first` and `second` are separate receive targets for replaying identical stream data.

## Dependencies
- Runtime tools: `bash`, `btrfs`, `mkfs.btrfs`, `dd`, `cp` (with `--reflink` support), `mkdir`, `mv`.
- Project harness dependency: `tests/common` definitions (`run_check`, device lifecycle, sudo wrapper, test paths).
- Filesystem capability dependency: reflink and send/receive behavior consistent with btrfs semantics.

## Integration Role
- Located in `tests/misc-tests`, this script acts as a targeted non-unit regression guard around receive-side clone logic.
- It is designed for the broader btrfs-progs test runner that provisions disposable devices and evaluates command exit status.
- Double receive (`first`, `second`) is intentional: it recreates the received-UUID collision condition that triggered the original regression.

## Risks
- Limited assertion depth: script currently checks command success paths only; it does not explicitly verify post-receive data extents, inode/linkage state, or clone provenance.
- Environment sensitivity: requires privileged mount/mkfs workflow and suitable test device setup; failures may be infra-related rather than functional regressions.
- Tooling assumptions: `cp --reflink` behavior and btrfs feature support can vary across host/toolchain combinations.

## Study Notes
- Minimal scenario construction:
- write random payload to `subvol/foo`
- reflink-copy to `subvol/bar`
- move `foo` into `subvol/dir`
- mark source subvolume read-only before send
- receiving the same stream twice is the key reproducer for received-UUID collision.
- If extending this test, add explicit verification (e.g., content checksums, clone/reference expectations) after each receive to strengthen regression detection.
