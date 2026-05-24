# Research: sources/base-system/util-linux/tests/expected/lsfd/mkfds-timerfd-realtime-remaining-and-interval

Source group: `group-009349-e0f299454fb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/lsfd/assoc-pidfs`
- **Purpose:** Golden output for `lsfd` PID filesystem association fields.
- **Key symbols/config:** `INODE`, `PID`, `COMM`, `NSPID` all expected `OK`.
- **Dependencies/integration:** Depends on pidfs-aware lookup and namespace PID translation in `lsfd`.
- **Risks/study notes:** Breaks if kernel/proc formatting changes or if PID namespace handling regresses.

### `sources/base-system/util-linux/tests/expected/lsfd/column-ainodeclass-inotify`
- **Purpose:** Verifies `AINODECLASS` rendering for inotify anon inode.
- **Key symbols/config:** `STTYPE=UNKN`, `TYPE=inotify`, check tuple `ASSOC,STTYPE,AINODECLASS`.
- **Dependencies/integration:** Uses anon-inode classification logic.
- **Risks/study notes:** Fragile if inotify type labeling or anon-inode class mapping changes.

### `sources/base-system/util-linux/tests/expected/lsfd/column-ainodeclass-pidfd`
- **Purpose:** Verifies `AINODECLASS` for pidfd descriptors.
- **Key symbols/config:** `STTYPE=UNKN`, `TYPE=pidfd`, tuple check `ASSOC,STTYPE,AINODECLASS`.
- **Dependencies/integration:** Tied to pidfd anon-inode resolver.
- **Risks/study notes:** Kernel/userland pidfd naming differences can affect expectations.

### `sources/base-system/util-linux/tests/expected/lsfd/column-deleted-make-regular-file`
- **Purpose:** Confirms deleted-flag behavior for an unlinked regular file.
- **Key symbols/config:** Expected `DELETED=1`.
- **Dependencies/integration:** Relies on path decoration `(deleted)`/inode state reporting.
- **Risks/study notes:** Timing-sensitive if unlink/open sequence differs.

### `sources/base-system/util-linux/tests/expected/lsfd/column-deleted-ro-regular-file`
- **Purpose:** Confirms non-deleted regular file shows `DELETED=0`.
- **Key symbols/config:** Expected scalar `0`.
- **Dependencies/integration:** Baseline check for deleted-state false positives.
- **Risks/study notes:** Low risk; useful control vs deleted-file case.

### `sources/base-system/util-linux/tests/expected/lsfd/column-kthread`
- **Purpose:** Tests kernel-thread detection column.
- **Key symbols/config:** `KTHREAD=1` for `kthreadd`, `0` for `systemd`.
- **Dependencies/integration:** Depends on proc task metadata and thread classification.
- **Risks/study notes:** Process names/PIDs can vary on unusual init systems.

### `sources/base-system/util-linux/tests/expected/lsfd/column-mntid`
- **Purpose:** Validates mount ID extraction for `mem`/`shm`.
- **Key symbols/config:** `mem:OK`, `shm:OK`.
- **Dependencies/integration:** Uses mountinfo correlation.
- **Risks/study notes:** Namespace/mount topology differences can break strict checks.

### `sources/base-system/util-linux/tests/expected/lsfd/column-mntid-nonroot`
- **Purpose:** Verifies mount IDs for non-root-related associations (`exe`,`cwd`,`rtd`).
- **Key symbols/config:** each reports `OK`.
- **Dependencies/integration:** Depends on per-association path resolution plus mount lookup.
- **Risks/study notes:** Permission or chroot/container differences may affect results.

### `sources/base-system/util-linux/tests/expected/lsfd/column-name-deleted-file`
- **Purpose:** Checks `NAME` output for deleted regular file.
- **Key symbols/config:** Captures base name and `DELETED,NAME` tuple success.
- **Dependencies/integration:** Integrates name formatting with deleted-state logic.
- **Risks/study notes:** Whitespace and suffix formatting are brittle.

### `sources/base-system/util-linux/tests/expected/lsfd/column-name-pidfd`
- **Purpose:** Ensures pidfd `NAME` composition from process metadata.
- **Key symbols/config:** Pattern `[KNAME] pid=1 comm= nspid=1`; tuple `ASSOC,KNAME,NAME`.
- **Dependencies/integration:** Combines anon inode kernel name with pidfd-specific enrichment.
- **Risks/study notes:** `comm` may be empty/variable; parser must tolerate that.

### `sources/base-system/util-linux/tests/expected/lsfd/column-name-ro-regular-file`
- **Purpose:** Confirms regular file `NAME` equals kernel name for `/etc/passwd`.
- **Key symbols/config:** `ASSOC=3`, `KNAME=/etc/passwd`, `NAME=/etc/passwd`.
- **Dependencies/integration:** Baseline name path propagation.
- **Risks/study notes:** Portable if `/etc/passwd` exists and readable.

### `sources/base-system/util-linux/tests/expected/lsfd/column-name-socketpair`
- **Purpose:** Tests socketpair human-readable `NAME`.
- **Key symbols/config:** `socket:[INODENUM] state=connected type=dgram`.
- **Dependencies/integration:** Depends on socket inode + state + type formatter.
- **Risks/study notes:** Dynamic inode placeholders must be masked correctly.

