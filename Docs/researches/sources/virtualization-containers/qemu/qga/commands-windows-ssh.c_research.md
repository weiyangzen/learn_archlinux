# Research: sources/virtualization-containers/qemu/qga/commands-windows-ssh.c

Source group: `group-036568-83cec367d1ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/qga/channel-posix.c`
- **Purpose:** POSIX transport backend for QGA channel I/O over virtio-serial, ISA serial, Unix socket listen, and vsock listen.
- **Important symbols/config:** `GAChannel`, `ga_channel_open()`, `ga_channel_client_add()`, `ga_channel_write_all()`, `GA_CHANNEL_BAUDRATE_DEFAULT`; platform branches for Solaris and FreeBSD termios behavior.
- **Dependencies:** GLib `GIOChannel`/main-loop watches, QEMU socket helpers (`unix_listen`, `socket_parse`, `socket_listen`, `qemu_accept`, `qemu_set_blocking`), QAPI `Error`.
- **Integration role:** Bridges OS FDs into the agent event loop and drives higher-level command processing via callback (`GAChannelCallback`).
- **Risks/study notes:** Single-client listen model by design; partial error propagation is mixed (warnings vs hard errors); termios setup is critical for ISA serial correctness; watch lifecycle (`listen` re-enabled after client close) is key to reconnect behavior.

## `sources/virtualization-containers/qemu/qga/channel-win32.c`
- **Purpose:** Windows channel backend implementing async overlapped reads and synchronous write loop for QGA serial channels.
- **Important symbols/config:** `GAChannelReadState`, custom `GSource` funcs (`ga_channel_prepare/check/dispatch`), `ga_channel_read()`, `ga_channel_write_all()`.
- **Dependencies:** Win32 I/O (`ReadFile`, `GetOverlappedResult`, `WriteFile`, `CreateEvent`), GLib custom source/poll integration, `QGA_READ_COUNT_DEFAULT`.
- **Integration role:** Emulates pollable readiness on Windows and translates channel events into `GAChannelCallback` for core agent loop.
- **Risks/study notes:** Buffer compaction + pending byte accounting is subtle; `pending_events` handling is nontrivial and easy to regress; completion/error code mapping (EOF/resource/abort) is compatibility-sensitive.

## `sources/virtualization-containers/qemu/qga/channel.h`
- **Purpose:** Cross-platform channel interface contract for QGA.
- **Important symbols/config:** `GAChannelMethod` enum (virtio/ISA/unix/vsock listen), `GAChannelCallback`, APIs `ga_channel_new/free/read/write_all`.
- **Dependencies:** GLib types and QGA method implementations in platform files.
- **Integration role:** Decouples command layer from transport backend details.
- **Risks/study notes:** API assumes callback-driven readiness model; behavior differences across backends must still satisfy this contract.

## `sources/virtualization-containers/qemu/qga/commands-bsd.c`
- **Purpose:** BSD-specific command helpers, mainly fsfreeze/thaw and network MAC extraction.
- **Important symbols/config:** `build_fs_mount_list()`, `qmp_guest_fsfreeze_do_freeze_list()`, `qmp_guest_fsfreeze_do_thaw()`, `guest_get_hw_addr()`, `UFSSUSPEND`.
- **Dependencies:** BSD mount/ioctl APIs (`getmntinfo`, `statfs`, `/dev/ufssuspend`), QTAILQ mount list from `commands-common.h`.
- **Integration role:** Provides BSD implementations called by common QMP command wrappers.
- **Risks/study notes:** Freeze state is global (`ufssuspend_fd`, `ufssuspend_cnt`); only UFS gets suspended; error paths must close fd to avoid stale frozen-state tracking.

## `sources/virtualization-containers/qemu/qga/commands-common-ssh.c`
- **Purpose:** Shared SSH authorized_keys file/key validation utilities.
- **Important symbols/config:** `read_authkeys()`, `check_openssh_pub_keys()`, `check_openssh_pub_key()`.
- **Dependencies:** GLib file/string helpers; QAPI `Error`; `strList`.
- **Integration role:** Reused by POSIX and Windows SSH command handlers.
- **Risks/study notes:** Validation is intentionally minimal (reject comment-only/null/newline-containing key); does not parse OpenSSH key algorithm/body rigorously.

## `sources/virtualization-containers/qemu/qga/commands-common-ssh.h`
- **Purpose:** Declarations for shared SSH helper functions.
- **Important symbols/config:** Prototypes for `read_authkeys` and key validators.
- **Dependencies:** `qapi-builtin-types.h` (`strList`).
- **Integration role:** Common include used by both SSH platform implementations.
- **Risks/study notes:** No include guard shown in snippet; relies on compiler/project include discipline.

## `sources/virtualization-containers/qemu/qga/commands-common.h`
- **Purpose:** Shared command-layer types/prototypes across OS backends.
- **Important symbols/config:** `FsMount`/`FsMountList`, fsfreeze/fstrim function declarations, `guest_get_hw_addr()`, file handle accessors, `qga_get_host_name()`.
- **Dependencies:** QAPI types, guest-agent core, QTAILQ, OS-specific headers via feature macros.
- **Integration role:** Central interface that lets common POSIX/Windows logic call platform-specialized helpers.
- **Risks/study notes:** Conditional fields in `FsMount` (e.g., FreeBSD-only members) require careful cross-platform compilation awareness.

