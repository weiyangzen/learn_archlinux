# Research: sources/base-system/util-linux/tests/ts/lsfd/mkfds-unix-stream-requiring-sockdiag

Source group: `group-009466-2277d1bcda29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/lsfd/assoc-pidfs`
- **Purpose:** Validates `lsfd` pidfs association fields (`ASSOC == "pidfs"`) for a pidfd-backed target process.
- **Key symbols/config:** `ts_kernel_ver_lt 6 9` marks known-fail; compares `INODE`, `PIDFD.PID`, `PIDFD.COMM`, `PIDFD.NSPID` against helper outputs.
- **Dependencies:** `functions.sh`, `TS_CMD_LSFD`, `TS_CMD_GETINO`, `TS_HELPER_MKFDS`.
- **Integration role:** Regression test for newer pidfs behavior and pidfd metadata extraction.
- **Risks/study notes:** Kernel-version-dependent semantics; fragile if pidfs reporting or command name matching (`test_mkfds`) changes.

### `sources/base-system/util-linux/tests/ts/lsfd/column-ainodeclass`
- **Purpose:** Exercises `AINODECLASS` column for `pidfd` and `inotify` descriptors.
- **Key symbols/config:** Subtests loop `for C in pidfd inotify`; checks `ASSOC,STTYPE,AINODECLASS` on `FD==3`; skips pidfd unsupported; skips when pidfd is `REG` (pidfs instead of anon inode).
- **Dependencies:** `lsfd-functions.bash`, `TS_CMD_LSFD`, `TS_HELPER_MKFDS`.
- **Integration role:** Ensures column remains meaningful across kernel transition from anon inode to pidfs.
- **Risks/study notes:** Output depends on kernel internals (`STTYPE`); expected skip paths are intentional, not failures.

### `sources/base-system/util-linux/tests/ts/lsfd/column-deleted`
- **Purpose:** Verifies `DELETED` column behavior for deleted regular file vs normal read-only file.
- **Key symbols/config:** Two subtests: `make-regular-file ... delete=1` and `ro-regular-file`; queries `-o DELETED`.
- **Dependencies:** `TS_CMD_LSFD`, `TS_HELPER_MKFDS`, harness helpers.
- **Integration role:** Guards display semantics for deleted pathname handling.
- **Risks/study notes:** Relies on helper timing and filesystem unlink semantics; only checks command success plus output snapshot.

### `sources/base-system/util-linux/tests/ts/lsfd/column-kthread`
- **Purpose:** Tests `KTHREAD` column on kernel threads/system processes.
- **Key symbols/config:** Requires root; asserts PID 1=`systemd`, PID 2=`kthreadd`; queries `--threads` with `PID<3` and `ASSOC` in `{cwd,rtd}`.
- **Dependencies:** `ps`, `TS_CMD_LSFD`, `functions.sh`.
- **Integration role:** Validates thread-aware listing and kernel-thread marker column.
- **Risks/study notes:** Environment-specific (init system assumptions); can skip on non-systemd systems.

### `sources/base-system/util-linux/tests/ts/lsfd/column-mntid`
- **Purpose:** Validates `MNTID` for mapped file associations (`mem`, `shm`) against `findmnt` ID.
- **Key symbols/config:** Root-only, non-docker, `statx` feature required; file `/etc/passwd`; two `mmap` variants (`shared=false/true`) compared to `findmnt -o ID`.
- **Dependencies:** `TS_CMD_FINDMNT`, `TS_CMD_LSFD`, `TS_HELPER_MKFDS`.
- **Integration role:** Confirms mount-id extraction from VM mappings.
- **Risks/study notes:** Depends on kernel `statx` support and mapping association classification.

### `sources/base-system/util-linux/tests/ts/lsfd/column-mntid-nonroot`
- **Purpose:** Checks `MNTID` for process associations (`exe`, `cwd`, `rtd`) without root requirement.
- **Key symbols/config:** Computes expected IDs via `findmnt --target`; opens `ro-regular-file`; compares `lsfd -o MNTID` per association.
- **Dependencies:** `TS_CMD_FINDMNT`, `TS_CMD_LSFD`, `TS_HELPER_MKFDS`.
- **Integration role:** Complements root test by covering accessible association types.
- **Risks/study notes:** Namespace/container conditions can affect mount IDs; docker skip is built in.

