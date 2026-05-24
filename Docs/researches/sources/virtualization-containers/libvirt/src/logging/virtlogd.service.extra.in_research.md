# Research: sources/virtualization-containers/libvirt/src/logging/virtlogd.service.extra.in

Source group: `group-029614-b6e990e681ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/logging/log_cleaner.c`
- **Purpose:** Periodic GC for obsolete `virtlogd` log chains under `log_root` (root + one subdir level).
- **Important symbols/config:** `CLEANER_LOG_TIMEOUT_MS` (daily run), `CLEANER_LOG_DEPTH=1`, regex `^(.*)\.log(\.(\d+))?$`, `max_backups`, `max_age_days`, `log_root`.
- **Dependencies:** GLib (`GRegex`, `GHashTable`), libvirt file/dir helpers, `virLogHandler` active file list, rotating-writer paths.
- **Integration role:** Installed by `virLogCleanerInit()` from `virLogHandlerNew()`, runs via event timeout, deletes stale chain `.log` + `.N`.
- **Risks:** GC can affect any matching files under `log_root`; depth is limited (may miss deeper trees); cleanup is filename-pattern driven (not ownership-tracked); active files protected via `MAX_TIME` sentinel only while currently open.
- **Study notes:** Chain model = basename prefix + max rotated index + latest `mtime`; files over `max_backups` are removed immediately during scan.

### `sources/virtualization-containers/libvirt/src/logging/log_cleaner.h`
- **Purpose:** Public cleaner lifecycle API.
- **Important symbols/config:** `virLogCleanerInit()`, `virLogCleanerShutdown()`.
- **Dependencies:** `virLogHandler`.
- **Integration role:** Called by handler ctor/dispose.
- **Risks:** Minimal; correctness depends on handler lifetime discipline.
- **Study notes:** No tunables here; all policy comes from daemon config.

### `sources/virtualization-containers/libvirt/src/logging/log_daemon.c`
- **Purpose:** `virtlogd` main daemon: config/load, socket services, RPC program registration, lifecycle, exec-restart.
- **Important symbols/config:** global `logDaemon`, `execRestart`, CLI `-d/-f/-p/-t/-v`, signals (`SIGINT/SIGQUIT/SIGTERM` quit, `SIGUSR1` re-exec), state file `virtlogd-restart-exec.json`.
- **Dependencies:** `virNetDaemon`/`virNetServer`, `virLogHandler`, admin RPC dispatch, pidfile helpers, systemd activation, JSON restart state.
- **Integration role:** Host process for logging RPC (`virtlogd` socket) plus admin socket; wires handler and dispatch programs.
- **Risks:** Restart state compatibility/malformed JSON paths are critical; privileged vs unprivileged client UID checks are strict; service manager signal expectations must match handlers.
- **Study notes:** Re-exec carries daemon+handler state with a “magic” PID token; non-privileged mode restricts clients to same EUID.

### `sources/virtualization-containers/libvirt/src/logging/log_daemon.h`
- **Purpose:** Daemon/client private type declarations shared in logging subsystem.
- **Important symbols/config:** `virLogDaemon`, `virLogDaemonClient{ lock, clientPid }`, `extern virLogDaemon *logDaemon`, `virLogDaemonGetHandler()`.
- **Dependencies:** `log_handler.h`, GLib mutex.
- **Integration role:** Dispatch code uses global `logDaemon` to reach handler.
- **Risks:** Global singleton coupling.
- **Study notes:** Client context currently only tracks PID (plus lock).

### `sources/virtualization-containers/libvirt/src/logging/log_daemon_config.c`
- **Purpose:** Build/load `virtlogd` config model.
- **Important symbols/config:** defaults (`max_clients=1024`, `admin_max_clients=5000`, `max_size=2MiB`, `max_backups=3`, `max_age_days=0`), `DEFAULT_LOG_ROOT`.
- **Dependencies:** `virConf` parser, config path helpers, user/system config dir helpers.
- **Integration role:** Consumed early in daemon startup, then passed into `virLogHandler`.
- **Risks:** Missing file handling only when `allow_missing=true`; invalid values fail startup.
- **Study notes:** `log_root` default is applied post-parse if absent.

### `sources/virtualization-containers/libvirt/src/logging/log_daemon_config.h`
- **Purpose:** Config struct/API declaration.
- **Important symbols/config:** `virLogDaemonConfig` fields for logging outputs/filters and log file retention/rotation.
- **Dependencies:** `internal.h`.
- **Integration role:** Shared contract between daemon main and handler/cleaner.
- **Risks:** Size-typed fields (`size_t`) depend on parser validation.
- **Study notes:** `max_age_days` is retention trigger for cleaner.

