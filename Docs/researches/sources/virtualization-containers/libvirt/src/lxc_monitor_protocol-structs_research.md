# Research: sources/virtualization-containers/libvirt/src/lxc_monitor_protocol-structs

Source group: `group-029579-9b833b07fd15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/libvirt_private.syms`
- **Purpose:** Master list of *private* libvirt symbols exported from `libvirt.so` for internal consumers (daemons, tools, loadable modules), not for installed public headers.
- **Important symbols/config:** Organized by header path, then symbol name; spans access control, domain/network/storage/object models, RPC helpers, host device management, security managers, cgroups, process/network/file utilities, etc.
- **Dependencies:** Consumed by Meson symbol-generation flow (`meson_gen_sym`) alongside `libvirt_public.syms` and conditional `libvirt_*.syms`.
- **Integration role:** Feeds version-script generation with a release-specific private namespace (`LIBVIRT_PRIVATE_<project_version>`), protecting internal ABI coupling.
- **Risks:** Any missing/renamed symbol can break runtime linking of internal binaries/modules; sort/order discipline is enforced by tests; accidental inclusion of unstable interfaces here broadens internal ABI surface.
- **Study notes:** Read by subsystem families (`conf/*`, `rpc/*`, `util/*`, `hypervisor/*`) to map ownership; conversion helpers (`*FromString/*ToString`) are pervasive ABI touchpoints.

### FILE: `sources/virtualization-containers/libvirt/src/libvirt_probes.d`
- **Purpose:** DTrace/SystemTap probe provider definition (`provider libvirt`) for runtime observability.
- **Important symbols/config:** Probe groups for GLib event loop, object lifecycle, RPC socket/client/server traffic, auth decisions, TLS context/session, keepalive lifecycle.
- **Dependencies:** Built only when `WITH_DTRACE_PROBES`; Meson generates probe header/object and `.stp` tapset.
- **Integration role:** Instrumentation hooks across `util/`, `rpc/`, and `remote/` paths without changing external API.
- **Risks:** Probe signature drift vs callsites can break probe builds; one arg name (`coundToDeath`) looks typo-prone and can mislead trace consumers.
- **Study notes:** Good entry point for diagnosing event-loop stalls, RPC latency, auth failures, and TLS handshake issues.

### FILE: `sources/virtualization-containers/libvirt/src/libvirt_public.syms`
- **Purpose:** Canonical versioned export map for `libvirt.so` public C API.
- **Important symbols/config:** Version blocks `LIBVIRT_0.0.3` through `LIBVIRT_11.2.0`, each inheriting prior block and appending newly introduced API.
- **Dependencies:** Used directly by linker version-script flow; checked by driver-name and symbol tests.
- **Integration role:** Enforces backward compatibility and minimum-runtime enforcement via symbol versioning while soname remains stable.
- **Risks:** Wrong version placement or symbol omission causes ABI regressions (new apps on old libs, or link/runtime failures).
- **Study notes:** This file is the historical API timeline; useful for feature gating by libvirt version.

### FILE: `sources/virtualization-containers/libvirt/src/libvirt_qemu.syms`
- **Purpose:** Public versioned export map for `libvirt-qemu.so`.
- **Important symbols/config:** QEMU-specific API set: monitor command(s), attach, agent command, monitor event register/deregister.
- **Dependencies:** Used as version script for `virt-qemu` shared library.
- **Integration role:** Separates generic libvirt API from QEMU-driver-specific extension surface.
- **Risks:** Small surface but high compatibility impact for tooling that uses monitor/agent passthroughs.
- **Study notes:** Procedure growth is conservative; additions are sparse and version-tagged.

### FILE: `sources/virtualization-containers/libvirt/src/libvirt_remote.syms`
- **Purpose:** Private export map for RPC/remote stack symbols.
- **Important symbols/config:** `xdr_*` wildcard export, Win32 fallback explicit `xdr_virNetMessageError`, plus virNet* client/server/message/service APIs.
- **Dependencies:** Tied to remote/RPC implementation and generated XDR artifacts.
- **Integration role:** Enables internal RPC components (including daemon-side pieces) to link against shared remote plumbing.
- **Risks:** Wildcard export can unintentionally widen symbol surface; cross-platform divergence is explicitly noted.
- **Study notes:** Focus areas are transport lifecycle, auth state, stream handling, and pre/post-exec restart support.

### FILE: `sources/virtualization-containers/libvirt/src/libvirt_sasl.syms`
- **Purpose:** SASL-specific private export map.
- **Important symbols/config:** Session/context constructors, mech negotiation, encode/decode, identity/key-size accessors; socket/client/server SASL session setters/getters.
- **Dependencies:** Only meaningful when SASL support is enabled in build.
- **Integration role:** Plugs SASL authentication/security layer into RPC transport abstractions.
- **Risks:** Conditional presence means consumers must align with `WITH_SASL`; mismatch leads to unresolved symbols.
- **Study notes:** Complements `libvirt_socket.syms` and `libvirt_remote.syms` for full auth+transport stack.

### FILE: `sources/virtualization-containers/libvirt/src/libvirt_socket.syms`
- **Purpose:** TLS/socket transport export map (private).
- **Important symbols/config:** virNetSocket connect/listen/read/write/FD-pass APIs and virNetTLS context/session APIs.
- **Dependencies:** RPC transport layer, TLS backend init paths.
- **Integration role:** Foundation transport primitives used by client/server remote communication.
- **Risks:** ABI changes here cascade to all RPC consumers; security-sensitive paths (certificate checks, handshake) are concentrated here.
- **Study notes:** Pair with SASL symbols to understand layered security model (TLS then optional SASL).

