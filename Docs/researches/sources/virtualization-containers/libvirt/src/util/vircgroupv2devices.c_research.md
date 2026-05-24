# Research: sources/virtualization-containers/libvirt/src/util/vircgroupv2devices.c

Source group: `group-029655-6a18e8cd49ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/util/vircgroupv2.c`
- **Purpose:** Full cgroups v2 backend implementation for libvirt’s generic `virCgroupBackend` interface (detect, create, manage, and query resource controls).
- **Important symbols/config:**
  - `VIR_ENUM_IMPL(virCgroupV2Controller, ...)` maps libvirt controller IDs to v2 names.
  - `virCgroupV2Backend` function table wires all v2 operations.
  - Controller discovery via `cgroup.controllers`; implicit support flags added for `cpuacct`, `freezer`, and BPF-backed `devices`.
- **Dependencies:** Linux `/proc/mounts`, cgroupfs files, `vircgroup*` core helpers, `vircgroupv2devices.*` for BPF device ACLs, `virsystemd` for scope naming, GLib utilities.
- **Integration role:** Central adapter used by higher-level domain/container drivers to enforce CPU/memory/IO/cpuset/freezer/device policies under unified hierarchy.
- **Risks:** String-based parsing of kernel files (`cpu.max`, `io.stat`, `memory.stat`) is format-sensitive; selective controller-enable failures may silently degrade limits; unit conversions (bytes↔KB, usec↔nsec) are easy regression points.
- **Study notes:** Follow lifecycle in order: `available` → mount/placement/controller detect → `makeGroup`/`addTask` → per-controller setters/getters; then trace device policy path into `vircgroupv2devices.c`.

## FILE: `sources/virtualization-containers/libvirt/src/util/vircgroupv2.h`
- **Purpose:** Public declaration for v2 backend registration.
- **Important symbols/config:** `virCgroupV2Register(void)`.
- **Dependencies:** None beyond compile-time inclusion.
- **Integration role:** Called during cgroup backend initialization/registration.
- **Risks:** Minimal; registration order matters at call sites.
- **Study notes:** Pair with `virCgroupV2Register()` implementation in `vircgroupv2.c`.

## FILE: `sources/virtualization-containers/libvirt/src/util/vircgroupv2devices.c`
- **Purpose:** Implements cgroup v2 device access control via attached BPF program + hash map of allow rules.
- **Important symbols/config:**
  - `virCgroupV2DevicesLoadProg()` embeds BPF instruction stream for cgroup device checks.
  - `Detect/Create/Prepare/Attach/Close` functions manage program/map lifecycle.
  - `VIR_CGROUP_V2_INITIAL_BPF_MAP_SIZE` and map doubling logic handle growth.
- **Dependencies:** Linux BPF APIs (through `virbpf` wrappers), cgroup path resolution from `vircgroup`, fd operations, kernel support for `BPF_CGROUP_DEVICE`.
- **Integration role:** Backend helper used by `vircgroupv2.c` for `allowDevice/denyDevice/allowAll/denyAll`.
- **Risks:** Kernel feature mismatch/permissions (`EPERM`, unsupported BPF ops), reliance on first attached program/map during detection, map replacement correctness during resize.
- **Study notes:** Validate key encoding (`major<<32 | minor`) and permission bit packing (`BPF_DEVCG_*`) when auditing device rule behavior.

## FILE: `sources/virtualization-containers/libvirt/src/util/vircgroupv2devices.h`
- **Purpose:** Declarations for v2 BPF device helper API.
- **Important symbols/config:** Availability/prog lifecycle APIs, `virCgroupV2DevicesGetPerms`, `virCgroupV2DevicesGetKey`.
- **Dependencies:** `vircgroup.h`, system integer types.
- **Integration role:** Shared contract between v2 cgroup backend and device-BPF implementation.
- **Risks:** API misuse can leave stale fds/maps if lifecycle functions are skipped.
- **Study notes:** `virCgroupV2DevicesAvailable` is `ATTRIBUTE_MOCKABLE`, useful for tests.

## FILE: `sources/virtualization-containers/libvirt/src/util/vircommand.c`
- **Purpose:** Core process execution framework for libvirt (fork/exec, sync/async runs, IO piping, fd passing, daemonization, sandbox-ish setup hooks).
- **Important symbols/config:**
  - `struct _virCommand` stores args/env/fds/limits/security labels/handshake state.
  - `virExec()` + `virFork()` implement robust child setup.
  - `virCommandRun`, `RunAsync`, `Wait`, `Abort`, `DoAsyncIO`, handshake APIs.
  - Global dry-run infrastructure (`virCommandSetDryRun`) for testability.
- **Dependencies:** POSIX process/syscall layer, `virprocess`, `virfile`, `virthread`, `virpidfile`, SELinux/AppArmor/cap-ng (optional), GLib memory/string helpers.
- **Integration role:** Widely reused utility for invoking helper binaries and hooks safely/consistently across libvirt subsystems.
- **Risks:** High complexity around fd inheritance/closure and async IO; pre-exec hook must be async-signal-safe; global dry-run state is process-global (not inherently thread-scoped).
- **Study notes:** Understand allowed IO modes matrix (string IO vs caller FDs vs daemon vs async) and handshake sequence to avoid deadlocks/misuse.

## FILE: `sources/virtualization-containers/libvirt/src/util/vircommand.h`
- **Purpose:** Public API for command construction/execution and result handling.
- **Important symbols/config:** Builder-style setters (`AddArg*`, `AddEnv*`, fd routing), execution APIs (`Run`, `RunAsync`, `Wait`), handshake and async IO toggles.
- **Dependencies:** `virbuffer.h`, platform/process types.
- **Integration role:** Stable utility interface consumed broadly in libvirt code.
- **Risks:** Misordered API usage is deferred and surfaced later at run time; caller must honor ownership/lifecycle contracts.
- **Study notes:** Many setup errors are intentionally delayed until run/wait; check return codes at execution boundaries.

