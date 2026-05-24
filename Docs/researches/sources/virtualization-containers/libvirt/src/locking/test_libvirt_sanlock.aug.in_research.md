# Research: sources/virtualization-containers/libvirt/src/locking/test_libvirt_sanlock.aug.in

Source group: `group-029613-8f2b92f81e66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/locking/domain_lock.c`
- **Purpose:** Domain-level orchestration layer that maps VM lifecycle/disk/lease events to generic `virLockManager` operations.
- **Important symbols/config:** `virDomainLockManagerNew`, `virDomainLockManagerAddImage`, `virDomainLockManagerAddLease`, lifecycle APIs (`ProcessStart/Pause/Resume/Inquire`, `ImageAttach/Detach`, `LeaseAttach/Detach`); lock flags like `VIR_LOCK_MANAGER_ACQUIRE_RESTRICT` and `...REGISTER_ONLY`.
- **Dependencies:** `lock_manager.h` API, domain structures (`virDomainObj`, `virStorageSource`, `virDomainLeaseDef`), logging macros.
- **Integration role:** Called by higher domain management code to enforce storage/lease locking through whichever plugin backend is loaded.
- **Risks:** Only FILE/BLOCK/DIR disk types are lockable here; missing/incorrect disk metadata can silently skip locking. Correct `onLockFailure` policy propagation is critical.
- **Study notes:** This file is policy-light glue; backend-specific correctness lives in lock drivers.

## `sources/virtualization-containers/libvirt/src/locking/domain_lock.h`
- **Purpose:** Public internal header for domain lock lifecycle APIs.
- **Important symbols/config:** Declares process/image/lease attach/detach and state inquiry functions.
- **Dependencies:** `internal.h`, `lock_manager.h`, domain/storage types.
- **Integration role:** Contract used by VM drivers to invoke locking without backend awareness.
- **Risks:** API shape assumes callers pass fully populated domain/resource objects.
- **Study notes:** Read with `domain_lock.c` and lock manager backend implementations.

## `sources/virtualization-containers/libvirt/src/locking/libvirt_lockd.aug`
- **Purpose:** Augeas lens for `/etc/libvirt/qemu-lockd.conf`.
- **Important symbols/config:** Parses `auto_disk_leases`, `require_lease_for_disks`, `file_lockspace_dir`, `lvm_lockspace_dir`, `scsi_lockspace_dir`.
- **Dependencies:** Augeas primitives (`Util.stdexcl`, `transform`).
- **Integration role:** Enables programmatic config editing/validation tooling.
- **Risks:** Lens only recognizes listed keys; unknown directives won’t map into structured tree.
- **Study notes:** Keep in sync with `lockd.conf` option set.

## `sources/virtualization-containers/libvirt/src/locking/libvirt_sanlock.aug`
- **Purpose:** Augeas lens for sanlock plugin config (`qemu-sanlock.conf`, `libxl-sanlock.conf`).
- **Important symbols/config:** Parses `disk_lease_dir`, `auto_disk_leases`, `host_id`, `require_lease_for_disks`, `ignore_readonly_and_shared_disks`, `io_timeout`, `user`, `group`.
- **Dependencies:** Augeas runtime.
- **Integration role:** Structured config manipulation for sanlock-related per-driver config files.
- **Risks:** Contains key `ignore_readonly_and_shared_disks` that must match actual parser behavior elsewhere.
- **Study notes:** Compare with `sanlock.conf` and `lock_driver_sanlock.c` to detect stale keys.

## `sources/virtualization-containers/libvirt/src/locking/lock_daemon.c`
- **Purpose:** Main implementation of `virtlockd` daemon process, including startup, sockets, signal handling, restart-state save/restore, and client lifecycle cleanup.
- **Important symbols/config:** `virLockDaemon` struct, global `lockDaemon`, `execRestart`, `virLockDaemonNew`, `virLockDaemonClientFree`, `virLockDaemonPre/PostExecRestart`, `main`.
- **Dependencies:** RPC/network stack (`virNetDaemon`, `virNetServer`), hash/JSON/process/file/pid/systemd helpers, admin dispatch, lock protocol.
- **Integration role:** Central lock service for `lockd` backend plugin; mediates lockspace/resource operations and admin control channel.
- **Risks:** Client disconnect path may send `SIGTERM`/`SIGKILL` to owner PID if leases were active; PID identity correctness is safety-critical. Restart-state JSON compatibility path (`server` vs `daemon`) must remain backward-compatible.
- **Study notes:** Follow three flows: cold start, exec-restart restore, client teardown/lease cleanup.