### `sources/base-system/util-linux/tests/ts/lsfd/column-name`
- **Purpose:** Tests `NAME` and `KNAME` output across file/socket/pidfd/deleted-file cases.
- **Key symbols/config:** Cases `ro-regular-file`, `pidfd`, `socketpair`, plus deleted file subtest; normalizes volatile socket inode and pidfd source strings via `sed`; uses `lsfd_make_state_connected`.
- **Dependencies:** `lsfd-functions.bash`, `sed`, `TS_CMD_LSFD`, `TS_HELPER_MKFDS`.
- **Integration role:** Broad column-format regression guard for path/name rendering.
- **Risks/study notes:** Heavy normalization indicates kernel/output variability; review sed patterns when formats evolve.

### `sources/base-system/util-linux/tests/ts/lsfd/column-source`
- **Purpose:** Validates `SOURCE` for namespace-related associations.
- **Key symbols/config:** Builds OR-expression over namespace `ASSOC` values (`ipc`, `mnt`, `net`, etc.; note typo-like `cgorup` in list).
- **Dependencies:** `lsfd-functions.bash` loaded but not heavily used; `TS_CMD_LSFD`.
- **Integration role:** Smoke test for namespace source attribution.
- **Risks/study notes:** Association name list is static and may drift with new/renamed namespace labels.

### `sources/base-system/util-linux/tests/ts/lsfd/column-source-btrfs`
- **Purpose:** Verifies `SOURCE` format for file on btrfs (`btrfs:<minor>`).
- **Key symbols/config:** Creates/mounts btrfs image, computes `%Ld` minor via `stat`, compares `lsfd --raw -o SOURCE`.
- **Dependencies:** root, `mkfs.btrfs`, `dd`, `stat`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Filesystem-specific source encoding regression.
- **Risks/study notes:** Depends on coreutils `%Ld` availability and mount permissions; cleanup via trap is critical.

### `sources/base-system/util-linux/tests/ts/lsfd/column-source-with-root`
- **Purpose:** Tests `SOURCE` for SysV shared memory entries requiring root visibility.
- **Key symbols/config:** Subtest creates `sysvshm`; filters `NAME =~ "/SYSV.*"`; outputs `ASSOC,SOURCE`.
- **Dependencies:** root, non-docker, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Covers privileged IPC source mapping path.
- **Risks/study notes:** SysV IPC availability and permissions vary by environment.

### `sources/base-system/util-linux/tests/ts/lsfd/column-type`
- **Purpose:** Validates `TYPE` and `STTYPE` across representative descriptor kinds.
- **Key symbols/config:** Cases: regular file, pidfd, inotify, socketpair; pidfd unsupported skip; pidfd `STTYPE` normalized (`UNKN|REG`).
- **Dependencies:** `lsfd-functions.bash`, `TS_CMD_LSFD`, `TS_HELPER_MKFDS`.
- **Integration role:** Core typing regression for descriptor taxonomy.
- **Risks/study notes:** pidfd backend changes require normalization; socket setup arguments are case-specific.

### `sources/base-system/util-linux/tests/ts/lsfd/column-xmode`
- **Purpose:** Comprehensive test of `MODE` and `XMODE` bits (r/w/x/D/lock/multiplexing markers).
- **Key symbols/config:** Many subtests: read/write bits, execute bit, deleted bit, lock bits (`l`/`L`), lease, epoll `m` bit; conditional skips for qemu/root/not-supported locks.
- **Dependencies:** `lsfd-functions.bash`, `stat`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Main semantic regression suite for access/misc mode flags.
- **Risks/study notes:** Most environment-sensitive script in group; lock/lease support and permissions produce many expected skips.

### `sources/base-system/util-linux/tests/ts/lsfd/error-eaccess`
- **Purpose:** Verifies behavior when target path cannot be `readlink(2)`-ed under dropped privilege.
- **Key symbols/config:** Root-only; opens regular file, queries `ASSOC == "exe"` with `--_drop-privilege` and columns `UID,ASSOC,TYPE,SOURCE`.
- **Dependencies:** `TS_CMD_LSFD`, `TS_HELPER_MKFDS`.
- **Integration role:** Error-path coverage for permission-denied metadata fetch.
- **Risks/study notes:** Depends on kernel/proc permission model and `--_drop-privilege` internal option behavior.

