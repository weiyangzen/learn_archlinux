# Research: sources/base-system/systemd/src/core/bpf-restrict-fsaccess.h

Source group: `group-008604-228bfcabd476`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/core/all-units.h`
- **Purpose:** Umbrella include that re-exports all core unit-type headers for unified access.
- **Important symbols/config:** `#pragma once`; `IWYU pragma: export` on each include to expose transitive headers intentionally.
- **Dependencies:** `automount.h`, `device.h`, `mount.h`, `path.h`, `scope.h`, `service.h`, `slice.h`, `socket.h`, `swap.h`, `target.h`, `timer.h`, `unit.h`.
- **Integration role:** Convenience include for code needing multiple unit classes and common `Unit` APIs.
- **Risks:** Large include fan-out can increase compile dependencies and rebuild scope.
- **Study notes:** Check which translation units include this vs. narrower headers to understand compile-time coupling.

### `sources/base-system/systemd/src/core/apparmor-setup.c`
- **Purpose:** Early PID1 AppArmor initialization: load cached binary policy and switch to `systemd` profile when possible.
- **Important symbols/config:** `mac_apparmor_setup()`, `HAVE_APPARMOR`, `/etc/apparmor/earlypolicy`, profile name `"systemd"`, fallback reads from `/proc/self/attr/apparmor/current` then `/proc/self/attr/current`.
- **Dependencies:** AppArmor utility shims (`sym_aa_*`), file I/O helpers, logging helpers, string utils.
- **Integration role:** Best-effort hardening during manager startup; non-fatal on errors (returns `0` after logging).
- **Risks:** Silent security degradation if profile/cache missing or incompatible; behavior depends on kernel LSM stacking and libapparmor availability.
- **Study notes:** Follow call sites of `mac_apparmor_setup()` in startup path and inspect packaging of `earlypolicy` cache.

### `sources/base-system/systemd/src/core/apparmor-setup.h`
- **Purpose:** Public declaration for AppArmor setup entrypoint.
- **Important symbols/config:** `int mac_apparmor_setup(void);`.
- **Dependencies:** None beyond basic C include graph.
- **Integration role:** Lets core startup invoke AppArmor setup without AppArmor-specific includes.
- **Risks:** API is intentionally minimal; no structured status beyond log messages.
- **Study notes:** Pair with callers to see when setup is expected vs. optional.

### `sources/base-system/systemd/src/core/audit-fd.c`
- **Purpose:** Lazy singleton management of core audit netlink FD.
- **Important symbols/config:** `get_core_audit_fd()`, `close_core_audit_fd()`, static `initialized`, static `audit_fd`.
- **Dependencies:** `have_effective_cap(CAP_AUDIT_WRITE)`, `open_audit_fd_or_warn()`, `close_audit_fd()`.
- **Integration role:** Centralizes audit channel setup and teardown for PID1 core.
- **Risks:** Process-global mutable state; sentinel errors (`-EPERM`, `-ECONNRESET`) must be interpreted consistently.
- **Study notes:** Trace all users of `get_core_audit_fd()` to verify they handle negative sentinel values correctly.

### `sources/base-system/systemd/src/core/audit-fd.h`
- **Purpose:** Interface for core audit FD lifecycle.
- **Important symbols/config:** Declarations for `get_core_audit_fd()` and `close_core_audit_fd()`.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Shared contract for components emitting audit events.
- **Risks:** None in header itself; semantics are in `.c`.
- **Study notes:** Cross-check with libaudit helper abstractions.

### `sources/base-system/systemd/src/core/automount.c`
- **Purpose:** Full implementation of `.automount` unit type using kernel autofs, including state machine, job triggering, token handling, serialization, and lifecycle hooks.
- **Important symbols/config:** `AutomountState` mapping table, `automount_vtable`, autofs ioctls (`AUTOFS_DEV_IOCTL_*`), reserved `ExtraOptions=` keys (`fd`, `pgrp`, `minproto`, `maxproto`, `direct`, `indirect`), default deps (`local-fs.target`, `local-fs-pre.target`, `umount.target`), `timeout_idle_usec` expiration.
- **Dependencies:** Unit/job manager core, mount unit integration (`UNIT_TRIGGER`, mount state notifications), `sd-event`, kernel `/dev/autofs`, mount/unmount helpers, serialization helpers.
- **Integration role:** Bridges filesystem path access events to mount unit activation and idle unmount workflows; participates in daemon-reexec via serialize/deserialize/coldplug.
- **Risks:** Complex async/state transitions; token ack correctness is critical to avoid blocked callers; external unmounts or protocol mismatches lead to failure states; kernel-specific autofs behavior (notably status-code caveat for old kernels) is handled but fragile.
- **Study notes:** Read in call-order: `automount_start()` → `automount_enter_waiting()` → `automount_dispatch_io()` → `automount_enter_running()` → `automount_trigger_notify()`; then inspect reexec path (`serialize`/`deserialize`/`coldplug`).

