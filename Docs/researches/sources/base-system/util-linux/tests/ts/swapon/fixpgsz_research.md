# Research: sources/base-system/util-linux/tests/ts/swapon/fixpgsz

Source group: `group-009500-89af15cbc8f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/swapon/devname`
- **Purpose**: Validates `swapon`/`swapoff` workflow when targeting swap by direct device path (loop device devname).
- **Important symbols/config**:  
  - `TS_TOPDIR`, `TS_DESC="by devname"`, `DEVICE=$TS_LODEV`  
  - Harness calls: `ts_init`, `ts_check_test_command`, `ts_skip_nonroot`, `ts_check_losetup`, `ts_device_init`, `ts_device_has`, `ts_die`, `ts_finalize`
- **Dependencies**: `mkswap`, `swapon`, `swapoff`, loop device setup, `/proc/swaps`, shared `functions.sh`.
- **Integration role**: Baseline positive-path test for device-name activation; other selector tests (`-L`, `-U`) build on this same core flow.
- **Risks/fragility**: Requires root and loop support; depends on `/proc/swaps` format (`^$DEVICE\b` grep); output post-processing removes permission warning text, which could mask environment-specific warning regressions.
- **Study notes**: Good reference for minimal swap lifecycle in harness style and expected success assertions.

### `sources/base-system/util-linux/tests/ts/swapon/fixpgsz`
- **Purpose**: Tests `swapon --fixpgsz` handling of swap signatures created with an incompatible page size.
- **Important symbols/config**:  
  - `TS_DESC="fix page size"`, `PAGESIZE=$($TS_HELPER_SYSINFO pagesize)`, computed `BADSIZE` (`64K` unless host is `64K`, then `4096`)  
  - `mkswap -L MyFooBarLabel --pagesize $BADSIZE`, `swapon --fixpgsz`
- **Dependencies**: Adds `TS_HELPER_SYSINFO` helper dependency; root/loop prerequisites; `/proc/swaps` verification.
- **Integration role**: Covers compatibility-recovery path rather than pure happy path, ensuring `swapon` can auto-fix page-size mismatch.
- **Risks/fragility**: Swallows command output (`&> /dev/null`), reducing diagnostic detail; assumes chosen `BADSIZE` is always “wrong” enough for the host scenario.
- **Study notes**: Key test for portability across architectures with different native page sizes.

### `sources/base-system/util-linux/tests/ts/swapon/fixsig`
- **Purpose**: Verifies `swapon` can activate swap even after signature is rewritten to `swsuspend` marker.
- **Important symbols/config**:  
  - `PAGESIZE` from `TS_HELPER_SYSINFO`  
  - Signature overwrite: writes `"S2SUSPEND "` via `dd` at offset `PAGESIZE - 10` (`bs=1`, `conv=notrunc`)  
  - Precondition check `ts_device_has "TYPE" "swsuspend"`
- **Dependencies**: `dd`, helper sysinfo, loop device, root, `mkswap/swapon/swapoff`, `/proc/swaps`.
- **Integration role**: Exercises signature-conflict recovery path and blkid-type transition before activation.
- **Risks/fragility**: Byte-level offset logic is precise and could fail if swap signature conventions change; suppressed stdout/stderr limits failure introspection.
- **Study notes**: Useful example of targeted on-device metadata mutation to force edge-case behavior.

### `sources/base-system/util-linux/tests/ts/swapon/label`
- **Purpose**: Tests activating swap by label via `swapon -L`.
- **Important symbols/config**:  
  - `TS_DESC="by label"`, `LABEL="testSwapLabel"`  
  - `mkswap -L $LABEL`, `ts_device_has "LABEL" $LABEL`, `ts_udevadm_settle "$DEVICE" "LABEL"`, `swapon -L $LABEL`
- **Dependencies**: udev settlement behavior, blkid-visible label metadata, root/loop, `/proc/swaps`.
- **Integration role**: Validates name-indirection path (metadata selector instead of devname), important for fstab-like workflows.
- **Risks/fragility**: Timing sensitivity around udev propagation (explicit settle mitigates); fixed label value could collide if test isolation fails.
- **Study notes**: Demonstrates required udev synchronization step before label-based `swapon`.

### `sources/base-system/util-linux/tests/ts/swapon/uuid`
- **Purpose**: Tests activating swap by UUID via `swapon -U`.
- **Important symbols/config**:  
  - `TS_DESC="by uuid"`  
  - `UUID=$(ts_uuid_by_devname "$DEVICE")`, `ts_udevadm_settle "$DEVICE" "UUID"`, `swapon -U $UUID`
- **Dependencies**: UUID extraction helper, udev metadata availability, root/loop, `mkswap/swapon/swapoff`, `/proc/swaps`.
- **Integration role**: Ensures UUID selector path works end-to-end, complementing devname and label selector coverage.
- **Risks/fragility**: Dependent on reliable UUID discovery and udev timing; grep assertion only checks presence in `/proc/swaps`, not options/priority fields.
- **Study notes**: Canonical reference for metadata-driven activation using UUID in this test suite.