## `sources/virtualization-containers/qemu/qga/commands-linux.c`
- **Purpose:** Linux-specific QMP command implementations: mount discovery, fsfreeze/fstrim, disk/fs topology, NVMe SMART, suspend, CPU/memory hotplug controls, stats, routes.
- **Important symbols/config:** `build_fs_mount_list()`, `qmp_guest_fsfreeze_do_*`, `qmp_guest_get_disks()`, `qmp_guest_get_fsinfo()`, `qmp_guest_fstrim()`, `qmp_guest_suspend_*`, `qmp_guest_get_vcpus/set_vcpus`, `qmp_guest_get_memory_*`, `qmp_guest_get_diskstats/cpustats`, `qmp_guest_network_get_route()`.
- **Dependencies:** `/proc` + `/sys` parsing, ioctl families (`FIFREEZE/FITHAW/FITRIM`, NVMe admin cmd), optional `libudev`, QAPI list/error machinery.
- **Integration role:** Largest Linux backend feeding high-level QGA management APIs with detailed guest introspection/control.
- **Risks/study notes:** Heavy dependence on kernel/sysfs/proc format stability; many best-effort branches intentionally swallow partial errors; hardware path parsing logic (PCI/CCW/virtio) is complex and regression-prone.

## `sources/virtualization-containers/qemu/qga/commands-posix-ssh.c`
- **Purpose:** POSIX implementation of SSH key management QMP commands (add/remove/list).
- **Important symbols/config:** `qmp_guest_ssh_add_authorized_keys`, `qmp_guest_ssh_remove_authorized_keys`, `qmp_guest_ssh_get_authorized_keys`; unit-test harness under `QGA_BUILD_UNIT_TEST`.
- **Dependencies:** passwd lookup (`g_unix_get_passwd_entry`), filesystem ops (`g_file_*`, `chown`, `chmod`, `mkdir`), shared SSH validators.
- **Integration role:** Exposes guest SSH key lifecycle controls for POSIX guests through QGA.
- **Risks/study notes:** Security correctness depends on ownership/permission writes (`0700` dir, `0600` file); key de-dup relies on exact string match; comments/blank lines filtered only on read path.

## `sources/virtualization-containers/qemu/qga/commands-posix.c`
- **Purpose:** Core POSIX command backend: shutdown/time sync, guest-file API, fsfreeze orchestration/hooks, password changes, network/user/os info, load average, hostname.
- **Important symbols/config:** `ga_run_command()`, `qmp_guest_shutdown`, `qmp_guest_set_time`, guest file handle state machine (`RW_STATE_*`), `qmp_guest_fsfreeze_*`, `qmp_guest_set_user_password`, `qmp_guest_network_get_interfaces`, `qmp_guest_get_users`, `qmp_guest_get_osinfo`.
- **Dependencies:** fork/exec/pipes, POSIX syscalls, GLib, QAPI objects, per-OS conditionals (Linux/BSD/Solaris/UTMPX).
- **Integration role:** Implements many cross-platform-visible QMP commands for Unix-like guests.
- **Risks/study notes:** Command spawning and pipe IO is sensitive to deadlocks/exit handling; file API intentionally nonblocking for FIFOs/pipes; freeze logic toggles global frozen state and must avoid self-deadlock.

## `sources/virtualization-containers/qemu/qga/commands-win32.c`
- **Purpose:** Windows backend for QMP commands: file ops, shutdown/suspend/time, disk/fs/network/user/os/device info, VSS freeze/thaw, load average emulation.
- **Important symbols/config:** Win file handle table, `qmp_guest_get_disks/fsinfo`, VSS-backed `qmp_guest_fsfreeze_*`, `qmp_guest_network_get_interfaces/route`, `qmp_guest_get_osinfo`, `qmp_guest_get_devices`, lazy `qmp_guest_get_load`.
- **Dependencies:** Broad Win32 API surface (SetupAPI, NetIO/IP Helper, PDH, WTS, Registry, VSS helper layer), GLib/QAPI.
- **Integration role:** Full Windows parity layer for QGA management capabilities.
- **Risks/study notes:** Large API surface means many partial-failure cases; version detection matrices may age; async/threaded operations (suspend/load sampling) need careful lifecycle cleanup.

## `sources/virtualization-containers/qemu/qga/commands-windows-ssh.c`
- **Purpose:** Windows OpenSSH-specific authorized_keys management with ACL hardening.
- **Important symbols/config:** `WindowsUserInfo`, `get_user_info()`, ACL builders (`create_acl_base/user/create_acl`), `create_ssh_directory()`, `set_file_permissions()`, QMP SSH key add/remove/get functions.
- **Dependencies:** Windows security APIs (`SetNamedSecurityInfo`, SIDs, ACL APIs), profile/programdata path APIs, shared SSH key helpers.
- **Integration role:** Provides secure Windows-side equivalent of SSH key management, including admin special-case path (`%ProgramData%\ssh\administrators_authorized_keys`).
- **Risks/study notes:** ACL correctness is security-critical; admin vs non-admin path split must match OpenSSH expectations; SID conversion and permission inheritance flags are common failure points.

## `sources/virtualization-containers/qemu/qga/commands-windows-ssh.h`
- **Purpose:** Windows SSH helper type definitions and cleanup declaration.
- **Important symbols/config:** `WindowsUserInfo` fields (`sshDirectory`, `authorizedKeyFile`, `SSID`, `isAdmin`), `free_userInfo()`, `G_DEFINE_AUTO_CLEANUP_FREE_FUNC`.
- **Dependencies:** GLib cleanup macro support.
- **Integration role:** Shared struct contract between Windows SSH implementation functions.
- **Risks/study notes:** Ownership model is manual but aided by `g_auto`; all heap and `LocalFree`-managed fields must stay synchronized with `free_userInfo()`.