## `sources/virtualization-containers/libvirt/src/locking/lock_daemon.h`
- **Purpose:** Core daemon/client data declarations shared with dispatch layer.
- **Important symbols/config:** `virLockDaemonClient` fields (`restricted`, owner identity, `clientPid`), `virLockDaemonAddLockSpace`, `virLockDaemonFindLockSpace`, global `lockDaemon`.
- **Dependencies:** `virlockspace.h`, GLib mutex.
- **Integration role:** Defines mutable per-connection auth/ownership state used by RPC handlers.
- **Risks:** Global singleton use requires strict locking discipline around shared lockspace map.
- **Study notes:** Key to understanding permission checks in dispatch.

## `sources/virtualization-containers/libvirt/src/locking/lock_daemon_config.c`
- **Purpose:** `virtlockd` config path resolution, defaults, loading/parsing.
- **Important symbols/config:** `virLockDaemonConfigFilePath`, defaults (`max_clients=1024`, `admin_max_clients=5000`), load keys `log_level`, `log_filters`, `log_outputs`, client limits.
- **Dependencies:** `virConf` parser, user config directory helper.
- **Integration role:** Supplies runtime config consumed by `lock_daemon.c`.
- **Risks:** Missing file can be allowed based on `implicit_conf`; malformed values abort startup.
- **Study notes:** Distinct privileged vs unprivileged config location behavior.

## `sources/virtualization-containers/libvirt/src/locking/lock_daemon_config.h`
- **Purpose:** Config struct/API definitions for `virtlockd`.
- **Important symbols/config:** `virLockDaemonConfig` fields for logging and connection limits.
- **Dependencies:** `internal.h`.
- **Integration role:** Shared contract between config loader and daemon main.
- **Risks:** Struct evolution must stay synchronized with parser and docs.
- **Study notes:** Minimal but central to runtime tuning.

## `sources/virtualization-containers/libvirt/src/locking/lock_daemon_dispatch.c`
- **Purpose:** Server-side RPC dispatchers for lock protocol operations.
- **Important symbols/config:** `virLockSpaceProtocolDispatch*` handlers (`Register`, `Restrict`, `AcquireResource`, `ReleaseResource`, `CreateLockSpace`, etc.); per-client mutex and `restricted`/`ownerId` gating.
- **Dependencies:** `lock_protocol` generated types, `lock_daemon` API, `virLockSpace` operations, RPC error marshalling.
- **Integration role:** Enforces protocol semantics and authorization checks before mutating lockspaces/resources.
- **Risks:** Trust boundary is UNIX identity + registration; logic errors here become privilege or fencing bugs.
- **Study notes:** Most handlers follow same pattern: validate flags/state, resolve lockspace, perform operation, save RPC error.

## `sources/virtualization-containers/libvirt/src/locking/lock_daemon_dispatch.h`
- **Purpose:** Declares generated dispatch table symbols.
- **Important symbols/config:** `virLockSpaceProtocolProcs[]`, `virLockSpaceProtocolNProcs`.
- **Dependencies:** `virnetserverprogram.h`.
- **Integration role:** Consumed by daemon `main` when registering protocol program.
- **Risks:** Mismatch with generated stubs/protocol version would break RPC registration.
- **Study notes:** Thin bridge header.

## `sources/virtualization-containers/libvirt/src/locking/lock_driver.h`
- **Purpose:** Backend plugin ABI for lock manager drivers.
- **Important symbols/config:** enums for object/resource/flags, `virLockManagerParam`, ABI version macros, function-pointer table `virLockDriver`.
- **Dependencies:** `internal.h`, `domain_conf.h`.
- **Integration role:** Stable interface implemented by `nop`, `lockd`, `sanlock` modules and consumed by `lock_manager.c`.
- **Risks:** ABI changes require versioning discipline; semantic mismatch in params/flags can cause lock safety failures.
- **Study notes:** Canonical reference for expected behavior of each callback.

## `sources/virtualization-containers/libvirt/src/locking/lock_driver_lockd.c`
- **Purpose:** Lock manager plugin that talks to `virtlockd` over internal RPC.
- **Important symbols/config:** Driver config (`autoDiskLease`, `requireLeaseForDisks`, lockspace dirs), resource mapping logic (LVM UUID, SCSI key, SHA256 hash), connection/register/restrict calls, acquire/release flows.
- **Dependencies:** `virNetClient`, `lock_protocol`, storage identity helpers (`lvs`, SCSI key), crypto hashing, config parser.
- **Integration role:** Client-side backend for domain locking when using lockd architecture.
- **Risks:** Resource name derivation differs by backend/device type; failures in LVM/SCSI probing fall back and may alter lock identity expectations.
- **Study notes:** Critical conversion point from abstract disk/lease resources to lockspace+name RPC tuples.