### `sources/base-system/systemd/src/core/automount.h`
- **Purpose:** Data model and interface for automount unit type.
- **Important symbols/config:** `AutomountResult` enum, `struct Automount` fields (`where`, `tokens`, `expire_tokens`, `pipe_fd`, `dev_id`, `timeout_idle_usec`), `automount_vtable`, `DEFINE_CAST(AUTOMOUNT, ...)`.
- **Dependencies:** `unit.h`, `core-forward.h`.
- **Integration role:** Defines per-unit runtime state consumed by core unit engine and D-Bus/property logic.
- **Risks:** Serialized fields and in-memory state must remain compatible across reload/reexec expectations.
- **Study notes:** Compare struct members with serialize/deserialize keys in `automount.c`.

### `sources/base-system/systemd/src/core/bpf-bind-iface.c`
- **Purpose:** Implements cgroup BPF program that binds unit network operations to a specific interface/VRF by interface index.
- **Important symbols/config:** `BPF_FRAMEWORK` guard, `bpf_bind_network_interface_supported()`, `bpf_bind_network_interface_install()`, skeleton `bind-iface-skel.h`, config source `cc->bind_network_interface`.
- **Dependencies:** libbpf dynamic loader, netlink interface resolution, cgroup runtime path, BPF link attach API.
- **Integration role:** Optional per-unit network constraint installed when cgroup runtime exists and directive is set.
- **Risks:** Interface rename/missing at install time downgrades enforcement (warning + ignore); support probe is cached and may mask runtime environment changes.
- **Study notes:** Inspect parser/writer of `bind_network_interface` in cgroup context to see user-facing directive behavior.

### `sources/base-system/systemd/src/core/bpf-bind-iface.h`
- **Purpose:** Public API for interface-binding BPF support/install/serialization.
- **Important symbols/config:** `bpf_bind_network_interface_supported/install/serialize`.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Enables unit/cgroup orchestration code to invoke this feature conditionally.
- **Risks:** Header is thin; runtime behavior depends heavily on BPF framework availability.
- **Study notes:** Pair with cgroup apply pipeline for order relative to other BPF policies.

### `sources/base-system/systemd/src/core/bpf-devices.c`
- **Purpose:** Builds and applies cgroup device-access BPF programs, including allow-listing specific devices/majors/classes.
- **Important symbols/config:** `PASS_JUMP_OFF` placeholder/fixup, instruction builders (`bpf_prog_allow_list_*`), policy entrypoints `bpf_devices_cgroup_init()` and `bpf_devices_apply_policy()`, static allow list in `bpf_devices_allow_list_static()`.
- **Dependencies:** BPF program abstraction, cgroup path APIs, device parsing/stat helpers, `/proc/devices` parsing for name patterns.
- **Integration role:** Replaces classic devices controller semantics with BPF in unified cgroup hierarchy.
- **Risks:** Manual BPF jump-offset fixups are error-prone; wildcard/name resolution depends on `/proc/devices` format; missing device nodes may silently skip intended rules.
- **Study notes:** Validate policy matrix (`AUTO/CLOSED/STRICT` + `allow_list`) against generated instruction flow and final return semantics.

### `sources/base-system/systemd/src/core/bpf-devices.h`
- **Purpose:** Interface for device-policy BPF program lifecycle and allow-list helpers.
- **Important symbols/config:** `bpf_devices_cgroup_init`, `bpf_devices_apply_policy`, `bpf_devices_allow_list_*`.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Called from cgroup setup code when `DevicePolicy=` / `DeviceAllow=` are evaluated.
- **Risks:** None in header itself.
- **Study notes:** Follow callers to see when `prog_installed` replacement path is exercised.