### `sources/base-system/util-linux/tests/ts/lsfd/error-eperm`
- **Purpose:** Tests `lsfd` handling when `stat(2)` becomes inaccessible due to directory permission removal.
- **Key symbols/config:** Creates private dir/file; optionally launches helper as uid 1 via `setpriv`; strips dir perms before querying `ASSOC == "mem"`; restores/cleans afterward.
- **Dependencies:** `setpriv`, `chmod`, `dd`, file utils, `TS_CMD_LSFD`, `TS_HELPER_MKFDS`.
- **Integration role:** EPERM/EACCES robustness for mapped file metadata.
- **Risks/study notes:** Cleanup sequencing is important; permission model differs root vs non-root path.

### `sources/base-system/util-linux/tests/ts/lsfd/filter-broken-exp`
- **Purpose:** Negative tests for malformed `-Q` filter expressions.
- **Key symbols/config:** Executes invalid expressions (`(`, `)`, trailing garbage, unknown column); sanitizes bison syntax text in output/error logs via `sed`.
- **Dependencies:** `TS_CMD_LSFD`, `sed`.
- **Integration role:** Parser error handling and stable golden output.
- **Risks/study notes:** Error message wording volatility intentionally normalized.

### `sources/base-system/util-linux/tests/ts/lsfd/filter-floating-point-nums`
- **Purpose:** Validates floating-point comparisons in filter engine, especially `TIMERFD.INTERVAL`.
- **Key symbols/config:** Builds timerfd with `10.000050000` interval; tests range/equality operators and float literals around PID and interval fields.
- **Dependencies:** `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Query language numeric semantics regression.
- **Risks/study notes:** Precision/formatting edge cases; typo strings in echo labels are cosmetic.

### `sources/base-system/util-linux/tests/ts/lsfd/lsfd-functions.bash`
- **Purpose:** Shared helper library for lsfd tests (capability checks, normalizers, feature probes).
- **Key symbols/config:** Error-code constants (`EPERM`, `ENOPROTOOPT`, etc.); helpers like `lsfd_compare_dev`, `lsfd_make_state_connected`, `lsfd_check_sockdiag/vsock/userns/udp_lite`.
- **Dependencies:** Harness functions (`ts_*`), `TS_HELPER_MKFDS`, common tools (`sed`, `stat`, etc.).
- **Integration role:** Centralizes skip/fail logic and output normalization to keep test scripts concise.
- **Risks/study notes:** Many tests rely on exact skip semantics here; editing constants or helper behavior has wide blast radius.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-bpf-map`
- **Purpose:** Tests BPF map descriptor columns.
- **Key symbols/config:** Creates `bpf-map` (`map-type-id=2`, name), prints `BPF-MAP.TYPE`, raw type, and `BPF.NAME`; skips if syscall unsupported.
- **Dependencies:** root, non-docker, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Coverage for BPF map metadata decoding.
- **Risks/study notes:** Kernel BPF availability and permissions vary; explicit skip path handles it.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-bpf-prog`
- **Purpose:** Tests BPF program descriptor columns including ID/TAG consistency.
- **Key symbols/config:** Reads `PID ID TAG` from helper; compares against `BPF-PROG.ID` and `BPF-PROG.TAG` from lsfd.
- **Dependencies:** root, non-docker, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Ensures lsfd program metadata maps to kernel-reported identifiers.
- **Risks/study notes:** TAG/ID formatting must stay stable; unsupported kernels should skip.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-cdev-tun`
- **Purpose:** Validates tun device metadata and namespace columns (`TUN.IFACE`, `TUN.DEVNETNS`, `SOCK.NETNS`).
- **Key symbols/config:** Subtests for domestic/foreign netns (`unshare --net`); moves interface into alternate namespace and rechecks socket netns.
- **Dependencies:** root, `/dev/net/tun`, `ip`, `unshare`, `lsns`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Deep integration test for tun-specific parsers plus namespace handling.
- **Risks/study notes:** Highly environment-sensitive; relies on `ip netns` support and cleanup correctness.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-directory`
- **Purpose:** Tests directory FD reporting for root path `/`.
- **Key symbols/config:** Opens directory FD, checks columns and raw values (`PID`, `INODE`, `UID`, `USER`, `NLINK`); normalizes `largefile`/`noatime` flags.
- **Dependencies:** `findmnt`, `stat`, `id`, `sed`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Baseline regression for directory descriptor metadata and mount-flag side effects.
- **Risks/study notes:** Mount options and architecture-specific flags require normalization.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-eventfd`
- **Purpose:** Verifies eventfd metadata and cross-process endpoint linkage.
- **Key symbols/config:** Parent/child PIDs from helper; compares `NAME` and `EVENTFD.ID`; validates `ENDPOINTS` string formatting.
- **Dependencies:** `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Ensures inter-FD relation reporting for eventfd works across fork.
- **Risks/study notes:** Endpoint ordering/format is strict; brittle against output schema changes.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-eventpoll`
- **Purpose:** Tests eventpoll target FD column `EVENTPOLL.TFDS` in text and JSON modes.
- **Key symbols/config:** Creates epoll + target FDs; queries both normal and `-J`.
- **Dependencies:** `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Covers epoll relationship serialization.
- **Risks/study notes:** JSON field formatting changes can break golden files.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-foreign-sockets`
- **Purpose:** Checks `NAME`, `SOCK.NETNS`, `ENDPOINTS` for sockets created in another net namespace.
- **Key symbols/config:** Requires sockdiag; expected map via associative array; per-FD assertions.
- **Dependencies:** root, non-qemu, `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Regression for namespace-aware socket endpoint attribution.
- **Risks/study notes:** `unshare` may be blocked (`EPERM` skip); endpoint strings depend on helper naming.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-inotify`
- **Purpose:** Tests `INOTIFY.INODES.RAW` rendering and JSON array form.
- **Key symbols/config:** Watches `/proc` and `/proc/cmdline`; expected raw format `inode@maj:min` with newline separator; validates exact JSON blob.
- **Dependencies:** `findmnt`, `stat`, `sed`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Ensures inotify watch list extraction/serialization is stable.
- **Risks/study notes:** Order of entries appears assumed; strict JSON whitespace/content comparison is brittle.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-inotify-btrfs`
- **Purpose:** Inotify test on btrfs, including cooked `INOTIFY.INODES` (`inode@btrfs`) and raw values.
- **Key symbols/config:** Builds/mounts btrfs image; validates raw, JSON, and cooked outputs for mount root and file.
- **Dependencies:** root, `mkfs.btrfs`, `dd`, `findmnt`, `stat`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Filesystem-specific inotify formatting coverage.
- **Risks/study notes:** Mount setup and strict string comparisons are sensitive to environmental differences.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-mapped-packet-socket`
- **Purpose:** Validates mapped AF_PACKET socket columns, including protocol decoding and raw protocol.
- **Key symbols/config:** Loops over protocols (`0x10`, `10000`) and sock types (`RAW`,`DGRAM`); queries `PACKET.*` and `SOCK.PROTONAME`.
- **Dependencies:** root, non-docker, `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Packet-socket parser regression, including unknown protocol handling.
- **Risks/study notes:** Can skip if packet buffer attach unsupported (`ENOPROTOOPT`).

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-mmap-masked-file`
- **Purpose:** Ensures mmap inode attribution remains tied to original file even after bind-mount masking path.
- **Key symbols/config:** Creates `FILE_MASKED` and `FILE_MASKING`; compares `INODE` before/after `mount --bind`.
- **Dependencies:** root, `mount/umount/mountpoint/fallocate/stat`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Regression for pathname masking vs underlying inode tracking.
- **Risks/study notes:** Mount operations and cleanup must succeed; query uses name regex matching path string.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-mqueue`
- **Purpose:** Tests POSIX mqueue descriptors across fork, including shared inode and endpoints.
- **Key symbols/config:** Parent/child FDs, checks `INODE` equality and `ENDPOINTS` formatting with rw direction.
- **Dependencies:** native byteorder, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** IPC endpoint linkage and mqueue type coverage.
- **Risks/study notes:** Endpoint exact format/order sensitivity; includes debug mountinfo on mismatch.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-multiplexing`
- **Purpose:** Validates `XMODE.m` marking for FDs used in `select/poll` family syscalls.
- **Key symbols/config:** Subtests for `pselect6/select/poll/ppoll`; inspects `/proc/$PID/syscall` then checks `ASSOC,XMODE` on FD range.
- **Dependencies:** non-qemu, `cat/cut/grep`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Correlates runtime multiplexing state to lsfd mode flags.
- **Risks/study notes:** `/proc/$PID/syscall` availability and syscall numbering assumptions can force skips.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-netlink-groups`
- **Purpose:** Tests netlink socket columns including `NETLINK.GROUPS` and local port extraction.
- **Key symbols/config:** Creates netlink with protocol 4 and groups 5; masks PID-derived lport in text output; asserts `NETLINK.LPORT == PID`.
- **Dependencies:** root, `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Netlink metadata decoding regression.
- **Risks/study notes:** Unsupported netlink platforms skip via `EPROTONOSUPPORT`.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-netlink-protocol`
- **Purpose:** Similar to previous, focused on netlink protocol without groups parameter.
- **Key symbols/config:** Protocol 4 netlink socket; checks protocol/group columns and lport consistency.
- **Dependencies:** `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Isolates protocol-path parsing from multicast-group path.
- **Risks/study notes:** Same netlink support variability as groups test.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-netns`
- **Purpose:** Validates network namespace FD association and naming.
- **Key symbols/config:** Uses helper `netns` factory; compares `NS.NAME` between explicit FD and `ASSOC=="net"`; verifies `net:[inode]` pattern.
- **Dependencies:** root, non-docker, `lsfd_check_mkfds_factory`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Namespace descriptor column correctness.
- **Risks/study notes:** Skips when `SIOCGSKNS` ioctl unavailable.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-pidfd`
- **Purpose:** Tests pidfd descriptor columns and source/type normalization.
- **Key symbols/config:** Targets PID 1 (`systemd`), queries `PIDFD.COMM/PID`; skips if `pidfd_open` unsupported; normalizes `STTYPE` and `SOURCE` (`pidfs|anon_inodefs`).
- **Dependencies:** `ps`, `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Core pidfd feature regression across kernel generations.
- **Risks/study notes:** Depends on init PID identity and kernel pidfd backend.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-ping`
- **Purpose:** Tests `PING`/`PINGv6` socket columns and permission gating behavior.
- **Key symbols/config:** root-only; preflight creation checks with custom ID (`9999`), nuanced skip reasons (`SELinux`, `ping_group_range`); subtests for connected/unconnected variants.
- **Dependencies:** `id`, native byteorder, `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** ICMP datagram socket metadata and policy-awareness coverage.
- **Risks/study notes:** Security policy and sysctl-dependent; many legitimate skip paths.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-pipe-no-fork`
- **Purpose:** Validates pipe descriptor metadata, duplicate endpoints, and JSON endpoint rendering.
- **Key symbols/config:** Opens pipe with duplicates/nonblock options; compares `NAME`, `INODE`, `PID`, complex `ENDPOINTS` text and JSON payload.
- **Dependencies:** `stat`, `readlink`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Strong regression for bidirectional endpoint formatting logic.
- **Risks/study notes:** String construction is strict and verbose; any endpoint ordering change breaks expected output.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-pty`
- **Purpose:** Tests ptmx/pts paired descriptors and PTY-specific columns.
- **Key symbols/config:** Helper returns `PID INDEX`; checks `PTMX.TTY-INDEX`, `NAME`, `SOURCE`, `ENDPOINTS` for both master/slave FDs.
- **Dependencies:** `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** PTY mapping and endpoint relation coverage.
- **Risks/study notes:** Assumes stable naming conventions (`/dev/pts/<index>`).

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-raw`
- **Purpose:** Exercises IPv4 raw socket columns and protocol-name/raw mapping.
- **Key symbols/config:** Root-only; loops protocols `5,6,61` to cover known+unknown mapping.
- **Dependencies:** native byteorder, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Raw protocol decoder regression.
- **Risks/study notes:** Protocol-name databases can vary by system.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-raw6`
- **Purpose:** IPv6 counterpart of raw socket tests.
- **Key symbols/config:** Root-only, non-docker; same protocol loop and columns with `INET6`.
- **Dependencies:** native byteorder, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Ensures IPv6 raw socket metadata parity.
- **Risks/study notes:** IPv6/container support differences may cause skips.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-ro-block-device`
- **Purpose:** Tests block-device FD metadata for read-only open.
- **Key symbols/config:** Root, non-docker/non-qemu; sets up loop device via harness; checks `BLKDRV`, `DEVTYPE`, `RDEV`, `MAJ:MIN`, `SOURCE`, plus `lsfd_compare_dev`.
- **Dependencies:** `losetup` via `ts_device_init`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Block device column correctness regression.
- **Risks/study notes:** Loop device availability is a hard precondition.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-ro-regular-file`
- **Purpose:** Baseline regular-file descriptor verification.
- **Key symbols/config:** Opens `/etc/passwd` with offset and custom comm (`ABC`); validates columns and raw fields (`PID`, `INODE`, `UID`, `USER`, `SIZE`, `DEV`).
- **Dependencies:** `stat`, `id`, `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Foundational sanity check used as reference behavior.
- **Risks/study notes:** Depends on `/etc/passwd` availability/metadata.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-rw-character-device`
- **Purpose:** Validates character-device reporting for read-write open.
- **Key symbols/config:** Opens `/dev/zero`; checks `CHRDRV`, `DEVTYPE`, `RDEV`, etc.; device comparison helper.
- **Dependencies:** `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Character-device metadata regression.
- **Risks/study notes:** Assumes `/dev/zero` standard behavior.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-signalfd`
- **Purpose:** Tests signalfd columns, especially mask decoding.
- **Key symbols/config:** Skips qemu-user due to known mismatches; queries `ASSOC,TYPE,NAME,SIGNALFD.MASK`.
- **Dependencies:** `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Signal mask parser regression.
- **Risks/study notes:** Architecture/emulation variability explicitly documented.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-socketpair`
- **Purpose:** Covers AF_UNIX `socketpair` for DGRAM/STREAM and endpoint/shutdown metadata subtests.
- **Key symbols/config:** Uses sockdiag precheck; normalizes `UNIX-DGRAM/UNIX-STREAM`; extra subtests for `ENDPOINTS`, `SOCK.SHUTDOWN`, halfclose.
- **Dependencies:** `sed`, `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Core UNIX socketpair semantics regression.
- **Risks/study notes:** qemu-user and sockdiag availability affect coverage.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-symlink`
- **Purpose:** Tests opening a symlink itself (`O_PATH`) and reporting flags/type/name.
- **Key symbols/config:** Uses `symlink` factory on `/dev/stdin`; queries `ASSOC,MODE,TYPE,NAME,FLAGS`.
- **Dependencies:** non-qemu, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Ensures symlink-fd path semantics are represented correctly.
- **Risks/study notes:** O_PATH behavior may differ on some environments.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-tcp`
- **Purpose:** Tests IPv4 TCP server/client/accepted socket columns.
- **Key symbols/config:** FDs `3/4/5`, fixed ports, expression `TYPE=="TCP"`; prints socket state/listening and TCP/INET address fields.
- **Dependencies:** native byteorder, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Primary TCP column regression.
- **Risks/study notes:** Port binding conflicts are possible in constrained CI.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-tcp-bare`
- **Purpose:** Verifies `SOCK.NETNS` for unbound TCP socket.
- **Key symbols/config:** root/non-docker; preflights `SIOCGSKNS` via helper; compares socket netns inode against `ASSOC=="net"` inode.
- **Dependencies:** `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Namespace attribution test for minimal TCP socket state.
- **Risks/study notes:** Can skip if `SIOCGSKNS` unsupported/unusable.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-tcp6`
- **Purpose:** IPv6 version of TCP socket coverage.
- **Key symbols/config:** Requires IPv6 and non-docker; checks `TYPE=="TCPv6"` and `INET6` fields plus TCP fields.
- **Dependencies:** `ts_check_ipv6`, native byteorder, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Ensures IPv6 TCP metadata parity.
- **Risks/study notes:** Skips in no-IPv6/container setups.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-timerfd`
- **Purpose:** Broad timerfd column coverage (`CLOCKID`, `REMAINING`, `INTERVAL`) across clock types.
- **Key symbols/config:** Subtests for realtime, monotonic, boottime; normalizes time-varying remaining values with `sed`.
- **Dependencies:** `sed`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Timerfd parser and formatting regression.
- **Risks/study notes:** Timing outputs are inherently unstable; normalization is essential.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-timerfd-alarm`
- **Purpose:** Timerfd tests for alarm clocks (`realtime-alarm`, `boottime-alarm`).
- **Key symbols/config:** Skips when missing `WAKE_ALARM` capability; loops both alarm clock IDs and queries standard timerfd columns.
- **Dependencies:** `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Capability-gated coverage for alarm timer variants.
- **Risks/study notes:** Privilege/capability environment strongly affects test run.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-udp`
- **Purpose:** Entry test for UDPv4 behavior via shared helper.
- **Key symbols/config:** Calls `udp_common 4 0`.
- **Dependencies:** `udp-common.bash`, `TS_CMD_LSFD`, `TS_HELPER_MKFDS`.
- **Integration role:** Delegates full UDPv4 scenario matrix to common routine.
- **Risks/study notes:** Any change in `udp_common` affects multiple scripts.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-udp-lite`
- **Purpose:** Entry test for UDP-Lite IPv4 behavior.
- **Key symbols/config:** Prechecks `lsfd_check_udp_lite 4`; then `udp_common 4 1`.
- **Dependencies:** `lsfd-functions.bash`, `udp-common.bash`.
- **Integration role:** Isolates UDP-Lite capability-dependent matrix.
- **Risks/study notes:** Designed to skip gracefully on platforms without UDPLite.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-udp6`
- **Purpose:** Entry test for UDPv6 behavior.
- **Key symbols/config:** Calls `udp_common 6 0`.
- **Dependencies:** `udp-common.bash` (which checks IPv6 and docker constraints).
- **Integration role:** Reuses common UDP logic for IPv6.
- **Risks/study notes:** Coverage depends on IPv6 availability.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-udp6-lite`
- **Purpose:** Entry test for UDP-Lite IPv6 behavior.
- **Key symbols/config:** Precheck `lsfd_check_udp_lite 6`; then `udp_common 6 1`.
- **Dependencies:** `lsfd-functions.bash`, `udp-common.bash`.
- **Integration role:** UDPLite IPv6 specialization of common UDP suite.
- **Risks/study notes:** Intended optional coverage due to feature deprecation/absence.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-unix-dgram`
- **Purpose:** Tests UNIX datagram sockets including abstract paths, endpoints, and peer inode columns.
- **Key symbols/config:** Subtests `non-abstract`, `abstract`, `ENDPOINTS-column`, `UNIX.IPEER-column`; normalizes connected/unconnected state.
- **Dependencies:** `lsfd-functions.bash`, sockdiag checks, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Comprehensive UNIX dgram metadata and relation regression.
- **Risks/study notes:** Docker/sockdiag limitations cause skips; strict expected endpoint strings.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-unix-in-netns`
- **Purpose:** Validates UNIX sockets created in alternate netns and `SOCK.NETNS` extraction.
- **Key symbols/config:** Loops `stream/dgram/seqpacket` with path+abstract variants; compares netns inode from FD4 vs socket column.
- **Dependencies:** root, `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Cross-namespace UNIX socket visibility regression.
- **Risks/study notes:** `unshare` permissions may block (`EPERM` skip).

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-unix-stream`
- **Purpose:** Broad UNIX stream/seqpacket coverage (pathname, abstract, shutdown, spaced path).
- **Key symbols/config:** Loops socket type variants; normalizes `" type=stream"` suffix via helper.
- **Dependencies:** `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Core UNIX stream formatting/state regression.
- **Risks/study notes:** Does not assert type strictly due to historical kernel naming drift.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-unix-stream-requiring-sockdiag`
- **Purpose:** Additional UNIX stream tests requiring sockdiag, focusing on newline-containing paths.
- **Key symbols/config:** qemu skip; sockdiag precheck; uses path with embedded newlines to stress escaping/printing.
- **Dependencies:** `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Edge-case string handling under richer socket diagnostics.
- **Risks/study notes:** Output escaping behavior may be fragile.