### `sources/virtualization-containers/libvirt/src/logging/log_daemon_dispatch.c`
- **Purpose:** Server-side RPC method implementations for log-manager protocol.
- **Important symbols/config:** Dispatchers for `OPEN_LOG_FILE`, `GET_LOG_FILE_POSITION`, `READ_LOG_FILE`, `APPEND_LOG_FILE`.
- **Dependencies:** `virNetServer` RPC plumbing, `log_handler` APIs, protocol structs, FD passing (`virNetMessageAddFD`).
- **Integration role:** Bridges wire protocol to in-process handler logic.
- **Risks:** `READ_LOG_FILE` bounded by protocol max (good); failures serialized via `virNetMessageSaveError`.
- **Study notes:** `OPEN_LOG_FILE` returns one FD + initial inode/offset cursor.

### `sources/virtualization-containers/libvirt/src/logging/log_daemon_dispatch.h`
- **Purpose:** Exposes generated RPC proc table symbols.
- **Important symbols/config:** `virLogManagerProtocolProcs[]`, `virLogManagerProtocolNProcs`.
- **Dependencies:** `virnetserverprogram.h`.
- **Integration role:** Used when registering RPC program in daemon `main`.
- **Risks:** Depends on generated stub/header consistency.
- **Study notes:** No logic; interface glue.

### `sources/virtualization-containers/libvirt/src/logging/log_handler.c`
- **Purpose:** Core log-file lifecycle: open, append, read, position, rotate, event-driven pipe ingestion, restart state.
- **Important symbols/config:** `virLogHandler`, `virLogHandlerLogFile`, `DEFAULT_MODE 0600`, event callback `virLogHandlerDomainLogFileEvent`, `virLogHandlerPreExecRestart`.
- **Dependencies:** rotating file reader/writer, libvirt event loop, object locking, UUID helpers, cleaner module.
- **Integration role:** Central backend used by daemon RPC dispatch.
- **Risks:** File path trust is delegated to callers/policy; append path can create transient writer for unopened files; pipe/watch failure closes tracked file and drops inhibition.
- **Study notes:** Uses shutdown inhibition while files are active; restart path serializes open file metadata + inherited pipe FDs.

### `sources/virtualization-containers/libvirt/src/logging/log_handler.h`
- **Purpose:** Handler types and API surface.
- **Important symbols/config:** APIs for open/get-position/read/append + restart restore/save; `cleanup_log_timer`; callback type `virLogHandlerShutdownInhibitor`.
- **Dependencies:** JSON, rotating file APIs, config struct, lockable object base.
- **Integration role:** Contract used by daemon and dispatch layers.
- **Risks:** Caller must respect flags constraints (`virCheckFlags(0, ...)` in impl).
- **Study notes:** Tracks active file set in-memory (`files[]`, `nfiles`).

### `sources/virtualization-containers/libvirt/src/logging/log_manager.c`
- **Purpose:** Client-side RPC wrapper for talking to `virtlogd`.
- **Important symbols/config:** `virLogManager{client,program,serial}`, socket path resolution, RPC calls mirroring server procedures.
- **Dependencies:** `virNetClient`, protocol XDR-generated types, runtime dir/resource lookup.
- **Integration role:** Used by other libvirt components to open/read/append domain logs through daemon.
- **Risks:** FD cardinality strictness in open-call (expects exactly one); connection failure paths must free both client/program.
- **Study notes:** Non-privileged mode can supply daemon binary path hint (`virFileFindResourceFull`) for auto-spawn scenarios.

### `sources/virtualization-containers/libvirt/src/logging/log_manager.h`
- **Purpose:** Public client API declarations.
- **Important symbols/config:** ctor/dtor + domain log operations; autoptr cleanup macro.
- **Dependencies:** `internal.h`.
- **Integration role:** External call surface for log-manager consumers.
- **Risks:** Returned `char *`/FD ownership is on caller.
- **Study notes:** API parallels server dispatch one-to-one.

### `sources/virtualization-containers/libvirt/src/logging/log_protocol.x`
- **Purpose:** RPC protocol schema for log-manager program.
- **Important symbols/config:** `VIR_LOG_MANAGER_PROTOCOL_STRING_MAX=4194304`, program ID `0x87539319`, version `1`, 4 procedures.
- **Dependencies:** XDR toolchain (`rpcgen`/libvirt generator).
- **Integration role:** Source of generated C headers/sources and daemon dispatch stubs.
- **Risks:** Protocol changes require synchronized regen and client/server compatibility.
- **Study notes:** Message bounds are explicit to prevent unbounded allocations.

### `sources/virtualization-containers/libvirt/src/logging/meson.build`
- **Purpose:** Build graph for logging client lib, protocol generation, daemon, config/lens/system units.
- **Important symbols/config:** `log_protocol_generated`, conditional `WITH_REMOTE` and `WITH_LIBVIRTD`, custom targets (`rpcgen`, `gendispatch`), daemon unit packaging.
- **Dependencies:** Meson options/features, rpc/xdr deps.
- **Integration role:** Controls whether logging client symbols go into libvirt and whether `virtlogd` daemon is built/installed.
- **Risks:** Feature-flag combos can hide symbols/build artifacts if misconfigured.
- **Study notes:** `log_dep` exports generated protocol header dependency.

