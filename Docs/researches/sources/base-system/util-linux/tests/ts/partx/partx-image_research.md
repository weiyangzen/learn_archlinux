# Research: sources/base-system/util-linux/tests/ts/partx/partx-image

Source group: `group-009482-52d69cf15c35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/partx/partx`

**Purpose**
- End-to-end functional test for `partx` partition table probing/manipulation on a disposable SCSI debug block device.
- Verifies add/delete/update/list behavior and edge-case semantics (non-existent partition deletion, existing partition add).

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC`, `PARTS=3`: test metadata and expected partition count.
- `ts_scsi_debug_init dev_size_mb=50`: provisions test block device and sets global `TS_DEVICE`.
- `check_partition_count(cnt_want)`: counts `/sys/block/<dev>/<dev>*` entries (requires `shopt -s nullglob`) and asserts kernel-visible partition count.
- Subtests in order: `addpart`, `delpart`, `detect-parts`, `delete-all`, `add-all`, `update-one`, `delete-one`, `delete-non-existent`, `add-existing`, `change-by-range`.
- Uses an inline `sfdisk` DOS label with 3 partitions before main `partx` probes.

**Dependencies**
- Test harness: `functions.sh` (`ts_init`, `ts_init_subtest`, `ts_finalize_subtest`, `ts_finalize`, checks, logging).
- Required commands: `partx`, `addpart`, `delpart`, `sfdisk`, `udevadm`.
- Environment: root privileges (`ts_skip_nonroot`), kernel/sysfs partition reporting, working `scsi_debug`.

**Integration role**
- Regression coverage for util-linux `partx` behavior against real kernel partition state, not just command exit codes.
- Encodes expected policy: deleting non-existing partition (`ENXIO`) is treated as non-fatal.

**Risks / fragility**
- Timing/race sensitivity with uevents despite repeated `udevadm settle`.
- `check_partition_count` relies on sysfs naming convention `${devname}*`; unusual device naming could miscount.
- Heavy dependence on kernel modules/features and root environment can cause CI variability.

**Study notes**
- Good reference for exact CLI semantics of `partx` options: `--add/--delete/--update`, `--nr`, `--nr 0`, `--nr -1`.
- Comments reference historical fixes/commits for non-existent delete behavior; useful for compatibility expectations.

---

## FILE: `sources/base-system/util-linux/tests/ts/partx/partx-image`

**Purpose**
- Batch test that `partx` can parse/display partition metadata from compressed disk image fixtures.

**Important symbols / configuration**
- `TS_DESC="show images"`.
- `TS_IMGDIR="$TS_TOPDIR/ts/blkid/images-pt"`: source fixture directory (`*.img.xz`).
- For each image:
  - Decompress to `$TS_OUTDIR/images-pt/<name>.img` via `xz -dc`.
  - Run `$TS_CMD_PARTX <outimg>` in a per-image subtest.

**Dependencies**
- Test harness `functions.sh`.
- Required tools: `partx`, `xz`.
- Fixture availability under `ts/blkid/images-pt`.

**Integration role**
- Cross-format/static-fixture coverage complementing live-device tests in `partx`; helps detect parser regressions independent of kernel device state.

**Risks / fragility**
- Consumes disk space in output dir by materializing full `.img` files.
- If fixture set changes, test coverage/profile changes implicitly.
- Reports `"failed: $?"` but does not assert detailed output content, only command success/failure.

**Study notes**
- Useful template for fixture-driven CLI smoke tests in this harness.
- Coupling to `blkid` image corpus suggests shared partition-format regression assets across util-linux test areas.

