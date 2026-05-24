# Research: sources/base-system/util-linux/tests/ts/lsns/netnsid-for-persistent-namespaces

Source group: `group-009471-458d6b2a770f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/lsns/filedesc`
- **Purpose:** Verifies `lsns` can resolve a namespace via inode obtained from an open file descriptor, even after the namespace path is removed from `/run/netns` (regression for issue `#1884`).
- **Important symbols/configuration:** `FD=4`, `NS=LSNS-TEST-FILEDESC-NS`, `FILE=/run/netns/$NS`; requires `ns-gettype-ok` and `ns-getuserns-ok` from `TS_HELPER_SYSINFO`; uses `ts_skip_nonroot`.
- **Dependencies:** `TS_CMD_LSNS`, `TS_CMD_LSFD`, `TS_HELPER_MKFDS`, `TS_HELPER_SYSINFO`, `ip`; harness helpers from `functions.sh`.
- **Integration role:** Cross-validates `lsfd` (`INODE` query) and `lsns` (`NS == inode` filter) for hidden/persistent namespace handling.
- **Risks:** Root and kernel-ioctl feature dependence; sensitive to `ip netns` behavior and race around namespace lifecycle.
- **Study notes:** Debug branch prints `lsfd`/`lsns` state and enables `LSNS_DEBUG=all`, useful for diagnosing namespace discovery path failures.

### `sources/base-system/util-linux/tests/ts/lsns/filter`
- **Purpose:** Tests `lsns` filter parsing/execution parity for `-Q` and `--filter` with user namespace data.
- **Important symbols/configuration:** `TS_KNOWN_FAIL="yes"` (linked to PR `#3205`), `FD=4`; `lsfd_expr="PID == ${PID} and ASSOC == \"user\""` then `lsns_expr="NS == $inode && NPROCS == 1"`.
- **Dependencies:** `TS_CMD_LSNS`, `TS_CMD_LSFD`, `TS_HELPER_MKFDS`; `lsfd-functions.bash` for `EPERM` and `lsfd_check_userns`; `ts_skip_qemu_user`.
- **Integration role:** Validates `lsns` filter engine against namespace inode sourced from `lsfd`, ensuring option aliases behave identically.
- **Risks:** User namespace creation can fail on restricted platforms (`EPERM`), and test is currently expected to fail upstream.
- **Study notes:** Good reference for expression-language interoperability (`lsfd` vs `lsns`) and platform-gated namespace tests.

### `sources/base-system/util-linux/tests/ts/lsns/ioctl_ns`
- **Purpose:** Checks namespace ownership/hierarchy fields (`NS,PNS,ONS`) for user and pid namespaces using ioctl-backed `lsns` behavior.
- **Important symbols/configuration:** Requires `HAVE_LINUX_NSFS_H`; uses FIFOs `FIFO_DATA`/`FIFO_WAIT` to synchronize parent/child namespace lifetimes; expected tuples:
  - userns: `child_userns my_userns my_userns`
  - pidns: `child_pidns my_pidns child_userns`
- **Dependencies:** `TS_CMD_LSNS`, `TS_CMD_UNSHARE`, `stat`, `mkfifo`, `touch`, `uniq`; readable `/proc/self/ns/user` and `/proc/self/ns/pid`.
- **Integration role:** Validates hierarchy semantics exposed by `lsns` against controlled `unshare` topology.
- **Risks:** Heavily kernel/permission dependent; FIFO coordination is timing-sensitive; skips when ioctl support unavailable (`lsns` exit code `2` probe).
- **Study notes:** Strong example of deterministic namespace topology testing via IPC synchronization.

### `sources/base-system/util-linux/tests/ts/lsns/netns-from-sock`
- **Purpose:** Confirms `lsns` can report an isolated network namespace discovered from socket references (no process count in namespace).
- **Important symbols/configuration:** Expected map: `TYPE=net`, `NPROCS=0`, `USER=root`, empty `PID`/`COMMAND`; `NS` filled from helper output.
- **Dependencies:** `TS_CMD_LSNS`, `TS_HELPER_MKFDS`, `TS_HELPER_SYSINFO`; `lsfd-functions.bash` for `EPERM`; root required.
- **Integration role:** Exercises non-proc namespace discovery path and verifies per-column output correctness under `--filter "NS == $NETNS"`.
- **Risks:** Depends on helper behavior (`foreign-sockets`) and kernel ioctl support; may fail under namespace restrictions.
- **Study notes:** Useful for understanding `lsns` behavior on namespaces with zero member processes but live kernel references.

### `sources/base-system/util-linux/tests/ts/lsns/netnsid`
- **Purpose:** Compares `lsns` `NETNSID` output with `ip`’s `link-netnsid`/`netns list-id` for a veth-connected network namespace.
- **Important symbols/configuration:** Creates `vetha/vethb`, moves peer into named netns, keeps target process alive via FIFO+`dd`; `LSNS_ID` from `lsns --task $PID`.
- **Dependencies:** `TS_CMD_LSNS`, `ip`, `dd`, `mkfifo`, `sed`; root + netns support.
- **Integration role:** Ensures `lsns` netns-id reporting aligns with canonical iproute2 view.
- **Risks:** Network setup fragility (`rtnetlink` errors), ordering/race around process lifetime, environment-specific netns behavior.
- **Study notes:** Demonstrates fallback logic when `ip -o link` lacks `link-netnsid` (uses `ip netns list-id`).

### `sources/base-system/util-linux/tests/ts/lsns/netnsid-for-persistent-namespaces`
- **Purpose:** Verifies `NETNSID`, `TYPE`, and `NSFS` for a persistent net namespace with no attached process.
- **Important symbols/configuration:** `NETNSID=$$`, namespace name derived from ID; uses `ip netns set` then per-column subtests via `netnsid_subtest`.
- **Dependencies:** `TS_CMD_LSNS`, `ip`; root + netns support.
- **Integration role:** Complements process-centric tests by covering persistent namespace metadata lookup through `lsns` filters.
- **Risks:** Assumes `ip netns set` support and stable namespace naming under `/run/netns`; output format coupling in `eval_NSFS` basename check.
- **Study notes:** Subtest pattern (`ts_init_subtest`/`ts_finalize_subtest`) is reusable for column-by-column validation.

### `sources/base-system/util-linux/tests/ts/lsns/nsfs`
- **Purpose:** Tests `lsns` `NSFS` output for a net namespace that has multiple filesystem paths (original `/run/netns/...` plus bind mount).
- **Important symbols/configuration:** `PATH1=/run/netns/ABC`, `PATH2=$TS_OUTDIR/XYZ`; bind mount via `mount -o bind`; checks both multiline and `--nowrap` comma-separated output forms.
- **Dependencies:** `TS_CMD_LSNS`, `TS_CMD_MOUNT`, `TS_CMD_UMOUNT`, `TS_HELPER_SYSINFO`, `ip`, `dd`, `touch`, `mkfifo`, `sed`; requires netns config + ioctl checks.
- **Integration role:** Validates `lsns` path enumeration/formatting when one namespace has multiple NSFS mountpoints.
- **Risks:** Root + mount permissions, cleanup sensitivity (umount/delete ordering), string-splitting assumptions for comma format.
- **Study notes:** `does_combination_include` encodes core assertion: both mount paths must be represented regardless of output layout.