### `sources/base-system/util-linux/tests/expected/lsfd/column-source-btrfs`
- **Purpose:** Validates `SOURCE` for btrfs-backed files.
- **Key symbols/config:** `SOURCE == EXPECTED`.
- **Dependencies/integration:** Filesystem-source detection path.
- **Risks/study notes:** Requires btrfs test fixture; backend-specific naming can differ.

### `sources/base-system/util-linux/tests/expected/lsfd/column-source-namespace-ASSOC`
- **Purpose:** Checks namespace associations map to `nsfs` source.
- **Key symbols/config:** `ipc/mnt/net/pid/pid4c/user/uts` rows with `nsfs`.
- **Dependencies/integration:** Namespace FD inspection and source classification.
- **Risks/study notes:** Namespace availability varies with kernel config.

### `sources/base-system/util-linux/tests/expected/lsfd/column-source-with-root-SysVIPC-shmem`
- **Purpose:** Validates SysV IPC shared memory source labeling under root context.
- **Key symbols/config:** `shm tmpfs`, tuple `ASSOC,SOURCE`.
- **Dependencies/integration:** SysVIPC scanner plus mount source mapping.
- **Risks/study notes:** Requires SysVIPC enabled and proper privileges.

### `sources/base-system/util-linux/tests/expected/lsfd/column-type-inotify`
- **Purpose:** Confirms semantic `TYPE` for inotify descriptor.
- **Key symbols/config:** `STTYPE=UNKN`, `TYPE=inotify`.
- **Dependencies/integration:** Distinguishes stat type from specialized FD type.
- **Risks/study notes:** Misclassification common when anon inode decoding regresses.

### `sources/base-system/util-linux/tests/expected/lsfd/column-type-pidfd`
- **Purpose:** Confirms semantic `TYPE` for pidfd.
- **Key symbols/config:** `STTYPE=[STTYPE]`, `TYPE=pidfd`.
- **Dependencies/integration:** pidfd detector and type override path.
- **Risks/study notes:** Kernel compatibility impacts availability.

### `sources/base-system/util-linux/tests/expected/lsfd/column-type-ro-regular-file`
- **Purpose:** Control case: stat type equals semantic type for regular file.
- **Key symbols/config:** `STTYPE=REG`, `TYPE=REG`.
- **Dependencies/integration:** Base stat decoding.
- **Risks/study notes:** Minimal; catches accidental type override bugs.

