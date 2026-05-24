# Research: sources/base-system/systemd/src/storagetm/storagetm.c

Source group: `group-008836-c15ff7daf41f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/storagetm/meson.build`

**Purpose**
- Registers the `systemd-storagetm` executable in systemd’s build graph.

**Important symbols/configuration**
- `executables += [ libexec_template + { ... } ]`: standard systemd Meson pattern to define a libexec-style binary.
- `'name': 'systemd-storagetm'`
- `'conditions': [ 'ENABLE_STORAGETM' ]`: compile/install is feature-gated.
- `'sources': files('storagetm.c')`: single translation unit.

**Dependencies**
- Depends on Meson variables/macros defined elsewhere (`executables`, `libexec_template`, feature condition handling).

**Integration role**
- Build-time integration point that enables/disables the whole storagetm feature path.

**Risks**
- If `ENABLE_STORAGETM` is off, runtime/unit expectations for `systemd-storagetm` will fail due to missing binary.
- Minimal local complexity; most behavior risk is in `storagetm.c`.

**Study notes**
- Trace where `ENABLE_STORAGETM` is set (Meson options/defaults, distro config).
- Check corresponding unit files for conditional installation/activation alignment.

---

## `sources/base-system/systemd/src/storagetm/storagetm.c`

**Purpose**
- Implements `systemd-storagetm`: exposes block devices or regular files as NVMe-over-TCP targets via Linux configfs (`/sys/kernel/config/nvmet`), with optional dynamic device tracking (`--all`) and status reporting.

**Important symbols/configuration**
- CLI/state:
- `arg_devices`, `arg_nqn`, `arg_all`
- Options: `--nqn`, `--all/-a`, `--list-devices`, standard `--help/--version`
- Default NQN is machine-app-specific (`sd_id128_get_machine_app_specific`) and prefixed `nqn.2023-10.io.systemd:storagetm...`.
- Core structs:
- `NvmeSubsystem`: tracks configfs subsystem dir/fds + backing device info.
- `NvmePort`: tracks configfs port dir/fds + family + chosen TCP port.
- `Context`: active subsystems hashmap + IPv4/IPv6 ports + refresh scheduling.
- Metadata env overrides:
- `SYSTEMD_NVME_MODEL`, `SYSTEMD_NVME_FIRMWARE`, `SYSTEMD_NVME_SERIAL`, `SYSTEMD_NVME_UUID`
- Configfs writes:
- Subsystem: `attr_allow_any_host`, `attr_model`, `attr_firmware`, `attr_serial`
- Namespace: `device_uuid`, `device_path`, `enable`
- Port: `addr_adrfam`, `addr_trtype=tcp`, `addr_trsvcid`, `addr_traddr`

**Dependencies**
- Heavy use of libsystemd internals/utilities:
- event loop (`sd-event`), netlink (`sd-netlink`), udev device monitor/enumerator (`sd_device_*`)
- filesystem/path helpers, hashmaps, ID128, siphash, random, local address discovery, plymouth messaging.
- Kernel/runtime dependencies:
- configfs mounted at `/sys/kernel/config`
- nvmet configfs hierarchy (`subsystems`, `ports`)
- privileges sufficient to create/remove configfs entries and open target devices RW.

**Integration role**
- Runtime agent that:
1. Validates args + mount prerequisites.
2. Creates NVMe subsystems for initial devices.
3. Creates deterministic-ish listening ports per family (hashed start port, randomized retries).
4. Links subsystems to ports.
5. Optionally monitors block device add/remove when `--all`.
6. Monitors address changes (RTM_NEWADDR/RTM_DELADDR) and refreshes user-facing connect instructions.
7. Sends readiness/status via `notify_start(...)` and optional Plymouth hints.

**Risks**
- Security exposure:
- `attr_allow_any_host=1` allows broad initiator access; no host ACL enforcement here.
- Root-disk safety logic:
- `--all` excludes root-backed disk by default, but `--all` twice (`arg_all >= 2`) disables this safety check.
- Operational fragility:
- Requires mounted configfs and functioning nvmet support; failures are mostly hard-stop at setup time.
- Cleanup/partial failure:
- Code has explicit destroy/unlink paths, but configfs mutations across multiple steps can still leave transient partial state if interrupted externally.
- Port collision behavior:
- Bounded retry loop (16 randomized retries) may fail under contention.
- Device locking:
- Uses BSD lock on backing fd; interoperability with other lock users may vary by workload.

**Study notes**
- Follow call chain: `run()` -> `nvme_subsystem_add()` / `nvme_port_add()` / link functions -> event loop handlers.
- Verify how service units set `ENABLE_STORAGETM`-adjacent runtime conditions and privileges.
- Cross-check root-device exclusion assumptions for LVM/MD/dm-crypt stacking (`device_track_back` + originating/whole-disk logic).
- Validate expected client UX from logged commands (`nvme connect` / `connect-all`) and Plymouth messaging in boot-time scenarios.

