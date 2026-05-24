# Research: sources/base-system/systemd/src/nspawn/fuzz-nspawn-settings.options

Source group: `group-008752-2a0183fa7982`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/nspawn/fuzz-nspawn-oci.c`
- **Purpose:** libFuzzer entrypoint for OCI config parsing (`oci_load`).
- **Important symbols/config:** `LLVMFuzzerTestOneInput`, size guard `outside_size_range(..., 65536)`, `data_to_file`, `_cleanup_(settings_freep)`.
- **Dependencies:** `fuzz.h`, `fd-util.h`, `nspawn-oci.h`.
- **Integration role:** Exercises OCI parser robustness with arbitrary input; logs via `fuzz_setup_logging()`.
- **Risks:** Only validates parse-time behavior; semantic post-parse paths may remain under-tested.
- **Study notes:** Pairs with `.options` max length; good place to extend corpus for OCI edge cases.

### FILE: `sources/base-system/systemd/src/nspawn/fuzz-nspawn-oci.options`
- **Purpose:** libFuzzer runtime config.
- **Important symbols/config:** `max_len = 65536`.
- **Integration role:** Keeps fuzz input bounded to match C harness size gate.
- **Risks:** Large enough for complex JSON, but still may miss very large-structure behavior.

### FILE: `sources/base-system/systemd/src/nspawn/fuzz-nspawn-settings.c`
- **Purpose:** libFuzzer harness for native nspawn settings parser (`settings_load`).
- **Important symbols/config:** Same structure as OCI fuzzer; 64KiB size cap.
- **Dependencies:** `fuzz.h`, `fd-util.h`, `nspawn-settings.h`.
- **Integration role:** Hardens `.nspawn`/settings parsing against malformed input.
- **Risks:** Parse-only invocation; downstream execution logic not covered.

### FILE: `sources/base-system/systemd/src/nspawn/fuzz-nspawn-settings.options`
- **Purpose:** Fuzzer options for settings harness.
- **Important symbols/config:** `max_len = 65536`.
- **Integration role:** Aligned with harness input range check.

### FILE: `sources/base-system/systemd/src/nspawn/meson.build`
- **Purpose:** Build wiring for `systemd-nspawn`, tests, and fuzz targets.
- **Important symbols/config:** `ENABLE_NSPAWN` gate; `nspawn_sources`, `nspawn_extract_sources`, gperf generation (`nspawn-gperf.c`), executable/test/fuzz templates.
- **Dependencies:** `libmount`, `libseccomp`, `libselinux` cflags; Meson templates from top-level.
- **Integration role:** Defines compilation units and ensures parser table generation is included in both binary and extracted sources.
- **Risks:** Mis-sync between source lists and actual features can silently drop functionality from test/fuzz coverage.
- **Study notes:** `extract` set is crucial for code reused across unit/fuzz targets.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-bind-user.c`
- **Purpose:** Materialize host user/group identity data into container-visible `/run/host/userdb` and related paths.
- **Important symbols/config:** `bind_user_setup`, `write_and_symlink`, `write_membership`; privileged vs stripped record cloning via `USER_RECORD_*` flags.
- **Dependencies:** `user-record`, `group-record`, JSON formatting, namespace-aware chown/mkdir helpers.
- **Integration role:** Supports `BindUser` behavior by exposing userdb metadata safely with split privileged/non-privileged JSON.
- **Risks:** Symlink/path handling and ownership transitions are security-sensitive; partial writes could leave inconsistent userdb state.
- **Study notes:** Flow is explicit 4-phase per identity pair: group shadow, group public, user shadow, user public, then membership stubs.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-bind-user.h`
- **Purpose:** Public API for bind-user setup.
- **Important symbols/config:** `int bind_user_setup(const MachineBindUserContext *c, const char *root);`
- **Integration role:** Called by nspawn setup path when bind-user data exists.
- **Risks:** Minimal; contract clarity depends on `MachineBindUserContext` semantics in shared headers.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-cgroup.c`
- **Purpose:** Cgroup setup/mount operations for container lifecycle.
- **Important symbols/config:** `create_subcgroup`, `mount_cgroups`, `bind_mount_cgroup_hierarchy`, helper `chown_cgroup_path`.
- **Dependencies:** cgroup helpers (`cg_*`), namespace resource handling (`nsresource_add_cgroup`), mount utilities.
- **Integration role:** Creates payload/supervisor cgroup structure, delegates controllers, and sets container-visible cgroup FS behavior.
- **Risks:** UID-shift ownership and managed-userns branching are correctness-critical; wrong mount validation could expose incompatible hierarchy.
- **Study notes:** Distinguishes managed userns flow (fd-based attach + nsresource) from classic chown-based delegation.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-cgroup.h`
- **Purpose:** Interface for cgroup setup helpers.
- **Important symbols/config:** Declarations for `create_subcgroup`, `mount_cgroups`, `bind_mount_cgroup_hierarchy`.
- **Integration role:** Consumed by nspawn orchestration code.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-expose-ports.c`
- **Purpose:** Parse and maintain container port exposure via nftables DNAT updates.
- **Important symbols/config:** `ExposePort` parsing (`tcp:/udp:` and host:container forms), `expose_port_execute/flush`, rtnetlink fd handoff (`send_one_fd`/`receive_one_fd`).
- **Dependencies:** `sd-netlink`, firewall util (`fw_nftables_add_local_dnat`), local address enumeration.
- **Integration role:** Reacts to container address changes and updates host firewall rules accordingly.
- **Risks:** Rule drift on repeated address churn; assumes first suitable local address for exposure.
- **Study notes:** Uses event-driven RTM_NEWADDR/DELADDR subscription to keep NAT mapping current.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-expose-ports.h`
- **Purpose:** Port exposure data structure and API.
- **Important symbols/config:** `ExposePort` linked-list type; parse/watch/send/execute/flush declarations.
- **Integration role:** Shared between parser/config handling and runtime networking path.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-gperf.gperf`
- **Purpose:** Declarative mapping of `.nspawn` config keys to parser callbacks and `Settings` offsets.
- **Important symbols/config:** `section.lvalue -> config_parse_*`, generated hash/lookup names (`nspawn_gperf_hash`, `nspawn_gperf_lookup`).
- **Dependencies:** `conf-parser.h`, `nspawn-settings.h`, gperf codegen.
- **Integration role:** Core config ingestion table for native nspawn settings.
- **Risks:** Offset/parser mismatch can silently corrupt config behavior; table edits require regen via build.
- **Study notes:** Covers `Exec`, `Files`, `Network`; useful index for supported configuration surface.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-mount.c`
- **Purpose:** Major mount orchestration engine for nspawn: built-in API FS mounts, custom mounts, volatile modes, pivot-root helpers.
- **Important symbols/config:** `CustomMount` lifecycle, parsers (`bind/tmpfs/overlay/inaccessible`), `mount_all`, `mount_custom`, `setup_volatile_*`, `setup_pivot_root`.
- **Dependencies:** extensive path/chase/mount/namespace helpers; SELinux option patching; idmapped mount utilities.
- **Integration role:** Implements container filesystem topology and hardening semantics across outer/inner child phases.
- **Risks:** High complexity and privilege-sensitive operations (idmapped binds, overlay options, remount flags) make regression risk significant.
- **Study notes:** `MountSettingsMask` gating controls when entries run; static `mount_table` is key to startup mount order and security posture.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-mount.h`
- **Purpose:** Mount subsystem API and type definitions.
- **Important symbols/config:** `MountSettingsMask`, `CustomMountType`, `CustomMount`, parse/mount/volatile/pivot/public helper declarations.
- **Integration role:** Central contract used by settings parser, OCI translation, and runtime setup.
- **Risks:** Flag combinations are subtle; callers must align phase/context (`MOUNT_IN_USERNS`, root-only filters, etc.).

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-network.c`
- **Purpose:** Networking setup/move/cleanup for veth, bridge, macvlan, ipvlan, and interface migration across namespaces.
- **Important symbols/config:** `setup_veth`, `setup_bridge`, `move_network_interfaces`, `setup_macvlan`, `setup_ipvlan`, parser helpers for interface pairs.
- **Dependencies:** rtnetlink/genetlink (`sd-netlink`), `sd-device`, namespace helpers, udev state checks, lock file for bridge zone operations.
- **Integration role:** Realizes `Network.*` config into kernel links and namespace placement.
- **Risks:** Namespace transitions + rename timing are race-prone; wlan path has complex temporary-netns workaround logic.
- **Study notes:** Includes workaround for altname resolution kernel bug; bridge create/remove guarded by global lock.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-network.h`
- **Purpose:** Public networking API for nspawn runtime.
- **Important symbols/config:** declarations for setup/remove/move plus pair parsers.
- **Integration role:** Called by nspawn main path based on parsed settings/OCI translation.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-oci.c`
- **Purpose:** OCI `config.json` parser translating OCI spec fields into internal `Settings` and transient-unit properties.
- **Important symbols/config:** `oci_load`; large set of `oci_*` dispatch handlers (process/root/mounts/linux/resources/seccomp/hooks/annotations), strict validation + explicit unsupported handling.
- **Dependencies:** `sd-json`, `sd-bus`, cgroup/device/capability/cpuset/rlimit utilities, mount custom types.
- **Integration role:** Bridge from OCI bundle semantics to nspawn-native execution model.
- **Risks:** Spec mismatch handling is complex; many partial-support branches (`EOPNOTSUPP`, silent ignores/warnings) can surprise callers.
- **Study notes:** Notable conversions: cgroup v1 fields to v2 properties, UID/GID mapping constraints, mount exclusion list for API FS, optional libseccomp object construction.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-oci.h`
- **Purpose:** OCI loader API declaration.
- **Important symbols/config:** `int oci_load(FILE *f, const char *bundle, Settings **ret);`
- **Integration role:** Used by CLI/runtime to import OCI bundle config.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-register.c`
- **Purpose:** systemd manager integration for transient scope allocation/termination of containers.
- **Important symbols/config:** `allocate_scope`, `terminate_scope`, property assembly helpers (`append_machine_properties`, controller unique name).
- **Dependencies:** `sd-bus`, unit/bus helpers, `nspawn-mount` for device-node bind allowances.
- **Integration role:** Ensures container process is tracked/delegated in a scope with correct device policy and lifecycle behavior.
- **Risks:** Property compatibility across systemd versions (PIDFD fallback, optional `CoredumpReceive`) requires careful error handling.
- **Study notes:** Explicitly syncs device policy expectations with `systemd-nspawn@.service` comments.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-register.h`
- **Purpose:** Scope registration API.
- **Important symbols/config:** `AllocateScopeFlags` (`ALLOW_PIDFD`), `allocate_scope`, `terminate_scope`.
- **Integration role:** Consumed by nspawn startup/shutdown orchestration.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-seccomp.c`
- **Purpose:** Build and load default seccomp policy for nspawn containers (plus address-family filtering).
- **Important symbols/config:** `setup_seccomp`, internal allow-list construction tied to retained capabilities, secondary filter to block `NETLINK_AUDIT` socket creation.
- **Dependencies:** libseccomp wrappers (`seccomp-util.h`), capability bitmasking, syscall set expansion.
- **Integration role:** Runtime hardening layer when seccomp is available.
- **Risks:** Allow-list maintenance burden; arch-specific syscall set drift can break workloads or weaken policy.
- **Study notes:** Two-pass filter strategy (general allowlist + audit socket denial) and per-arch installation loop are key design points.

### FILE: `sources/base-system/systemd/src/nspawn/nspawn-seccomp.h`
- **Purpose:** Seccomp setup API declaration.
- **Important symbols/config:** `setup_seccomp(...)` signature includes syscall allow/deny and AF restriction inputs.
- **Integration role:** Called from container setup path after capability/network policy decisions.