### FILE: `sources/virtualization-containers/libvirt/src/libvirt_vmware.syms`
- **Purpose:** Conditional private exports for VMware-related parsing helpers.
- **Important symbols/config:** `vmwareDriverTypeFromString`, `vmwareParseVersionStr`.
- **Dependencies:** Enabled only with `WITH_VMWARE`.
- **Integration role:** Minimal VMware-specific helper surface without polluting generic exports.
- **Risks:** Feature-flagged ABI; unavailable in builds without VMware support.
- **Study notes:** Very narrow scope, mostly string/driver-type conversion support.

### FILE: `sources/virtualization-containers/libvirt/src/libvirt_vmx.syms`
- **Purpose:** Conditional private exports for VMX conversion/parsing utilities.
- **Important symbols/config:** VMX parse/format, UTF-8 conversion, hex escape/unescape, XML conf init.
- **Dependencies:** Enabled by `WITH_ESX` or `WITH_VMWARE`.
- **Integration role:** Bridges VMware/ESX VMX config representation and libvirt domain XML tooling.
- **Risks:** Build-option-dependent presence; parser/formatter correctness is critical for config round-trip integrity.
- **Study notes:** Central for ESX/VMware import-export workflows.

### FILE: `sources/virtualization-containers/libvirt/src/lock_protocol-structs`
- **Purpose:** RPC protocol struct snapshot for lockspace service.
- **Important symbols/config:** Owner identity struct, register/restrict/new/resource create/delete/acquire/release args, procedure enum IDs `1..8`.
- **Dependencies:** Validated against corresponding `.x` protocol definition by build tests.
- **Integration role:** Defines wire-level contract for lock manager operations.
- **Risks:** Procedure ID or struct layout drift breaks protocol compatibility; flags are generic `u_int`, so semantic validation must happen server-side.
- **Study notes:** Operations model explicit resource lifecycle and ownership binding.

### FILE: `sources/virtualization-containers/libvirt/src/lxc_monitor_protocol-structs`
- **Purpose:** RPC struct snapshot for LXC monitor event channel.
- **Important symbols/config:** Exit status enum (`ERROR/SHUTDOWN/REBOOT`), init-event with `initpid`, procedures `EXIT_EVENT` and `INIT_EVENT`.
- **Dependencies:** Checked against protocol generator/test flow.
- **Integration role:** Communicates container lifecycle signals from monitor to management side.
- **Risks:** Tiny protocol, so enum/value mismatch has immediate behavioral impact.
- **Study notes:** Event-only protocol; no request/response command set shown here.

### FILE: `sources/virtualization-containers/libvirt/src/lxc_protocol-structs`
- **Purpose:** RPC struct snapshot for LXC-specific remote procedure(s).
- **Important symbols/config:** Domain identity struct and `lxc_domain_open_namespace_args`; one procedure ID `LXC_PROC_DOMAIN_OPEN_NAMESPACE = 1`.
- **Dependencies:** Shares remote domain types (`remote_nonnull_domain`, UUID/string primitives).
- **Integration role:** Exposes namespace-opening operation for LXC domain management.
- **Risks:** Single-procedure protocol means extensions require careful numbering/version handling.
- **Study notes:** Good minimal example of libvirt’s XDR-generated protocol style.

### FILE: `sources/virtualization-containers/libvirt/src/meson.build`
- **Purpose:** Central build orchestration for `src/` (deps, symbol scripts, shared libs, modules, daemons, install targets, checks).
- **Important symbols/config:**  
  - Conditional symbol-file selection (`used_sym_files` vs `sym_files`) by OS/features.  
  - `libvirt.syms` generation using public+private+dynamic symbol sets.  
  - Shared libs: `virt`, `virt-qemu`, `virt-lxc`, optional `virt-admin`.  
  - Optional DTrace pipeline (`libvirt_probes.d` -> header/object/stap).  
  - Extensive test gates: symbol checks, sort checks, driver checks, protocol sync checks.
- **Dependencies:** Core deps include glib/libxml plus many optional stacks (gnutls, sasl, libssh, apparmor/selinux, rpc/xdr, etc.).
- **Integration role:** The place where ABI policy, feature toggles, daemon/module composition, and packaging/install layout converge.
- **Risks:** Feature-matrix complexity can hide missing symbol/dependency combinations; version-script wiring errors directly affect ABI visibility.
- **Study notes:** For ABI/debug work, follow `public_sym_file`, `used_sym_files`, `custom_target('libvirt.syms')`, and `check-symfile/check-symsorting` tests first.

### FILE: `sources/virtualization-containers/libvirt/src/qemu_protocol-structs`
- **Purpose:** RPC struct snapshot for QEMU-specific remote API.
- **Important symbols/config:** Args/returns for monitor command, attach, agent command, monitor event register/deregister/event delivery, monitor command with files; procedure enum IDs `1..7`.
- **Dependencies:** Reuses shared remote domain/string types; tied to libvirt-qemu API surface.
- **Integration role:** Wire contract between client and remote daemon for QEMU extension operations beyond generic libvirt core API.
- **Risks:** Command/event payload fields are string-heavy and flag-driven; validation and compatibility handling are crucial.
- **Study notes:** Procedure set aligns closely with `libvirt_qemu.syms` exported functions and event APIs.