## `sources/virtualization-containers/libvirt/src/locking/lock_driver_lockd.h`
- **Purpose:** Shared protocol flag definitions for lockd acquire semantics.
- **Important symbols/config:** `VIR_LOCK_SPACE_PROTOCOL_ACQUIRE_RESOURCE_SHARED`, `...AUTOCREATE`.
- **Dependencies:** None beyond consumers.
- **Integration role:** Aligns `.x` protocol and C code flag values.
- **Risks:** Flag drift would corrupt acquire behavior.
- **Study notes:** Tiny but cross-file consistency anchor.

## `sources/virtualization-containers/libvirt/src/locking/lock_driver_nop.c`
- **Purpose:** No-op lock driver implementation for environments without real locking.
- **Important symbols/config:** `virLockDriverNop` callbacks all succeed/return empty state.
- **Dependencies:** lock driver ABI, logging.
- **Integration role:** Fallback/testing backend and explicit “no locking” mode.
- **Risks:** Operationally unsafe for shared storage if used unintentionally.
- **Study notes:** Useful control baseline when comparing backend behavior.

## `sources/virtualization-containers/libvirt/src/locking/lock_driver_nop.h`
- **Purpose:** Exports no-op driver symbol.
- **Important symbols/config:** `extern virLockDriver virLockDriverNop`.
- **Dependencies:** `lock_driver.h`.
- **Integration role:** Used directly in plugin loader for `name == "nop"`.
- **Risks:** None in code; usage risk is policy-level.
- **Study notes:** Minimal declaration header.

## `sources/virtualization-containers/libvirt/src/locking/lock_driver_sanlock.c`
- **Purpose:** Sanlock-backed lock driver implementation with optional auto-disk lease management.
- **Important symbols/config:** `sanlockDriver` settings (`hostID`, `autoDiskLeasePath`, `requireLeaseForDisks`, `io_timeout`, `user/group`), resource creation/acquire/release/inquire paths, killpath registration for lock-failure action.
- **Dependencies:** sanlock libs/APIs, file/ownership ops, crypto MD5 for lease naming, config parser.
- **Integration role:** Alternative backend to lockd RPC, interacting directly with sanlock daemon and lease files.
- **Risks:** Host ID uniqueness and shared storage assumptions are mandatory; incorrect ownership/permissions on lease files can break fencing. Acquire path intentionally leaks FD for process inheritance.
- **Study notes:** Distinguish “registered process” logic, auto lease bootstrap, and lock-failure helper integration.

## `sources/virtualization-containers/libvirt/src/locking/lock_manager.c`
- **Purpose:** Generic lock manager frontend: plugin loading/unloading and callback dispatch.
- **Important symbols/config:** `virLockManagerPluginNew/Unref`, `virLockManagerNew`, `AddResource`, `Acquire/Release/Inquire`, `CHECK_DRIVER`/`CHECK_MANAGER` guards, `dlopen` flow.
- **Dependencies:** dynamic loading (`dlfcn`), filesystem locator, nop driver, logging/error helpers.
- **Integration role:** Decouples domain logic from backend plugin implementation.
- **Risks:** Runtime plugin load failures and symbol mismatches become startup/runtime lock failures; deinit refusal keeps plugin loaded.
- **Study notes:** Read with `lock_driver.h` to understand lifecycle contract.

## `sources/virtualization-containers/libvirt/src/locking/lock_manager.h`
- **Purpose:** Public internal API for lock manager/plugin operations.
- **Important symbols/config:** plugin ref APIs, driver retrieval, manager lifecycle/resource APIs.
- **Dependencies:** `lock_driver.h`.
- **Integration role:** Interface used by domain lock orchestration and potentially driver-specific call sites.
- **Risks:** API misuse (wrong params/flags) surfaces only at backend validation time.
- **Study notes:** Compact map of callable entry points.

## `sources/virtualization-containers/libvirt/src/locking/lock_protocol.x`
- **Purpose:** RPC/XDR protocol schema for lockd client-server communication.
- **Important symbols/config:** owner struct, args structs, program ID `0xEA7BEEF`, version `1`, procedure enum (`REGISTER`, `RESTRICT`, `ACQUIRE_RESOURCE`, etc.), string size cap `65536`.
- **Dependencies:** rpcgen/gendispatch codegen, `lock_driver_lockd.h` flags.
- **Integration role:** Single source of truth for generated client/server protocol code and dispatch stubs.
- **Risks:** Procedure numbering/struct changes are wire-compat sensitive.
- **Study notes:** Pair with generated artifacts and dispatch implementations for end-to-end tracing.