### `sources/virtualization-containers/libvirt/src/logging/test_virtlogd.aug.in`
- **Purpose:** Augeas lens test fixture for `virtlogd.conf`.
- **Important symbols/config:** Expected parsed keys include `max_age_days` and `log_root`.
- **Dependencies:** `Virtlogd.lns`.
- **Integration role:** Regression check for config parser lens behavior.
- **Risks:** Test values (e.g., `admin_max_clients=5`) are fixture-specific, not runtime defaults.
- **Study notes:** Confirms scalar string/integer parsing only for shown keys.

### `sources/virtualization-containers/libvirt/src/logging/virtlogd-admin.socket.in`
- **Purpose:** systemd admin socket unit template.
- **Important symbols/config:** `ListenStream=@runstatedir@/libvirt/virtlogd-admin-sock`, `SocketMode=0600`, `BindsTo=virtlogd.socket`.
- **Dependencies:** systemd socket activation.
- **Integration role:** Exposes admin RPC endpoint.
- **Risks:** Tight coupling to main socket lifecycle via `BindsTo`.
- **Study notes:** Installs with `WantedBy=sockets.target`.

### `sources/virtualization-containers/libvirt/src/logging/virtlogd.aug`
- **Purpose:** Augeas lens defining grammar for `/etc/libvirt/virtlogd.conf`.
- **Important symbols/config:** entries for `log_level`, `log_filters`, `log_outputs`, `max_clients`, `admin_max_clients`, `max_size`, `max_backups`, `max_age_days`, `log_root`.
- **Dependencies:** Augeas `Util.stdexcl`.
- **Integration role:** Enables structured config editing/validation tooling.
- **Risks:** Grammar restricts booleans/ints/quoted strings as defined; unsupported syntax won’t parse.
- **Study notes:** Entry order mirrors example config for predictability.

### `sources/virtualization-containers/libvirt/src/logging/virtlogd.conf`
- **Purpose:** Reference/default config with operational guidance and safety warnings.
- **Important symbols/config:** log verbosity/filter/output, client limits, rotation (`max_size`, `max_backups`), retention (`max_age_days`), GC scope (`log_root`).
- **Dependencies:** Consumed by `virLogDaemonConfigLoadFile`.
- **Integration role:** Admin-facing tuning surface.
- **Risks:** Explicit warning: enabling `max_age_days` may GC all matching files under `log_root`, not only daemon-owned.
- **Study notes:** Journald output constrains effective `log_level` in practice per comments.

### `sources/virtualization-containers/libvirt/src/logging/virtlogd.init.in`
- **Purpose:** OpenRC service script template.
- **Important symbols/config:** command `@sbindir@/virtlogd`, custom opts env, `reload()` sends `HUP`.
- **Dependencies:** OpenRC `supervise-daemon`.
- **Integration role:** Non-systemd service management path.
- **Risks:** Reload signal (`HUP`) differs from daemon’s re-exec signal handler (`SIGUSR1` in C source), so reload semantics need platform-specific confirmation.
- **Study notes:** Declares `keyword -shutdown`; starts after NFS mounts.

### `sources/virtualization-containers/libvirt/src/logging/virtlogd.service.extra.in`
- **Purpose:** Placeholder for merged systemd unit fragments.
- **Important symbols/config:** Comment-only.
- **Dependencies:** Meson merge pipeline.
- **Integration role:** Extension hook.
- **Risks:** None in current content.
- **Study notes:** Behavior defined elsewhere.

### `sources/virtualization-containers/libvirt/src/logging/virtlogd.service.in`
- **Purpose:** systemd service unit template for `virtlogd`.
- **Important symbols/config:** socket-bound activation, `ExecReload=/bin/kill -USR1 $MAINPID`, extensive hardening (`ProtectSystem`, `Restrict*`, capability bounding), `UMask=077`.
- **Dependencies:** systemd, environment file `@initconfdir@/virtlogd`.
- **Integration role:** Primary production service definition.
- **Risks:** Hardening choices intentionally leave DAC override unrestricted (commented rationale); policy tuning can affect uncommon logging paths.
- **Study notes:** Reload path aligns with daemon re-exec signal (`USR1`).

### `sources/virtualization-containers/libvirt/src/logging/virtlogd.socket.extra.in`
- **Purpose:** Placeholder for merged socket-unit fragments.
- **Important symbols/config:** Comment-only.
- **Dependencies:** Meson/systemd unit composition.
- **Integration role:** Extension hook.
- **Risks:** None in current content.
- **Study notes:** No runtime effect alone.

### `sources/virtualization-containers/libvirt/src/logging/virtlogd.socket.in`
- **Purpose:** systemd main socket unit template for logging RPC.
- **Important symbols/config:** `ListenStream=@runstatedir@/libvirt/virtlogd-sock`, `SocketMode=0600`, `Also=virtlogd-admin.socket`.
- **Dependencies:** systemd socket activation and matching service unit.
- **Integration role:** Main client entrypoint to daemon.
- **Risks:** Permissions are root-owner default; access model depends on runtime ownership/SELinux policy.
- **Study notes:** `RemoveOnStop=yes` cleans stale socket file.