### `sources/base-system/util-linux/tests/ts/lsfd/mkfds-vsock`
- **Purpose:** Tests AF_VSOCK sockets (STREAM/DGRAM/SEQPACKET) and VSOCK address columns.
- **Key symbols/config:** Root-only; loads transport/loopback/diag modules; prechecks `vsock` and sockdiag; queries `VSOCK.L*/R*` fields.
- **Dependencies:** `modprobe`, `lsfd-functions.bash`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Virtual-socket protocol coverage with multiple transports.
- **Risks/study notes:** Kernel module and host capability dependent; frequent skip scenarios expected.

### `sources/base-system/util-linux/tests/ts/lsfd/mount-over-same-path`
- **Purpose:** Verifies inode tracking when same pathname is opened before/after mounting another fs over mountpoint.
- **Key symbols/config:** Creates ext2 on loop device; opens file once, mounts ext2 over path, opens again; compares per-FD inode with current filesystem inode.
- **Dependencies:** root, losetup utilities, `mkfs.ext2`, `mount/umount`, custom helper `open_twice`, `TS_CMD_LSFD`.
- **Integration role:** Regression for path aliasing across mount-over semantics.
- **Risks/study notes:** Complex mount state transitions; failures can leave mounted resources if interrupted.

### `sources/base-system/util-linux/tests/ts/lsfd/option-hyperlink`
- **Purpose:** Tests `--hyperlink=always` output encoding for `NAME`/`KNAME`.
- **Key symbols/config:** Subtests regular/char/deleted/UNKN files; normalizes hostname and output directory; inspects bytes with `hexdump -C`.
- **Dependencies:** `TS_HELPER_SYSINFO`, `hexdump`, `sed`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Ensures terminal hyperlink escape generation is consistent.
- **Risks/study notes:** Byte-level expectations are brittle; normalization intentionally removes host/path variability.

