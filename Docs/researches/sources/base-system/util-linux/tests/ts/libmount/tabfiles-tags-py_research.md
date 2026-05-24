# Research: sources/base-system/util-linux/tests/ts/libmount/tabfiles-tags-py

Source group: `group-009450-0e956bf95562`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/context`
- **Purpose:** End-to-end C helper test for `libmount` context mount/umount flows using device path, `LABEL=`, `UUID=`, mountpoint, flags, loop images, and `x-/X-mount.mkdir`.
- **Important symbols/configuration:** `TESTPROG=$TS_HELPER_LIBMOUNT_CONTEXT`, `LABEL`, generated `UUID`, `TS_DEVICE` from `ts_scsi_debug_init`, subtests `mount-*`/`umount-*`.
- **Dependencies:** root, `fdisk/findmnt/mount/umount/uuidgen`, `mkfs.ext2/ext4`, `udevadm`, harness funcs from `functions.sh`.
- **Integration role:** Validates libmount context API behavior against real kernel mount state (`findmnt`, `/proc/mounts`) and userspace-only option handling (`x-*`, `X-*`).
- **Risks:** Race/flakiness around udev and mount teardown (explicit `sleep`/`udevadm settle`); kernel/version-sensitive option outputs; test message typo (`ext2` in error while checking ext4).
- **Study notes:** Good reference for expected CLI semantics of helper-backed context operations, especially remount and loop mounting.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/context-py`
- **Purpose:** Python binding parity test for the same context workflows as `context`.
- **Important symbols/configuration:** `ts_init_py libmount`, `TESTPROG=$TS_HELPER_PYLIBMOUNT_CONTEXT`, `TS_KNOWN_FAIL=yes` under ASAN/UBSAN.
- **Dependencies:** Same system tools/filesystem prerequisites as C test, plus Python runtime and py helper script.
- **Integration role:** Confirms Python wrapper behavior tracks C helper behavior for mount targets, tags, options, and loop devices.
- **Risks:** Sanitizer-marked known failures; shares udev timing sensitivity; slightly different `findmnt` invocation form may affect portability.
- **Study notes:** Useful for spotting C-vs-Python API drift when updating libmount bindings.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/context-utab`
- **Purpose:** Tests libmount context interactions with explicit userspace mount table (`LIBMOUNT_UTAB`), including `uhelper` and optional btrfs subvolume handling.
- **Important symbols/configuration:** `export LIBMOUNT_UTAB="$TS_OUTPUT".utab`, `--mount -o uhelper=foo,...`, optional `subvol=sub` path.
- **Dependencies:** root, `fdisk/mount/umount/wipefs/uuidgen`, `mkfs.ext4`, optional `mkfs.btrfs` + `btrfs` tool.
- **Integration role:** Verifies utab bookkeeping for mount/add/remove/move-like scenarios where kernel mount table alone is insufficient.
- **Risks:** Optional btrfs branch creates environment-dependent coverage; subvolume option output intentionally skipped due kernel variance.
- **Study notes:** Key script for understanding what fields libmount must persist in utab and when entries must be removed.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/context-utab-py`
- **Purpose:** Python binding version of utab-focused context tests.
- **Important symbols/configuration:** `TESTPROG=$TS_HELPER_PYLIBMOUNT_CONTEXT`, `LIBMOUNT_UTAB` override, ASAN/UBSAN known-fail gating.
- **Dependencies:** Same as `context-utab` plus Python helper.
- **Integration role:** Checks py-libmount path correctly writes/cleans utab entries including `uhelper` and btrfs subvol mount options.
- **Risks:** Same environment-conditional btrfs coverage; grep patterns differ slightly from C variant (`grep -q $DEVICE` in one place) and can be less strict.
- **Study notes:** Compare with C variant for expected parity and minor assertion strictness differences.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/debug`
- **Purpose:** Validates debug mask configuration paths (code argument vs `LIBMOUNT_DEBUG` env string/int).
- **Important symbols/configuration:** `TESTPROG=$TS_HELPER_LIBMOUNT_DEBUG`; subtests `set-from-code`, `set-from-env-str`, `set-from-env-int`; expected hex mask extraction via `grep -o '0x.*'`.
- **Dependencies:** Only compiled debug helper and harness.
- **Integration role:** Guards debug flag parsing/priority behavior used for troubleshooting libmount internals.
- **Risks:** Assertion depends on helper output format including `0x...`.
- **Study notes:** Minimal but useful when changing debug category names or env parsing code.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/lock`
- **Purpose:** Stress/concurrency test for libmount lock handling (`mtab`-style lock contention).
- **Important symbols/configuration:** `TS_OPTIONAL=yes`, `NLOOPS=1000`, `NPROCESSES=50`, synchronized start via `--synctime`.
- **Dependencies:** compiled lock helper; shell background process handling.
- **Integration role:** Detects lock timeout/performance regressions under high contention.
- **Risks:** Timing-sensitive and host-load dependent; optional classification suggests non-determinism is expected.
- **Study notes:** Historic comments document old util-linux lock timeout weakness; useful baseline for scalability comparisons.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/loop`
- **Purpose:** Comprehensive loop device mount behavior tests (auto loop, explicit loop dev, reuse/conflict, options like `rw`).
- **Important symbols/configuration:** `verify_mount_dev()`, `BACKFILE=$(ts_image_init 10)`, subtests `file`, `file-o-loop`, `dev-loop`, `reuse`, `conflict`, `o-loop-val*`, `explicit-rw`.
- **Dependencies:** root, `mount/umount/findmnt/losetup`, `mkfs.ext2`, udev settle.
- **Integration role:** Validates libmount/`mount` interaction with loop allocation policy and conflict detection.
- **Risks:** Known race in parallel mode (`o-loop-val` skipped when `TS_PARALLEL=yes`); heavy reliance on udev timing after detach.
- **Study notes:** Strong source for loop reuse semantics (`--nooverlap`, explicit `loop=` behavior, error normalization via `sed`).

### FILE: `sources/base-system/util-linux/tests/ts/libmount/loop-overlay`
- **Purpose:** Tests overlapping/non-overlapping loop mappings using same image with offset/sizelimit combinations.
- **Important symbols/configuration:** `OFFSET=$(stat -c %s "$IMG")`, image grown with `dd ... oflag=append`, three expectation phases: second fail, both succeed, both fail.
- **Dependencies:** root, `losetup/mount/umount`, `mkfs.ext2`, `dd`, `stat`.
- **Integration role:** Ensures loop conflict detection is range-aware (offset/sizelimit), not just filename-based.
- **Risks:** Error-text normalization hides some diagnostic details; outcome can vary if loop conflict rules change in kernel/userspace.
- **Study notes:** Good targeted scenario for regression tests around loop range overlap logic.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/optlist`
- **Purpose:** Exercises option-list string API helper for append/prepend/set/get and linux-vs-user option filtering.
- **Important symbols/configuration:** `TESTPROG=$TS_HELPER_LIBMOUNT_OPTLIST`, quoted value case `context="foo,bar,gogo"`, `--get-flg`/`--get-str`.
- **Dependencies:** compiled optlist helper.
- **Integration role:** Unit-style guard for structured option-list manipulation logic used by higher-level mount option handling.
- **Risks:** Pure string-level tests; no kernel mount validation.
- **Study notes:** Focuses on list semantics and namespace filtering (linux/user) rather than single-key mutation.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/optstr`
- **Purpose:** Broad test matrix for low-level option-string operations: append/prepend/set/get/remove/split/flags/apply/dedup/match.
- **Important symbols/configuration:** `TESTPROG=$TS_HELPER_LIBMOUNT_OPTSTR`; key subtests include `apply-linux`, `apply-user`, `apply-user-*X*`, `deduplicate*`, `match`.
- **Dependencies:** compiled optstr helper.
- **Integration role:** Core correctness coverage for option parser/rewriter logic that feeds mount flag synthesis and userspace option preservation.
- **Risks:** Dense behavior matrix; flag constants (`0x...`) encode expectations that may be brittle if maps evolve.
- **Study notes:** Primary script to consult when changing `x-*`/`X-*`, `loop=`, or no* negation handling.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/tabdiff`
- **Purpose:** Tests mount table diff detection across synthetic mountinfo snapshots (mount, umount, remount, move).
- **Important symbols/configuration:** `TESTPROG=$TS_HELPER_LIBMOUNT_TABDIFF`, input fixtures under `$TS_SELF/files/mountinfo*`.
- **Dependencies:** compiled tabdiff helper and fixture files.
- **Integration role:** Verifies libmount’s table-diff engine that interprets state transitions between snapshots.
- **Risks:** Fixture-driven; coverage limited to encoded scenarios.
- **Study notes:** Fast regression target for diff algorithm changes.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/tabfiles`
- **Purpose:** Validates parsing and query operations on fstab/mtab/mountinfo/swaps and copy/find/is-mounted helpers.
- **Important symbols/configuration:** `TESTPROG=$TS_HELPER_LIBMOUNT_TAB`; many `--parse/--find-*` modes; output normalization via `sed` strips pointer addresses and parse line numbers.
- **Dependencies:** compiled tab helper plus fixture files; optional btrfs support for `is-mounted-btrfs`.
- **Integration role:** Main unit suite for libmount table parser and search APIs.
- **Risks:** Output post-processing can mask some parser detail; conditional btrfs test may be skipped.
- **Study notes:** Canonical coverage map for table file formats and lookup behavior.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/tabfiles-py`
- **Purpose:** Python binding parity tests for a subset of tabfile parse/copy/find behaviors.
- **Important symbols/configuration:** `ts_init_py libmount`, `TESTPROG=$TS_HELPER_PYLIBMOUNT_TAB`, sanitizer known-fail gating.
- **Dependencies:** Python helper plus same fixtures as C variant.
- **Integration role:** Confirms py-libmount table APIs remain consistent with expected parser/search behavior.
- **Risks:** Coverage subset is smaller than C test (fewer parse variants); sanitizer exceptions reduce strictness.
- **Study notes:** Use alongside C variant to detect wrapper-specific deviations.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/tabfiles-tags`
- **Purpose:** Tests tag resolution (`LABEL=`, `UUID=`, devname) and forward lookup behavior in generated fstab entries.
- **Important symbols/configuration:** fixed UUID, generated ext2 FS on `TS_DEVICE`, `FSTAB="$TS_OUTDIR/fstab"`, multiple same-device entries to test selection order.
- **Dependencies:** root, `mkfs.ext2`, scsi_debug device provisioning, udev settle.
- **Integration role:** Verifies normalization/resolution logic between human tags and concrete device identifiers in table search.
- **Risks:** Depends on deterministic lookup precedence when duplicate-equivalent sources exist.
- **Study notes:** Useful for understanding `--find-forward` behavior when fstab has label/uuid/dev aliases for one device.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/tabfiles-tags-py`
- **Purpose:** Python binding version of tag-resolution tests from `tabfiles-tags`.
- **Important symbols/configuration:** same fixed LABEL/UUID and staged fstab mutations; uses py tab helper.
- **Dependencies:** root, `mkfs.ext2`, Python helper, scsi_debug.
- **Integration role:** Checks py-libmount tag/device lookup parity against C behavior.
- **Risks:** `ts_udevadm_settle "$DEVICE" ...` appears to use undefined `DEVICE` (likely intended `TS_DEVICE`), potentially reducing synchronization reliability.
- **Study notes:** Compare directly to C variant; this script is a good candidate for cleanup due to the settle-variable inconsistency.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/update`
- **Purpose:** Tests mutating table state via helper: utab add/move/remount/remove and fstab replace.
- **Important symbols/configuration:** `LIBMOUNT_UTAB`, `LIBMOUNT_FSTAB` overrides; note about `TS_OUTPUT` being subtest-scoped while using global side files.
- **Dependencies:** compiled update helper and `fstab.comment` fixture.
- **Integration role:** Validates write/update paths (not just parse/read), including correct persistence across sequential operations.
- **Risks:** Relies on side-effect files and subtest output scoping; ordering assumptions are important.
- **Study notes:** Best single script for understanding expected utab mutation semantics.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/update-py`
- **Purpose:** Python binding check for fstab replace operation.
- **Important symbols/configuration:** only `fstab-replace` subtest, output suppressed from helper command, then resulting file is copied for harness comparison.
- **Dependencies:** Python update helper, fixture `fstab.comment`.
- **Integration role:** Minimal parity guard for py write-path support.
- **Risks:** Narrow scope (no py utab mutation coverage here).
- **Study notes:** Complements `update` but does not fully mirror its scenario set.

### FILE: `sources/base-system/util-linux/tests/ts/libmount/utils`
- **Purpose:** Unit tests for generic libmount utility helpers (fstype/option matching, prefix/suffix checks, mountpoint detection, kernel cmdline parsing).
- **Important symbols/configuration:** `TESTPROG=$TS_HELPER_LIBMOUNT_UTILS`; `LIBMOUNT_KERNEL_CMDLINE` points to fixture for deterministic cmdline parsing tests.
- **Dependencies:** compiled utils helper; `/proc` presence for mountpoint tests.
- **Integration role:** Covers reusable utility primitives that other mount/table components depend on.
- **Risks:** Environment-sensitive `/proc` assumptions; behavior around negated options (`no*`) must stay consistent with option-parser logic elsewhere.
- **Study notes:** Good low-level sanity suite when refactoring shared utility functions.