## `sources/virtualization-containers/libvirt/src/locking/lockd.conf`
- **Purpose:** Sample/default config for lockd plugin behavior.
- **Important symbols/config:** `auto_disk_leases`, `require_lease_for_disks`, indirect lockspace directories for file/LVM/SCSI.
- **Dependencies:** Consumed by lockd plugin config loader and Augeas lens.
- **Integration role:** Documents operator-facing behavior choices for resource identity and enforcement strictness.
- **Risks:** Misconfigured shared path locations can reduce cross-host protection.
- **Study notes:** Comments explain when direct fcntl locks are insufficient.

## `sources/virtualization-containers/libvirt/src/locking/meson.build`
- **Purpose:** Build wiring for locking subsystem libraries, modules, daemon, protocol codegen, configs, service/socket units, tests.
- **Important symbols/config:** `lock_protocol` codegen targets, static libs (`virt_lock_driver`, `lockd_impl`), conditional sanlock module/helper, `virtlockd` daemon/unit registration, Augeas tests/config install directories.
- **Dependencies:** Meson features, rpcgen/gendispatch tools, feature flags (`WITH_LIBVIRTD`, `WITH_SANLOCK`, `WITH_QEMU`, `WITH_LIBXL`).
- **Integration role:** Determines which locking components ship/compile in a given build.
- **Risks:** Feature-flag combinations can exclude expected backends or tests; generated protocol artifacts must stay linked consistently.
- **Study notes:** Best file for understanding packaging topology of locking stack.

## `sources/virtualization-containers/libvirt/src/locking/sanlock.conf`
- **Purpose:** Sample/default config for sanlock plugin.
- **Important symbols/config:** `auto_disk_leases`, `disk_lease_dir`, mandatory `host_id` for auto mode, `require_lease_for_disks`, `io_timeout`, `user/group`.
- **Dependencies:** Parsed by `lock_driver_sanlock.c`; lens in `libvirt_sanlock.aug`.
- **Integration role:** Operator-facing tuning for lease file placement and sanlock daemon compatibility.
- **Risks:** Non-unique `host_id` across hosts is hazardous; local-only lease dir limits protection scope.
- **Study notes:** Comments encode operational constraints clearly.

## `sources/virtualization-containers/libvirt/src/locking/sanlock_helper.c`
- **Purpose:** Small helper executable invoked by sanlock killpath to apply lock-failure action (`destroy`/`suspend`) to a domain.
- **Important symbols/config:** `getArgs`, unauthenticated auth callback (`returns -1`), `virConnectOpenAuth`, `virDomainLookupByUUIDString`, action switch.
- **Dependencies:** libvirt client APIs, domain failure-action enum parsing.
- **Integration role:** Bridges sanlock daemon events to domain management actions.
- **Risks:** Limited supported actions; failures to connect/lookup leave lock-failure remediation incomplete.
- **Study notes:** Security model intentionally avoids interactive credentials.

## `sources/virtualization-containers/libvirt/src/locking/test_libvirt_lockd.aug.in`
- **Purpose:** Augeas lens test fixture for lockd config.
- **Important symbols/config:** Expected parse tree for five lockd keys.
- **Dependencies:** `Libvirt_lockd` lens.
- **Integration role:** Guards parser correctness during build/tests.
- **Risks:** Must track config key changes or tests become stale.
- **Study notes:** Good quick spec for accepted keys and value forms.

## `sources/virtualization-containers/libvirt/src/locking/test_libvirt_sanlock.aug.in`
- **Purpose:** Augeas lens test fixture for sanlock config.
- **Important symbols/config:** Expected parse tree for auto lease, host id, timeout, user/group, etc.
- **Dependencies:** `Libvirt_sanlock` lens.
- **Integration role:** Prevents regressions in sanlock config parsing.
- **Risks:** Drift if parser accepts extra keys not represented here.
- **Study notes:** Confirms expected quoting/integer handling patterns.

## `sources/virtualization-containers/libvirt/src/locking/test_virtlockd.aug.in`
- **Purpose:** Augeas lens test fixture for `virtlockd.conf`.
- **Important symbols/config:** Parses `log_level`, `log_filters`, `log_outputs`, `max_clients`, `admin_max_clients`.
- **Dependencies:** `Virtlockd` lens.
- **Integration role:** Verifies daemon config lens behavior against canonical sample.
- **Risks:** Example `admin_max_clients` value differs from runtime default in C code (5 vs 5000), so tests validate parsing not runtime defaults.
- **Study notes:** Useful reminder to separate sample config from hardcoded defaults.