### `sources/base-system/systemd/src/core/bpf-firewall.c`
- **Purpose:** Compiles, installs, and manages cgroup SKB BPF programs for IP allow/deny filtering plus ingress/egress accounting.
- **Important symbols/config:** `ACCESS_ALLOWED/ACCESS_DENIED` bit logic in `R8`, map keys `MAP_KEY_PACKETS/MAP_KEY_BYTES`, LPM trie map prep for IPv4/IPv6, “any” shortcut handling, custom filter loading from bpffs, attach with `BPF_F_ALLOW_MULTI`.
- **Dependencies:** BPF program/map helpers, cgroup runtime/context, IP prefix utilities, set utilities, container detection for warning verbosity.
- **Integration role:** Enforces `IPAddressAllow=`, `IPAddressDeny=`, `IPAccounting=`, and custom cgroup-SKB filters at unit level.
- **Risks:** Rule precedence is subtle (deny then allow, with combined-bit behavior); map/program replacement tries to avoid gaps but can transiently stack policies; slice inheritance/reduction logic is complex and critical.
- **Study notes:** Focus on `bpf_firewall_compile()` + `bpf_firewall_install()` sequencing and how parent slice rules are folded into leaf-unit maps.

### `sources/base-system/systemd/src/core/bpf-firewall.h`
- **Purpose:** Firewall/accounting BPF API surface.
- **Important symbols/config:** compile/install/load-custom; read/reset accounting; close; one-time warning emitter.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Used by cgroup management and status-reporting paths.
- **Risks:** None in header itself.
- **Study notes:** Inspect D-Bus/status exposure to see where accounting counters are consumed.

### `sources/base-system/systemd/src/core/bpf-foreign.c`
- **Purpose:** Loads and attaches foreign (externally pinned) BPF programs to a unit cgroup while deduplicating by `(prog_id, attach_type)`.
- **Important symbols/config:** `BPFForeignKey`, hashmap ops `bpf_foreign_by_key_hash_ops`, `bpf_foreign_prepare()`, `bpf_foreign_install()`.
- **Dependencies:** bpffs path validation (`BPF_FS_MAGIC`), BPF program wrappers, cgroup runtime/context path resolution.
- **Integration role:** Enables unit config to reference preloaded/pinned BPF objects rather than systemd-generated ones.
- **Risks:** Missing/non-bpffs paths produce warnings/errors; duplicate IDs are ignored with warning; partial attach failures are aggregated (non-atomic).
- **Study notes:** Track `cc->bpf_foreign_programs` definition/parsing for user-facing config grammar and expected attach types.

### `sources/base-system/systemd/src/core/bpf-foreign.h`
- **Purpose:** Declaration for foreign BPF attach entrypoint.
- **Important symbols/config:** `int bpf_foreign_install(Unit *u);`.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Hook for cgroup setup stage.
- **Risks:** None in header itself.
- **Study notes:** Pair with cleanup paths (likely handled by `BPFProgram` unref semantics in runtime structs).

### `sources/base-system/systemd/src/core/bpf-restrict-fs.c`
- **Purpose:** BPF LSM-based filesystem-type restriction per cgroup (`RestrictFileSystems=` style behavior), including map setup/update/cleanup and parser helper.
- **Important symbols/config:** `BPF_FRAMEWORK` guard, `CGROUP_HASH_SIZE_MAX`, `bpf_restrict_fs_supported/setup/update/cleanup`, parser flags (`FILESYSTEM_PARSE_*`), key `0` in inner map stores allow-vs-deny mode.
- **Dependencies:** libbpf hooks, filesystem-name→magic mapping, LSM availability checks, set operations, cgroup runtime IDs.
- **Integration role:** Manager-level LSM program plus per-unit cgroup map entries controlling allowed/denied filesystem magic numbers.
- **Risks:** Feature depends on BPF LSM being active; invalid fs names are ignored (possible policy gaps); map update failure path must clean outer-map entry to avoid stale partial state.
- **Study notes:** Examine corresponding BPF program (`restrict-fs*.bpf.c`) to verify semantics of key `0` and per-magic checks.

### `sources/base-system/systemd/src/core/bpf-restrict-fs.h`
- **Purpose:** Public API and parse flags for filesystem restriction feature.
- **Important symbols/config:** `FilesystemParseFlags`, setup/update/cleanup/map-fd functions, parser signature.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Used by unit config parsing and cgroup application code.
- **Risks:** None in header itself.
- **Study notes:** Verify parser flag combinations against callers to avoid invert/allow-list confusion.