### `sources/base-system/util-linux/tests/expected/lsfd/column-type-socketpair`
- **Purpose:** Control case for socketpair type columns.
- **Key symbols/config:** `STTYPE=SOCK`, `TYPE=UNIX`.
- **Dependencies/integration:** Socket family decoding atop stat type.
- **Risks/study notes:** Family/protocol naming changes can affect golden text.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-MODE-r-bit`
- **Purpose:** Verifies `MODE` read-bit display.
- **Key symbols/config:** expected `r--`.
- **Dependencies/integration:** Basic access-mode decoding.
- **Risks/study notes:** Low risk; useful baseline for bitmask correctness.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-MODE-w-bit`
- **Purpose:** Verifies `MODE` write-bit display.
- **Key symbols/config:** expected `-w-`.
- **Dependencies/integration:** Access-mode decoder.
- **Risks/study notes:** Low risk baseline.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-MODE-x-bit`
- **Purpose:** Verifies `MODE` read+execute display.
- **Key symbols/config:** expected `r-x`.
- **Dependencies/integration:** Mode string formatter.
- **Risks/study notes:** Low risk; catches positional formatting shifts.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-D-bit`
- **Purpose:** Tests extended mode `D` marker.
- **Key symbols/config:** `-w-D--`.
- **Dependencies/integration:** `XMODE` augmentation beyond plain `MODE`.
- **Risks/study notes:** Semantics of `D` bit need cross-check in lsfd docs/code.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-L-bit-flock-ex`
- **Purpose:** Validates uppercase `L` lock marker for exclusive flock case.
- **Key symbols/config:** `-w--L-`.
- **Dependencies/integration:** File-lock introspection integrated into `XMODE`.
- **Risks/study notes:** Lock behavior can vary with FS and kernel lock reporting.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-L-bit-lease-w`
- **Purpose:** Validates `L` marker for write lease.
- **Key symbols/config:** `-w--L-`.
- **Dependencies/integration:** Lease state to xmode mapping.
- **Risks/study notes:** Lease support not universal.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-L-bit-ofd--w`
- **Purpose:** Validates `L` marker with OFD write lock variant.
- **Key symbols/config:** `-w--L-`.
- **Dependencies/integration:** OFD lock inspection path.
- **Risks/study notes:** OFD lock support/kernel versions may vary.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-L-bit-ofd-rw`
- **Purpose:** OFD lock variant with read/write mode.
- **Key symbols/config:** `rw--L-`.
- **Dependencies/integration:** Combined mode+lock rendering.
- **Risks/study notes:** Interaction between mode and lock marker ordering is brittle.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-L-bit-posix--w`
- **Purpose:** Validates `L` marker for POSIX write lock case.
- **Key symbols/config:** `-w--L-`.
- **Dependencies/integration:** POSIX lock parser.
- **Risks/study notes:** POSIX lock setup timing can make tests flaky.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-L-bit-posix-rw`
- **Purpose:** POSIX lock with read/write mode.
- **Key symbols/config:** `rw--L-`.
- **Dependencies/integration:** lock-state + mode formatter.
- **Risks/study notes:** Same flakiness/timing risk as other lock tests.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-l-bit-flock-sh`
- **Purpose:** Validates lowercase `l` marker for shared flock.
- **Key symbols/config:** `-w--l-`.
- **Dependencies/integration:** Differentiates shared vs exclusive lock.
- **Risks/study notes:** Case-sensitive semantic; easy regression target.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-l-bit-lease-r`
- **Purpose:** Validates lowercase lock marker in read lease scenario.
- **Key symbols/config:** `r---l-`.
- **Dependencies/integration:** Lease-to-marker mapping.
- **Risks/study notes:** Requires precise setup of lease mode.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-l-bit-ofd-r-`
- **Purpose:** OFD shared/read marker behavior.
- **Key symbols/config:** `rw--l-`.
- **Dependencies/integration:** OFD lock status integration.
- **Risks/study notes:** OFD compatibility and reporting can vary.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-l-bit-posix-r-`
- **Purpose:** POSIX shared/read marker behavior.
- **Key symbols/config:** `rw--l-`.
- **Dependencies/integration:** POSIX lock decoding.
- **Risks/study notes:** Potential kernel/fs-dependent lock introspection variation.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-m-bit`
- **Purpose:** Validates multiplexing marker `m` in extended mode.
- **Key symbols/config:** `r----m` and `-w---m`.
- **Dependencies/integration:** Poll/select watcher state reflected in `XMODE`.
- **Risks/study notes:** Requires reproducible poll registration state.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-r-bit`
- **Purpose:** Extended-mode read bit check.
- **Key symbols/config:** `r-----`.
- **Dependencies/integration:** `XMODE` baseline bit placement.
- **Risks/study notes:** Low risk, format baseline.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-w-bit`
- **Purpose:** Extended-mode write bit check.
- **Key symbols/config:** `-w----`.
- **Dependencies/integration:** Bit formatter.
- **Risks/study notes:** Low risk baseline.

### `sources/base-system/util-linux/tests/expected/lsfd/column-xmode-XMODE-x-bit`
- **Purpose:** Extended-mode execute bit check.
- **Key symbols/config:** `r-x---`.
- **Dependencies/integration:** Bit formatter.
- **Risks/study notes:** Validates consistent column width/ordering.

### `sources/base-system/util-linux/tests/expected/lsfd/error-eaccess`
- **Purpose:** Validates graceful error rendering for `readlink:EACCES`.
- **Key symbols/config:** `exe ERROR readlink:EACCES`; fields `UID,ASSOC,TYPE,SOURCE`.
- **Dependencies/integration:** Error-path formatting in association retrieval.
- **Risks/study notes:** Permission model differences in CI/container can alter behavior.

### `sources/base-system/util-linux/tests/expected/lsfd/error-eperm`
- **Purpose:** Validates error path for `stat:EPERM`.
- **Key symbols/config:** `mem ERROR stat:EPERM`.
- **Dependencies/integration:** Stat failure propagation to output rows.
- **Risks/study notes:** EPERM reproduction depends on privilege boundaries.

### `sources/base-system/util-linux/tests/expected/lsfd/filter-broken-exp`
- **Purpose:** Ensures filter parser emits deterministic failures.
- **Key symbols/config:** malformed expressions, unknown column `NOSUCHCOLUMN`.
- **Dependencies/integration:** bison-based expression parser and diagnostics.
- **Risks/study notes:** Error text normalized (`<bison syntax error message removed>`) to reduce localization drift.

### `sources/base-system/util-linux/tests/expected/lsfd/filter-floating-point-nums`
- **Purpose:** Validates float comparisons in filter engine using `TIMERFD.INTERVAL`.
- **Key symbols/config:** operators `< <= >= ==`, decimal literals, range checks.
- **Dependencies/integration:** Numeric parser, float precision handling, timerfd field extraction.
- **Risks/study notes:** Precision/rounding differences can make equality checks fragile.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-bpf-map`
- **Purpose:** Confirms BPF map metadata projection.
- **Key symbols/config:** `BPF-MAP.TYPE`, `BPF-MAP.TYPE.RAW`, `BPF.NAME`.
- **Dependencies/integration:** BPF introspection paths and mkfds-generated map fixture.
- **Risks/study notes:** Requires kernel BPF support and permissions.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-bpf-prog`
- **Purpose:** Confirms BPF program metadata extraction.
- **Key symbols/config:** `kprobe`, `BPF-PROG.TYPE`, raw type, name, IDs/tags comparisons.
- **Dependencies/integration:** Program query APIs plus lsfd BPF decoders.
- **Risks/study notes:** BPF tag/id retrieval may vary across kernels/configs.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-cdev-tun-domestic`
- **Purpose:** Tests TUN char device classification (same namespace context).
- **Key symbols/config:** `TYPE=CHR`, `SOURCE=misc:tun`, `TUN.IFACE`.
- **Dependencies/integration:** `/dev/net/tun` metadata and tun-specific column extractors.
- **Risks/study notes:** Requires tun module and interface creation rights.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-cdev-tun-domestic-devnetns`
- **Purpose:** Verifies `TUN.DEVNETNS` column for domestic TUN FD.
- **Key symbols/config:** single check `TUN.DEVNETNS: 0`.
- **Dependencies/integration:** Network namespace ID extraction.
- **Risks/study notes:** Namespace IDs are environment-sensitive; test likely masks exact values.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-cdev-tun-domestic-socknetns`
- **Purpose:** Verifies `SOCK.NETNS` view for domestic TUN-related socket.
- **Key symbols/config:** `SOCK.NETNS: 0`.
- **Dependencies/integration:** Socket namespace lookup integration.
- **Risks/study notes:** Requires consistent namespace setup in fixture.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-cdev-tun-foreign`
- **Purpose:** TUN device classification in foreign namespace scenario.
- **Key symbols/config:** same core fields as domestic (`ASSOC,MODE,TYPE,SOURCE`, `TUN.IFACE`).
- **Dependencies/integration:** Cross-namespace FD inspection.
- **Risks/study notes:** Namespace transitions are common flake source.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-cdev-tun-foreign-devnetns`
- **Purpose:** Foreign namespace variant of `TUN.DEVNETNS`.
- **Key symbols/config:** `TUN.DEVNETNS: 0`.
- **Dependencies/integration:** Netns metadata access across namespace boundary.
- **Risks/study notes:** Privilege/capability gating may fail in restricted CI.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-cdev-tun-foreign-socknetns`
- **Purpose:** Foreign namespace variant of `SOCK.NETNS`.
- **Key symbols/config:** `SOCK.NETNS: 0`.
- **Dependencies/integration:** Socket netns resolution.
- **Risks/study notes:** Same netns/capability fragility as related tests.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-directory`
- **Purpose:** Broad baseline for directory FD fields and run/str variants.
- **Key symbols/config:** `TYPE=DIR`, `NAME=/`, checks for `PID/INODE/UID/USER/NLINK` in `[RUN]` and `[STR]`.
- **Dependencies/integration:** Core table formatting and value-mode rendering.
- **Risks/study notes:** User mapping and inode values can vary unless normalized.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-eventfd`
- **Purpose:** Tests eventfd rows for parent/child and linkage fields.
- **Key symbols/config:** `TYPE=eventfd`, `ID`, `NAME`, `ENDPOINTS`, plus string-mode checks.
- **Dependencies/integration:** eventfd introspection and endpoint rendering.
- **Risks/study notes:** Synchronization between parent/child fixture setup matters.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-eventpoll`
- **Purpose:** Validates eventpoll target FD list in text and JSON outputs.
- **Key symbols/config:** `eventpoll.tfds` as `5,7` and JSON array `[5,7]`.
- **Dependencies/integration:** epoll fdinfo parser and JSON serializer.
- **Risks/study notes:** JSON ordering/formatting must stay stable.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-foreign-sockets`
- **Purpose:** Asserts availability of `ENDPOINTS`, `NAME`, `SOCK.NETNS` for foreign sockets.
- **Key symbols/config:** exit/status checks (`$?`, equality) for FDs `3` and `4`.
- **Dependencies/integration:** Cross-namespace socket metadata access.
- **Risks/study notes:** Mostly validates non-empty/non-error behavior, not exact values.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-inotify`
- **Purpose:** Validates inotify watched inode labels in raw and JSON forms.
- **Key symbols/config:** `INOTIFY.INODES.RAW == CMDLINE\x0aPROC`.
- **Dependencies/integration:** inotify watch extraction and escaped newline formatting.
- **Risks/study notes:** Depends on deterministic watched targets in fixture.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-inotify-btrfs`
- **Purpose:** Inotify watcher test with btrfs-specific decorated names.
- **Key symbols/config:** raw names `FSTAB/ROOT`; decorated `INOTIFY.INODES == FSTABI@btrfs\x0aROOTI@btrfs`.
- **Dependencies/integration:** inotify + filesystem source suffixing.
- **Risks/study notes:** Requires btrfs behavior parity; filesystem-tag formatting is sensitive.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-mapped-packet-socket`
- **Purpose:** Verifies packet socket protocol mapping for known/unknown protocol numbers.
- **Key symbols/config:** `PACKET`, `SOCK.TYPE`, `PACKET.IFACE=lo`, `PACKET.PROTOCOL(.RAW)`, unknown `10000`.
- **Dependencies/integration:** protocol-name resolver fallback logic.
- **Risks/study notes:** Mapping tables may evolve; unknown fallback must remain stable.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-mmap-masked-file`
- **Purpose:** Regression check around mmap and inode visibility before/after masking action.
- **Key symbols/config:** `INODE`, `BEFORE`, `AFTER` all expected success.
- **Dependencies/integration:** mmap-backed file descriptor state handling.
- **Risks/study notes:** Without code context, exact mask semantics are unclear; keep as black-box regression.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-mqueue`
- **Purpose:** Validates POSIX message queue FD display for parent/child.
- **Key symbols/config:** `TYPE=mqueue`, `SOURCE=mqueue`, queue name `/mkfds-mqueue`, inode + endpoints checks.
- **Dependencies/integration:** mqueue fs and FD endpoint linkage.
- **Risks/study notes:** Requires mqueue support mounted/available.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-multiplexing-poll`
- **Purpose:** Confirms `XMODE` multiplexing marker under `poll`.
- **Key symbols/config:** FD set `10..21` with `m` marker pattern.
- **Dependencies/integration:** poll watcher detection feeding xmode.
- **Risks/study notes:** Timing/order of registered fds can introduce flakiness.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-multiplexing-ppoll`
- **Purpose:** Same as poll but for `ppoll`.
- **Key symbols/config:** identical FD/mode pattern; label `[ppoll]`.
- **Dependencies/integration:** ppoll-specific trace into shared xmode logic.
- **Risks/study notes:** Ensures syscall variant parity.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-multiplexing-pselect6`
- **Purpose:** Same multiplexing marker validation for `pselect6`.
- **Key symbols/config:** same expected modes, label `[pselect6]`.
- **Dependencies/integration:** pselect6 path into fd watch accounting.
- **Risks/study notes:** Useful to catch syscall-path drift.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-multiplexing-select`
- **Purpose:** Same multiplexing marker validation for `select`.
- **Key symbols/config:** same mode matrix, label `[select]`.
- **Dependencies/integration:** classic select path.
- **Risks/study notes:** Confirms consistency across multiplexing APIs.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-netlink-groups`
- **Purpose:** Tests netlink group decoding in name/columns.
- **Key symbols/config:** protocol `sock_diag`, `NETLINK.GROUPS=5`, `LPORT: OK`.
- **Dependencies/integration:** netlink socket parser and group bitmask formatting.
- **Risks/study notes:** Netlink details can vary by kernel and namespace.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-netlink-protocol`
- **Purpose:** Tests netlink protocol field without groups emphasis.
- **Key symbols/config:** `NETLINK.PROTOCOL=sock_diag`, groups `0`.
- **Dependencies/integration:** protocol ID to name mapping.
- **Risks/study notes:** Mapping table changes can alter strings.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-netns`
- **Purpose:** Validates netns FD naming and inode consistency checks.
- **Key symbols/config:** `NAME_FD == NAME_NS`, and matches `net:[INO_*]`.
- **Dependencies/integration:** namespace inode/name resolver.
- **Risks/study notes:** Inodes dynamic, so test wisely compares relationships.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-pidfd`
- **Purpose:** End-to-end pidfd column validation.
- **Key symbols/config:** fields `STTYPE`, `SOURCE`, `NAME`, `PIDFD.COMM`, `PIDFD.PID`.
- **Dependencies/integration:** pidfd parsing plus process metadata lookup.
- **Risks/study notes:** Depends on target PID/comm existence in fixture.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-ping-ping`
- **Purpose:** Validates ICMP ping socket reporting for IPv4.
- **Key symbols/config:** `TYPE=PING`, states `established` and `close`, `PING.ID=9999`, inet addresses.
- **Dependencies/integration:** ping socket parser and inet columns.
- **Risks/study notes:** Requires support for ping sockets; state transitions may be timing-sensitive.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-ping-ping6`
- **Purpose:** IPv6 equivalent of ping socket checks.
- **Key symbols/config:** `TYPE=PINGv6`, `INET6.LADDR/RADDR`, `PING.ID`.
- **Dependencies/integration:** inet6 socket decoding.
- **Risks/study notes:** IPv6 loopback availability required.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-pipe-no-fork`
- **Purpose:** Validates pipe endpoints/fields without forked writer/reader process complexity.
- **Key symbols/config:** two FDs (`r--` and `-w-`), `FLAGS`, `NAMES`, `INODES`, `ENDPOINTS`, plus JSON comparison.
- **Dependencies/integration:** pipe endpoint graph construction and JSON output.
- **Risks/study notes:** Endpoint ordering and JSON normalization are key stability factors.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-pty`
- **Purpose:** Tests PTY master/slave reporting including PTMX index.
- **Key symbols/config:** `TYPE=CHR`, `SOURCE=ptmx`, `PTMX.TTY-INDEX`, `ENDPOINTS`.
- **Dependencies/integration:** tty subsystem introspection.
- **Risks/study notes:** PTY allocation numbering may vary; fixture must pin expected FDs.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-raw`
- **Purpose:** Validates IPv4 raw socket protocol name/raw value mapping.
- **Key symbols/config:** protocols `st`, `tcp`, `unknown(61)` with raw IDs `5/6/61`.
- **Dependencies/integration:** raw protocol resolver + inet columns.
- **Risks/study notes:** Protocol name database changes can affect printable names.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-raw6`
- **Purpose:** IPv6 raw socket protocol mapping checks.
- **Key symbols/config:** `RAWv6`, inet6 addresses, same protocol mapping strategy.
- **Dependencies/integration:** inet6 + raw resolver.
- **Risks/study notes:** IPv4-mapped IPv6 addr formatting must remain consistent.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-ro-block-device`
- **Purpose:** Validates block-device FD metadata and numeric/string render modes.
- **Key symbols/config:** `TYPE=BLK`, device fields `MAJ:MIN`, `RDEV`, `DEV`, `DEVNUM`, `BLKDRV`, `DEVTYPE`.
- **Dependencies/integration:** stat/rdev decoding and driver/type mapping.
- **Risks/study notes:** Requires loop/block fixture; driver names may vary by environment.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-ro-regular-file`
- **Purpose:** Baseline regular-file row with broad numeric/string field coverage.
- **Key symbols/config:** `/etc/passwd`, `POS=1`, checks for PID/INODE/UID/USER/SIZE/DEV/STAT.
- **Dependencies/integration:** core file metadata extraction and formatting modes.
- **Risks/study notes:** Username resolution can vary if NSS differs.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-rw-character-device`
- **Purpose:** Validates character-device reporting (`/dev/zero`).
- **Key symbols/config:** `CHR`, `SOURCE=mem:5`, `MAJ:MIN=1:5`, `CHRDRV=mem`, `DEVTYPE=char`.
- **Dependencies/integration:** char-device metadata mapper.
- **Risks/study notes:** Assumes standard Linux device numbering.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-signalfd`
- **Purpose:** Confirms signalfd mask decoding and display.
- **Key symbols/config:** `mask=FPE,USR1,42` and `SIGNALFD.MASK`.
- **Dependencies/integration:** signal mask parser with known + numeric signal names.
- **Risks/study notes:** Signal name tables may differ slightly across libc/kernel headers.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-socketpair-DGRAM`
- **Purpose:** Checks dgram UNIX socketpair baseline columns.
- **Key symbols/config:** two `SOCK` rows, `STTYPE=UNIX`, `SOURCE=sockfs`.
- **Dependencies/integration:** socketpair fixture + UNIX protocol labeling.
- **Risks/study notes:** Stable baseline for socketpair tests.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-socketpair-STREAM`
- **Purpose:** Stream UNIX socketpair baseline.
- **Key symbols/config:** same core columns as dgram case.
- **Dependencies/integration:** stream socketpair creation path.
- **Risks/study notes:** Helps catch protocol/type confusion between stream/dgram.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-socketpair-STREAM-ENDPOINT`
- **Purpose:** Verifies endpoint peer formatting for stream socketpair.
- **Key symbols/config:** endpoint tokens like `1,test_mkfds,4rw`.
- **Dependencies/integration:** endpoint composition using pid/comm/fd/mode.
- **Risks/study notes:** String format is dense and brittle.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-socketpair-STREAM-ENDPOINT-halfclose`
- **Purpose:** Endpoint formatting when half-close/shutdown has occurred.
- **Key symbols/config:** endpoint suffixes `4r-` / `3-w`.
- **Dependencies/integration:** shutdown state propagation into endpoint mode letters.
- **Risks/study notes:** Race conditions around shutdown timing possible.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-socketpair-STREAM-SHUTDOWN-STATE`
- **Purpose:** Dedicated check of `SOCK.SHUTDOWN` column.
- **Key symbols/config:** values `-w` and `r-`.
- **Dependencies/integration:** socket shutdown flag decoding.
- **Risks/study notes:** Kernel behavior for shutdown flags should be consistent but deserves regression coverage.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-symlink`
- **Purpose:** Tests symlink FD handling with `nofollow,path` flags.
- **Key symbols/config:** `TYPE=LINK`, `MODE=---`, `NAME=/dev/stdin`.
- **Dependencies/integration:** open-by-symlink semantics and flag display.
- **Risks/study notes:** Symlink resolution/flags can be platform-dependent.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-tcp`
- **Purpose:** Comprehensive IPv4 TCP socket state and endpoint columns.
- **Key symbols/config:** listen + two established rows; inet and tcp-specific addr/port fields.
- **Dependencies/integration:** socket table parser + per-protocol column expansion.
- **Risks/study notes:** Port numbers fixed by fixture; state timing must be controlled.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-tcp-bare`
- **Purpose:** Low-level TCP netns/ioctl/inode sanity checks.
- **Key symbols/config:** `ioctl(fd, SIOCGSKNS): 0`, `SOCK_NETNS: OK`.
- **Dependencies/integration:** direct ioctl path and namespace extraction.
- **Risks/study notes:** ioctl availability and permissions can vary.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-tcp6`
- **Purpose:** IPv6 analogue of TCP socket-state/endpoint tests.
- **Key symbols/config:** `TCPv6`, listen + established rows, `INET6.*`, `TCP.*`.
- **Dependencies/integration:** inet6 parser and formatting.
- **Risks/study notes:** Requires IPv6 loopback and deterministic connection setup.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-timerfd`
- **Purpose:** Placeholder expected file (currently empty).
- **Key symbols/config:** none present.
- **Dependencies/integration:** likely reserved for generic timerfd test hook.
- **Risks/study notes:** Empty golden can hide missing assertions; confirm whether intentional skip.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-timerfd-alarm`
- **Purpose:** Tests alarm clockids for timerfd (`realtime-alarm`, `boottime-alarm`).
- **Key symbols/config:** `CLOCKID`, `TIMERFD.REMAINING`, `TIMERFD.INTERVAL` expected `0`.
- **Dependencies/integration:** timerfd clockid decoding and float formatting.
- **Risks/study notes:** Alarm clockids may require kernel support/capabilities.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-timerfd-boottime-interval-only`
- **Purpose:** Timerfd case with interval set and remaining unset.
- **Key symbols/config:** name includes `interval=10.123456789`; remaining `0`, interval exact decimal.
- **Dependencies/integration:** high-precision nanosecond formatter.
- **Risks/study notes:** Floating representation precision is regression-prone.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-timerfd-monotonic-remaining-only`
- **Purpose:** Timerfd case with remaining set and interval zero.
- **Key symbols/config:** `remaining=100.987654321`, `clockid=monotonic`.
- **Dependencies/integration:** timerfd `it_value` extraction.
- **Risks/study notes:** Precision and rounding consistency required.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-timerfd-realtime-remaining-and-interval`
- **Purpose:** Timerfd with both remaining and interval populated.
- **Key symbols/config:** `clockid=realtime`, remaining `100.987654321`, interval `5.123456789`.
- **Dependencies/integration:** dual field extraction and formatting path.
- **Risks/study notes:** Strong regression signal for timerfd numeric formatting.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-udp`
- **Purpose:** Comprehensive IPv4 UDP behavior including close/established and pattern variants.
- **Key symbols/config:** full and reduced column sets, NAME/LADDR pattern checks, repeated close-state validation.
- **Dependencies/integration:** UDP socket parser, filtering/projection behavior.
- **Risks/study notes:** UDP “connected” semantics and remote addr handling vary with socket setup.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-udp-lite`
- **Purpose:** IPv4 UDP-Lite equivalent of UDP coverage.
- **Key symbols/config:** protocol label `UDP-Lite`, columns `UDPLite.*`.
- **Dependencies/integration:** UDPLite protocol recognition and field namespace.
- **Risks/study notes:** UDPLite may be unsupported on some kernels/configurations.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-udp6`
- **Purpose:** IPv6 UDP coverage matching IPv4 variant behavior.
- **Key symbols/config:** `UDPv6`, `INET6.*`, `UDP.*`, pattern match checks.
- **Dependencies/integration:** IPv6 socket and address rendering.
- **Risks/study notes:** Addr formatting (`[::]`) consistency is important.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-udp6-lite`
- **Purpose:** IPv6 UDPLite coverage.
- **Key symbols/config:** `UDPLITEv6`, `UDPLite.*` columns, close/established transitions.
- **Dependencies/integration:** UDPLite+IPv6 parser path.
- **Risks/study notes:** Feature availability/environment dependency risk similar to UDPLite v4.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-unix-dgram`
- **Purpose:** Placeholder expected file for unix datagram base test (empty output).
- **Key symbols/config:** none.
- **Dependencies/integration:** likely indicates no direct stdout assertions in this case.
- **Risks/study notes:** Empty file should be verified intentional to avoid silent coverage gaps.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-unix-dgram-ENDPOINTS-column`
- **Purpose:** Checks `ENDPOINTS` formatting for UNIX dgram peers.
- **Key symbols/config:** `endpoint_c/s` equality against `PID,test_mkfs,<fd><mode>`.
- **Dependencies/integration:** endpoint resolver for datagram sockets.
- **Risks/study notes:** Test name uses `mkfs` token in expected strings; ensure not typo mismatch with fixtures.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-unix-dgram-UNIX.IPEEER-column`
- **Purpose:** Validates `UNIX.IPEER` inode linkage behavior.
- **Key symbols/config:** `inode_s`, `inode_c`, `ipeer_s`, `ipeer_c`, relation checks.
- **Dependencies/integration:** unix peer inode extraction.
- **Risks/study notes:** One check expects `ipeer_s == 0` and `ipeer_s == inode_s`; suggests server-side specific semantics to confirm in code.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-unix-dgram-abstract`
- **Purpose:** Tests abstract UNIX datagram path formatting (`@name`).
- **Key symbols/config:** connected dgram rows, `UNIX.PATH` with and without bound path.
- **Dependencies/integration:** abstract-socket path decoding and escaping.
- **Risks/study notes:** Spaces encoded as `\x20` in expected output; encoding stability matters.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-unix-dgram-non-abstract`
- **Purpose:** Non-abstract filesystem path variant for UNIX dgram.
- **Key symbols/config:** path `test_mkfds-unix-dgram` and peer row with empty path.
- **Dependencies/integration:** unix path extraction for pathname sockets.
- **Risks/study notes:** File cleanup and bind path lifecycle can affect reliability.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-unix-in-netns-dgram`
- **Purpose:** Verifies UNIX dgram extraction inside network namespaces (pathname and abstract).
- **Key symbols/config:** `state=unconnected`, path checks, explanatory “netns extracted as expected”.
- **Dependencies/integration:** namespace-aware unix socket discovery.
- **Risks/study notes:** Requires netns fixture orchestration; capabilities are prerequisite.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-unix-in-netns-seqpacket`
- **Purpose:** Netns-specific UNIX seqpacket listen socket extraction.
- **Key symbols/config:** `type=seqpacket`, `listen`, both pathname and abstract variants.
- **Dependencies/integration:** namespace-aware unix seqpacket parsing.
- **Risks/study notes:** Similar netns fragility as dgram case.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-unix-in-netns-stream`
- **Purpose:** Netns-specific UNIX stream listen socket extraction.
- **Key symbols/config:** stream listen rows for pathname and abstract sockets.
- **Dependencies/integration:** namespace-aware unix stream parser.
- **Risks/study notes:** Confirms path rendering remains correct across namespace boundary.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-unix-stream`
- **Purpose:** Large matrix for UNIX stream/seqpacket, abstract/non-abstract, shutdown, and space-containing paths.
- **Key symbols/config:** `SOCK.STATE`, `SOCK.TYPE`, `SOCK.LISTENING`, `UNIX.PATH`; multiple scenario labels `(abs)`, `(shutdown)`.
- **Dependencies/integration:** core unix socket formatting engine across edge-case paths.
- **Risks/study notes:** High-value regression file; whitespace/path escaping and type labeling are easy to break.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-unix-stream-requiring-sockdiag`
- **Purpose:** Tests newline-containing UNIX paths that require sockdiag path extraction.
- **Key symbols/config:** escaped newlines `\x0a` in stream and seqpacket names.
- **Dependencies/integration:** netlink sock_diag integration and escaping logic.
- **Risks/study notes:** Strong indicator for escaping/sockdiag fallback correctness.