## `sources/virtualization-containers/libvirt/src/locking/virtlockd-admin.socket.in`
- **Purpose:** systemd socket unit template for admin channel.
- **Important symbols/config:** `ListenStream=@runstatedir@/libvirt/virtlockd-admin-sock`, `SocketMode=0600`, `BindsTo=virtlockd.socket`.
- **Dependencies:** systemd unit generation in Meson.
- **Integration role:** Activates admin RPC socket tied to main daemon socket lifecycle.
- **Risks:** Admin socket permissions/network namespace policy directly affect manageability and exposure.
- **Study notes:** Designed to co-install/enable with main socket.

## `sources/virtualization-containers/libvirt/src/locking/virtlockd.aug`
- **Purpose:** Augeas lens for `/etc/libvirt/virtlockd.conf`.
- **Important symbols/config:** Parses logging/client-limit keys; supports scalar strings/ints and array parsing helpers (though current entries use scalar fields).
- **Dependencies:** Augeas.
- **Integration role:** Structured editing/validation of daemon config.
- **Risks:** Lens entry list is narrow and must be kept synchronized with config parser options.
- **Study notes:** Contains generic array machinery not currently used by defined entries.

## `sources/virtualization-containers/libvirt/src/locking/virtlockd.conf`
- **Purpose:** Reference daemon config with detailed logging and connection-limit guidance.
- **Important symbols/config:** `log_level`, `log_filters`, `log_outputs`, `max_clients`, `admin_max_clients`.
- **Dependencies:** Parsed by `lock_daemon_config.c`; mapped by `virtlockd.aug`.
- **Integration role:** Operator documentation and default file installed by build.
- **Risks:** Comment warns high verbosity can trigger journald rate limiting and practical log overload.
- **Study notes:** Provides recommended debug filter pattern for locking-focused troubleshooting.

## `sources/virtualization-containers/libvirt/src/locking/virtlockd.init.in`
- **Purpose:** OpenRC init script template for `virtlockd`.
- **Important symbols/config:** `command=@sbindir@/virtlockd`, `supervise-daemon`, `reload()` sends signal (`HUP` here), dependency ordering after NFS mounts.
- **Dependencies:** OpenRC runtime.
- **Integration role:** Non-systemd service management path.
- **Risks:** Reload signal in script should match daemon’s implemented re-exec signal behavior; mismatch would reduce reload reliability.
- **Study notes:** Check generated script vs daemon signal handlers during distro integration.

## `sources/virtualization-containers/libvirt/src/locking/virtlockd.service.extra.in`
- **Purpose:** Placeholder for merged extra systemd service fragments.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** Meson merge pipeline.
- **Integration role:** Extension point for packaging-specific unit settings.
- **Risks:** None directly.
- **Study notes:** Behavior depends on external merge inputs.

## `sources/virtualization-containers/libvirt/src/locking/virtlockd.service.in`
- **Purpose:** systemd service unit template for daemon lifecycle.
- **Important symbols/config:** `Type=notify`, `ExecStart`, `ExecReload=/bin/kill -USR1 $MAINPID`, binds/wants socket units.
- **Dependencies:** systemd, generated paths/env file.
- **Integration role:** Primary service definition for socket-activated daemon.
- **Risks:** Reload path relies on daemon `SIGUSR1` exec-restart implementation.
- **Study notes:** Unit topology expects socket units to exist and be enabled.

## `sources/virtualization-containers/libvirt/src/locking/virtlockd.socket.extra.in`
- **Purpose:** Placeholder extra fragment for main socket unit.
- **Important symbols/config:** Comment-only.
- **Dependencies:** Meson unit merge.
- **Integration role:** Packaging extension hook.
- **Risks:** None directly.
- **Study notes:** No runtime effect alone.

## `sources/virtualization-containers/libvirt/src/locking/virtlockd.socket.in`
- **Purpose:** systemd socket unit template for main lock daemon endpoint.
- **Important symbols/config:** `ListenStream=@runstatedir@/libvirt/virtlockd-sock`, `SocketMode=0600`, `RemoveOnStop=yes`.
- **Dependencies:** systemd socket activation.
- **Integration role:** Entry point for clients (`lock_driver_lockd`) to reach daemon.
- **Risks:** Socket mode and lifecycle options control local access and stale-socket behavior.
- **Study notes:** Paired with admin socket and service units in Meson declarations.