### `sources/base-system/systemd/src/core/bpf-restrict-fsaccess.c`
- **Purpose:** High-assurance BPF LSM enforcement for executable filesystem access (`RestrictFileSystemAccess=`), including dm-verity gating, initramfs trust window handling, anti-tamper guards, and reexec-safe FD serialization.
- **Important symbols/config:** `RestrictFileSystemAccess` string table, `restrict_fsaccess_link_names`, compile guards `BPF_FRAMEWORK && HAVE_LSM_INTEGRITY_TYPE`, dual load path (full vs `_compat` `bdev_setintegrity`), `DMVERITY_DEVICES_MAX`, `.bss` layout assertions, guard ID population (`protected_map_id_*`, `protected_prog_ids`, `protected_link_ids`).
- **Dependencies:** libbpf skeleton (`restrict-fsaccess-skel.h`), LSM support probe, dm-verity sysfs param read, initrd detection, mmap-based `.bss` map mutation, serialization helpers.
- **Integration role:** System-manager startup hardening path; attaches multiple LSM hooks and persists link/map FDs across daemon reexec, with strict validation of deserialized FDs.
- **Risks:** Very sensitive failure modes: partial FD restoration is treated fatal (good), but platform prerequisites are strict; trust-window logic around switch-root/dev_t reuse is security-critical; ABI coupling to skeleton `.bss` layout must remain exact.
- **Study notes:** Review companion BPF source for each link enum hook and verify end-to-end lifecycle: setup → guard populate → FD dup/serialize → reexec validate → close initramfs trust.

### `sources/base-system/systemd/src/core/bpf-restrict-fsaccess.h`
- **Purpose:** Types/constants/API for restrict-fsaccess feature and shared testable layout/macros.
- **Important symbols/config:** `RestrictFileSystemAccess` enum, link-slot enum, `DMVERITY_DEVICES_MAX`, `STAT_DEV_TO_KERNEL`, `struct restrict_fsaccess_bss`, setup/prepare/guard/serialize functions.
- **Dependencies:** `core-forward.h`, `shared-forward.h`, `sys/sysmacros.h`.
- **Integration role:** Contract between core C code, generated skeleton `.bss`, and tests.
- **Risks:** `restrict_fsaccess_bss` layout drift would break runtime mmap update assumptions.
- **Study notes:** Keep header and BPF global-variable order synchronized; assertions in `.c` already enforce this.

### `sources/base-system/systemd/src/core/bpf-restrict-ifaces.c`
- **Purpose:** Builds and installs ingress+egress cgroup BPF filters restricting allowed/denied network interface indices.
- **Important symbols/config:** `prepare_restrict_ifaces_bpf()`, `is_allow_list` rodata flag, map `sd_restrictif`, support probe caching, install/serialize/add-initial-fd helpers.
- **Dependencies:** libbpf skeleton `restrict-ifaces-skel.h`, rtnetlink interface resolution, cgroup runtime path, fdset for pre-existing links on reload/reexec.
- **Integration role:** Enforces `RestrictNetworkInterfaces=` policy at cgroup boundary for unit traffic.
- **Risks:** Unknown interface names are ignored (warning), which may weaken expected policy; requires runtime cgroup and BPF support.
- **Study notes:** Check parser semantics for allow-vs-deny list and how empty sets are treated by the BPF program.

### `sources/base-system/systemd/src/core/bpf-restrict-ifaces.h`
- **Purpose:** API declarations for restrict-ifaces support/install/serialization and restored-link handling.
- **Important symbols/config:** `bpf_restrict_ifaces_add_initial_link_fd()` contract comments.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Used by deserialization/cgroup setup pipeline.
- **Risks:** None in header itself.
- **Study notes:** Confirm caller closes restored FDs after successful reinstallation (implemented in `.c`).

### `sources/base-system/systemd/src/core/bpf-socket-bind.c`
- **Purpose:** Implements cgroup BPF enforcement for socket bind allow/deny rules (IPv4 and IPv6 programs).
- **Important symbols/config:** `SOCKET_BIND_MAX_RULES` check, `update_rules_map()`, maps `sd_bind_allow`/`sd_bind_deny`, programs `sd_bind4`/`sd_bind6`, initial-link FD restoration helpers.
- **Dependencies:** libbpf skeleton `socket-bind-skel.h`, shared bind rule struct (`socket-bind-api.bpf.h`), cgroup path helpers, fdset management.
- **Integration role:** Enforces `SocketBindAllow=` / `SocketBindDeny=` style cgroup restrictions during unit runtime.
- **Risks:** Rule-count overflow hard-fails; missing rules default to AF_MATCH_NOTHING sentinel behavior, so semantics depend on BPF-side defaults; interface relies on cgroup attach success for both v4/v6.
- **Study notes:** Review BPF-side rule evaluation order and precedence between allow and deny maps to confirm policy intent.

### `sources/base-system/systemd/src/core/bpf-socket-bind.h`
- **Purpose:** Header for socket-bind BPF feature lifecycle.
- **Important symbols/config:** support probe, add-initial-fd, install, serialize.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Called by cgroup unit setup and state serialization logic.
- **Risks:** None in header itself.
- **Study notes:** Compare with restrict-ifaces pattern; both use restored link FDs for reload/reexec continuity.