### `sources/base-system/util-linux/tests/expected/lsfd/mkfds-vsock`
- **Purpose:** Validates vsock for `STREAM`, `DGRAM`, `SEQPACKET`.
- **Key symbols/config:** states/listening flags plus `VSOCK.LADDR/LCID/LPORT/RADDR/RCID/RPORT`.
- **Dependencies/integration:** AF_VSOCK parser and local CID/address formatting.
- **Risks/study notes:** VSock support may be absent outside VMs/specific kernels.

### `sources/base-system/util-linux/tests/expected/lsfd/mount-over-same-path`
- **Purpose:** Regression for mount-over-mount path inode handling.
- **Key symbols/config:** `inode0: OK`, `inode1: OK`.
- **Dependencies/integration:** mount namespace/path resolution.
- **Risks/study notes:** Requires deterministic mount layering in test fixture.

### `sources/base-system/util-linux/tests/expected/lsfd/option-hyperlink-UNKN-type-file`
- **Purpose:** Ensures hyperlink option behavior for non-path (`UNKN`) names does not inject file URI escapes.
- **Key symbols/config:** hexdumps of `NAME=tfds=4,5` and `KNAME=anon_inode:[eventpoll]`.
- **Dependencies/integration:** hyperlink renderer conditional on path-ness/type.
- **Risks/study notes:** Byte-level assertions are strict; any escape sequence change breaks.