### `sources/base-system/util-linux/tests/ts/lsfd/option-inet`
- **Purpose:** Validates `--inet` and `-i` option families (`all/4/6`) filter only inet sockets.
- **Key symbols/config:** Launches paused helpers for tcp, tcp6, udp, and non-inet file; runs six option forms against combined PID set.
- **Dependencies:** non-qemu, non-docker, IPv6, `mkfifo`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** CLI option behavior regression for protocol-family filtering.
- **Risks/study notes:** Multi-process orchestration via FIFO is timing-sensitive.

### `sources/base-system/util-linux/tests/ts/lsfd/option-inet-udplite`
- **Purpose:** Dedicated inet-option test for UDP-Lite/UDPLITEv6 after protocol retirement concerns.
- **Key symbols/config:** Prechecks UDP-Lite availability for v4/v6; launches ro-file + udp-lite + udp6-lite; tests `--inet`, `--inet=4`, `--inet=6`.
- **Dependencies:** non-qemu, non-docker, IPv6, `lsfd-functions.bash`, `mkfifo`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Makes UDPLite-related CLI coverage optional and isolated.
- **Risks/study notes:** Explicitly acknowledges feature may be absent on newer kernels.

### `sources/base-system/util-linux/tests/ts/lsfd/option-pid`
- **Purpose:** Verifies `--pid` parsing variants and equivalence with explicit filter expression.
- **Key symbols/config:** Root-only, requires PID 1 systemd; compares baseline query with multiple pid list syntaxes (`space`, `comma`, mixed `-p`/`--pid`).
- **Dependencies:** `ps`, `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Command-line parser and PID-selection regression.
- **Risks/study notes:** Depends on systemd at PID 1 and permissions to inspect PID 1.

### `sources/base-system/util-linux/tests/ts/lsfd/option-summary`
- **Purpose:** Tests `--summary=only` with custom counters.
- **Key symbols/config:** Spawns 10 paused helpers for `/etc/group` and 3 for `/etc/passwd`; uses counters `GROUP`, `PASSWD`, `PROC`.
- **Dependencies:** `ps`, `lsfd-functions.bash` (`lsfd_wait_for_pausing`), `TS_HELPER_MKFDS`, `TS_CMD_LSFD`.
- **Integration role:** Aggregation/counter feature regression rather than row output.
- **Risks/study notes:** Relies on process pause detection and manual resume cleanup.

### `sources/base-system/util-linux/tests/ts/lsfd/udp-common.bash`
- **Purpose:** Shared implementation for UDP/UDP-Lite (v4/v6) scenario matrix.
- **Key symbols/config:** Function `udp_common(ip, lite)` runs four helper configurations: normal, unbound server, unbound client, unconnected client; validates address/port/name patterns and key columns.
- **Dependencies:** `TS_CMD_LSFD`, `TS_HELPER_MKFDS`, native byteorder, optional IPv6 checks.
- **Integration role:** Common test engine reused by `mkfds-udp*` scripts to avoid duplication.
- **Risks/study notes:** Central high-impact helper; column names and expected address formatting must stay synchronized with lsfd output conventions.