## FILE: `sources/virtualization-containers/libvirt/src/util/vircommandpriv.h`
- **Purpose:** Private/testing extensions for `virCommand`.
- **Important symbols/config:** Dry-run token/callback APIs and `virCommandPeekSendBuffers`.
- **Dependencies:** Guarded include via `LIBVIRT_VIRCOMMANDPRIV_H_ALLOW`.
- **Integration role:** Used by `vircommand.c` and tests to intercept/inspect command execution behavior.
- **Risks:** Private API, not for general consumers; misuse can affect global dry-run state.
- **Study notes:** Dry-run token cleanup resets global dry-run hooks automatically.

## FILE: `sources/virtualization-containers/libvirt/src/util/virconf.c`
- **Purpose:** Parser/serializer for libvirt config dialects (Xen-like subset plus VMX/LXC variants) with typed getters/setters.
- **Important symbols/config:**
  - Recursive parser (`virConfParse*`) for names, values, lists, comments, separators.
  - Flags: `VIR_CONF_FLAG_VMX_FORMAT`, `VIR_CONF_FLAG_LXC_FORMAT` alter grammar/type rules.
  - Typed accessors (`GetValueString/Int/Bool/...`) enforce type/range constraints.
- **Dependencies:** GLib allocation/string helpers, `virbuffer`, `virfile`, error/logging utilities, filesystem IO.
- **Integration role:** Common config ingestion/emission utility used by components reading legacy or simple key/value configs.
- **Risks:** Limited grammar (no rich escaping), strict type expectations can reject loosely formatted configs, 10MB hard read cap, formatting/comments may change on write.
- **Study notes:** VMX/LXC modes intentionally restrict numeric/list behavior; review before adding new config keys relying on richer syntax.

## FILE: `sources/virtualization-containers/libvirt/src/util/virconf.h`
- **Purpose:** Public type and API declarations for config parsing/access.
- **Important symbols/config:** `virConfType`, `virConfFlags`, `virConfValue`, typed getter/setter and persistence APIs.
- **Dependencies:** `virenum.h`, standard integer types.
- **Integration role:** Contract layer for modules consuming parsed config trees.
- **Risks:** Callers must match requested getter with actual config value type.
- **Study notes:** `virConfValue` is a tagged union-like struct; list values are linked lists.

## FILE: `sources/virtualization-containers/libvirt/src/util/vircrypto.c`
- **Purpose:** Crypto helpers for hashing and symmetric encryption/decryption.
- **Important symbols/config:**
  - Hash support table maps libvirt enums to GnuTLS digest algorithms.
  - AES-256-CBC encrypt/decrypt helpers with explicit PKCS#7-style padding handling.
  - `virCryptoHashString` hex-encodes digest output.
- **Dependencies:** GnuTLS crypto APIs, libvirt error/log helpers, secure erase helper.
- **Integration role:** Shared utility for components needing deterministic hashes or encrypted blob handling.
- **Risks:** CBC mode provides confidentiality only (no integrity/authentication); MD5 remains exposed for compatibility; hash API uses `strlen(input)` so it is string-oriented, not arbitrary binary-safe input.
- **Study notes:** Key/IV sizes are strictly enforced (`32`/`16` bytes for AES256CBC); caller owns sensitive buffer cleanup on success paths.

## FILE: `sources/virtualization-containers/libvirt/src/util/vircrypto.h`
- **Purpose:** Public crypto helper declarations and constants.
- **Important symbols/config:** Hash sizes, `virCryptoHash`, `virCryptoCipher`, hash/encrypt/decrypt function prototypes.
- **Dependencies:** `internal.h`.
- **Integration role:** API surface for users of libvirt utility crypto.
- **Risks:** Presence of MD5 enum may tempt unsafe use if not constrained by callers.
- **Study notes:** Only `VIR_CRYPTO_CIPHER_AES256CBC` is currently implemented.

## FILE: `sources/virtualization-containers/libvirt/src/util/virdaemon.c`
- **Purpose:** Shared daemon bootstrap utilities: background forking, logging setup, UNIX socket path derivation.
- **Important symbols/config:**
  - `virDaemonForkIntoBackground()` uses double-fork + status pipe protocol.
  - `virDaemonSetupLogging()` applies precedence (`config` → `env` → CLI overrides).
  - `virDaemonUnixSocketPaths()` builds privileged/unprivileged socket locations.
- **Dependencies:** POSIX process/filesystem APIs, `virlog`, `virutil`, `configmake` paths.
- **Integration role:** Reused by daemon binaries to standardize startup behavior and endpoint pathing.
- **Risks:** Parent/grandchild synchronization depends on status-byte discipline; runtime dir creation/umask handling affects socket security; Win32 returns `ENOTSUP`.
- **Study notes:** Unprivileged socket pathing uses per-user runtime dir; privileged uses `RUNSTATEDIR/libvirt`.

## FILE: `sources/virtualization-containers/libvirt/src/util/virdaemon.h`
- **Purpose:** Daemon utility declarations plus daemon error code enum-to-string mapping.
- **Important symbols/config:** `VIR_DAEMON_ERR_*`, `virDaemonForkIntoBackground`, logging/socket-path helpers.
- **Dependencies:** `virenum.h`.
- **Integration role:** Common header for daemon entrypoints and startup/error reporting.
- **Risks:** `VIR_ENUM_IMPL` in a header requires careful include discipline to avoid multiple-definition issues if included in many translation units.
- **Study notes:** Error enum text is user-facing in daemon startup failure paths.