### `sources/base-system/util-linux/tests/expected/lsfd/option-hyperlink-character-device`
- **Purpose:** Validates hyperlink behavior for char device path `/dev/zero`.
- **Key symbols/config:** hexdumps show plain path bytes (no OSC8 hyperlink).
- **Dependencies/integration:** hyperlink policy likely excludes device nodes here.
- **Risks/study notes:** Clarifies intended scope of hyperlinking; useful for UX consistency.

### `sources/base-system/util-linux/tests/expected/lsfd/option-hyperlink-deleted-file`
- **Purpose:** Verifies hyperlink output for deleted files and `(deleted)` suffix handling.
- **Key symbols/config:** `NAME` plain path with trailing space; `KNAME` includes ` (deleted)`.
- **Dependencies/integration:** deleted-marker formatting plus hyperlink eligibility logic.
- **Risks/study notes:** Space/suffix byte-level exactness is fragile.

### `sources/base-system/util-linux/tests/expected/lsfd/option-hyperlink-regular-file`
- **Purpose:** Confirms regular file names are wrapped in OSC8 `file:///...` hyperlink sequences.
- **Key symbols/config:** hex bytes include escape sequence around `/etc/passwd` for both `NAME` and `KNAME`.
- **Dependencies/integration:** terminal hyperlink formatter.
- **Risks/study notes:** Escape-sequence portability across terminals is external; test locks generator behavior.

### `sources/base-system/util-linux/tests/expected/lsfd/option-inet`
- **Purpose:** Validates `--inet`/`-i` filtering and address-family selectors (`4`,`6`) across TCP/TCPv6/UDP.
- **Key symbols/config:** command-mode blocks (`--inet`, `--inet=4`, etc.) and expected visible rows.
- **Dependencies/integration:** option parsing and protocol-family filter pipeline.
- **Risks/study notes:** Ensures short/long options stay equivalent; protocol inclusion set must remain intentional.

### `sources/base-system/util-linux/tests/expected/lsfd/option-inet-udplite`
- **Purpose:** Same inet option coverage focused on UDP-Lite/UDPLITEv6.
- **Key symbols/config:** family filtering for UDPLite v4/v6 under `--inet`, `--inet=4`, `--inet=6`.
- **Dependencies/integration:** inet filter must include lesser-used transport protocols.
- **Risks/study notes:** Prevents accidental exclusion of UDPLite from inet option paths.

### `sources/base-system/util-linux/tests/expected/lsfd/option-pid`
- **Purpose:** Verifies `--pid`/`-p` parsing and equivalence across value orders/combinations.
- **Key symbols/config:** `QOUT`, `POUT[...]`, `EQ[...]` all expected `0`.
- **Dependencies/integration:** CLI parser normalization and set-union behavior.
- **Risks/study notes:** Guards against regression in repeated option handling.

### `sources/base-system/util-linux/tests/expected/lsfd/option-summary`
- **Purpose:** Checks summary/group aggregation mode output.
- **Key symbols/config:** groups `GROUP=10`, `PASSWD=3`, `PROC=13`.
- **Dependencies/integration:** summary aggregation logic and naming categories.
- **Risks/study notes:** Counts are fixture-dependent; useful canary for grouping semantics drift.

