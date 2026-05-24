# Research: sources/base-system/systemd/src/timesync/org.freedesktop.timesync1.service

Source group: `group-008862-470a3b1c919c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/timesync/80-systemd-timesync.list`
- **Purpose:** Declares `systemd-timesyncd.service` as an NTP-capable service in the installed NTP service list.
- **Important config/symbols:** Single entry: `systemd-timesyncd.service`.
- **Dependencies:** Consumed by system components that enumerate NTP providers (per timedated-related flow).
- **Integration role:** Packaging/registration glue so higher-level tooling can discover timesyncd.
- **Risks:** If missing/wrong, service discovery and NTP provider selection UX can break.
- **Study notes:** Tiny but operationally important metadata file.

### FILE: `sources/base-system/systemd/src/timesync/meson.build`
- **Purpose:** Build/install recipe for timesyncd binaries, tests, generated config parser, and D-Bus/polkit policy artifacts.
- **Important config/symbols:** `ENABLE_TIMESYNCD`, `link-timesyncd-shared`, `timesyncd_gperf_c`, targets `systemd-timesyncd`, `systemd-time-wait-sync`, `test-timesync`.
- **Dependencies:** Meson, gperf, jinja2 generator, `libm`, systemd shared/static libs, D-Bus/polkit install dirs.
- **Integration role:** Defines compile graph and install footprint for daemon + helper + policy/config files.
- **Risks:** Option mismatches can silently skip build (`subdir_done()`), or alter link mode behavior.
- **Study notes:** Generated `timesyncd-gperf.c` is central to config parsing.

### FILE: `sources/base-system/systemd/src/timesync/org.freedesktop.timesync1.conf`
- **Purpose:** System bus policy for `org.freedesktop.timesync1`.
- **Important config/symbols:**  
  - `systemd-timesync` user may own/send/receive on the name.  
  - Default context denies generic sends, then explicitly allows introspection/peer/properties `Get`/`GetAll` and `SetRuntimeNTPServers`.
- **Dependencies:** D-Bus daemon policy loader.
- **Integration role:** First-layer access control before method-level authorization.
- **Risks:** Over-broad allow rules expose control surface; over-restrictive rules break clients.
- **Study notes:** Write operation exposure is intentionally narrow (single method).

### FILE: `sources/base-system/systemd/src/timesync/org.freedesktop.timesync1.policy`
- **Purpose:** Polkit action definition for changing runtime NTP servers.
- **Important config/symbols:** Action `org.freedesktop.timesync1.set-runtime-servers`; defaults require admin auth (`auth_admin`, active `auth_admin_keep`); owner annotation `unix-user:systemd-timesync`.
- **Dependencies:** polkitd + bus-polkit integration in daemon code.
- **Integration role:** Second-layer authorization invoked asynchronously from D-Bus method handler.
- **Risks:** Policy too permissive enables unauthorized time source changes.
- **Study notes:** Complements D-Bus policy; both are required for secure control.

### FILE: `sources/base-system/systemd/src/timesync/org.freedesktop.timesync1.service`
- **Purpose:** D-Bus service activation descriptor mapping bus name to systemd unit.
- **Important config/symbols:** `Name=org.freedesktop.timesync1`, `Exec=/bin/false`, `SystemdService=dbus-org.freedesktop.timesync1.service`.
- **Dependencies:** D-Bus system service activation + systemd unit aliasing.
- **Integration role:** Delegates activation to systemd instead of direct D-Bus exec.
- **Risks:** Misconfiguration can cause activation failures or confusing startup paths.
- **Study notes:** `Exec=/bin/false` is intentional because systemd handles actual start.

### FILE: `sources/base-system/systemd/src/timesync/test-timesync.c`
- **Purpose:** Unit tests for server-string parsing helpers.
- **Important config/symbols:** `manager_parse_server_string`, `manager_parse_fallback_string`, `SERVER_*` types, `NTP_SERVERS`.
- **Dependencies:** test harness (`tests.h`) and core parser/manager/server modules.
- **Integration role:** Verifies parser accepts mixed-valid/invalid tokens and fallback behavior toggles `fallback_set`.
- **Risks:** Limited scope; does not deeply validate runtime networking/sync logic.
- **Study notes:** Useful entry for understanding intended parser tolerance (invalid entries ignored, parse still succeeds).

### FILE: `sources/base-system/systemd/src/timesync/timesyncd-bus.c`
- **Purpose:** D-Bus API implementation for timesync manager state and runtime server control.
- **Important config/symbols:**  
  - Properties: `LinkNTPServers`, `SystemNTPServers`, `RuntimeNTPServers`, `FallbackNTPServers`, `ServerName`, `ServerAddress`, poll/root params, `NTPMessage`, `Frequency`.  
  - Method: `SetRuntimeNTPServers`.  
  - `manager_object` path/interface and `manager_connect_bus()`.
- **Dependencies:** `sd-bus`, polkit (`bus_verify_polkit_async`), manager/server internals, DNS validation, event loop attachment.
- **Integration role:** External control/observability surface (`org.freedesktop.timesync1.Manager`).
- **Risks:**  
  - Runtime server changes can disrupt sync selection if abused/misconfigured.  
  - ABI sensitivity in `NTPMessage` tuple format.  
  - Authorization correctness depends on both D-Bus policy + polkit path.
- **Study notes:** Property serializers expose internal lists and packet-derived telemetry; method flushes/rebuilds runtime list atomically on success.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd-bus.h`
- **Purpose:** Public declarations for bus object and bus connection setup.
- **Important config/symbols:** `extern const BusObjectImplementation manager_object;`, `manager_connect_bus(Manager*)`.
- **Dependencies:** `timesyncd-forward.h` and bus object type visibility.
- **Integration role:** Connects main daemon startup with bus API module.
- **Risks:** Minimal; interface drift would cause compile/link errors.
- **Study notes:** Thin boundary header.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd-conf.c`
- **Purpose:** Parses configured NTP server strings and scalar timing options from `timesyncd.conf` + drop-ins.
- **Important config/symbols:** `manager_parse_server_string`, `manager_parse_fallback_string`, `config_parse_servers`, `manager_parse_config_file`.
- **Dependencies:** `conf-parser`, gperf lookup table, DNS/address validator, manager/server mutation APIs.
- **Integration role:** Converts config file inputs into manager state (server lists and poll/retry/save intervals).
- **Risks:**  
  - Invalid values are often downgraded to warnings/defaults; operators may miss misconfiguration.  
  - Empty `FallbackNTP=` intentionally disables built-in fallbacks.
- **Study notes:** Duplicate server names are filtered per target list; parser is resilient by ignoring bad tokens.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd-conf.h`
- **Purpose:** Exposes config parser entry points and gperf lookup symbol.
- **Important config/symbols:** `timesyncd_gperf_lookup`, `config_parse_servers`, parse helper declarations.
- **Dependencies:** Forward declarations/macros from config parser framework.
- **Integration role:** Shared API between generated gperf code and daemon modules.
- **Risks:** Signature mismatch with generated code would break parsing.
- **Study notes:** Bridge header for generated + handwritten parser code.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd-forward.h`
- **Purpose:** Forward declarations and exported forward headers for timesyncd types.
- **Important config/symbols:** typedefs for `Manager`, `ServerName`, `ServerAddress`, `ServerType`.
- **Dependencies:** `conf-parser-forward.h`, `shared-forward.h`.
- **Integration role:** Reduces include coupling and compile dependencies.
- **Risks:** Low; incorrect forward declarations would surface at compile time.
- **Study notes:** IWYU pragmas indicate deliberate include/export policy.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd-gperf.gperf`
- **Purpose:** Defines keyword-to-parser mapping for `[Time]` config keys.
- **Important config/symbols:** Keys `Time.NTP`, `Time.FallbackNTP`, `RootDistanceMaxSec`, poll intervals, retry/save intervals; lookup fn `timesyncd_gperf_lookup`.
- **Dependencies:** gperf generation pipeline; `ConfigPerfItem`; parser callbacks like `config_parse_sec`.
- **Integration role:** Fast dispatch table used by `config_parse_standard_file_with_dropins`.
- **Risks:** Key renames or field offset mistakes can silently misapply config.
- **Study notes:** Includes compatibility alias `Time.Servers` -> `SERVER_SYSTEM`.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd-manager.c`
- **Purpose:** Core state machine for server selection, DNS resolution, NTP request/response handling, clock adjustment, retry/poll scheduling, network change reactions, and persistence hooks.
- **Important config/symbols:**  
  - Timing constants (`NTP_MAX_ADJUST`, `NTP_MAX_MISSED_REPLIES`, retry/poll tunables).  
  - Core flow: `manager_connect()` -> resolve -> `manager_begin()` -> send/receive -> adjust/rearm.  
  - Security/integrity checks: nonce match, mode/version/stratum/root-distance validation.  
  - Event emissions: deferred `PropertiesChanged` coalescing.
- **Dependencies:** `sd-event`, `sd-resolve`, `sd-network`, `sd-bus`, socket/time syscalls, manager/server/conf structures.
- **Integration role:** Operational heart of `systemd-timesyncd`.
- **Risks:**  
  - Time adjustment logic is safety-critical; subtle bugs affect system clock correctness.  
  - Network churn and retry/ratelimit interactions can delay sync.  
  - Spike detection/poll adaptation tradeoffs may reject useful samples or overreact to jitter.
- **Study notes:** Read alongside `timesyncd-ntp-message.h` and `wait-sync.c` for end-to-end synchronization semantics.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd-manager.h`
- **Purpose:** Defines `Manager` state structure, constants, and manager API surface.
- **Important config/symbols:** Server lists by type, event sources, synchronization telemetry (`ntpmsg`, jitter, drift), timers, change-mask for deferred property notifications.
- **Dependencies:** `sd-*` opaque types, ratelimit/time/list helpers, NTP message struct.
- **Integration role:** Shared contract across manager, bus, config, and server modules.
- **Risks:** Large mutable state; invariants are implicit and spread across C files.
- **Study notes:** Good map for understanding lifecycle and ownership.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd-ntp-message.h`
- **Purpose:** NTP protocol constants and packed wire-struct definitions.
- **Important config/symbols:** `NTP_FIELD_*` macros, leap/mode constants, epoch offset `OFFSET_1900_1970`, structs `ntp_ts`, `ntp_ts_short`, `ntp_msg`.
- **Dependencies:** endian helpers (`sparse-endian.h`), packed struct semantics.
- **Integration role:** Shared protocol schema used by send/receive and D-Bus exposure.
- **Risks:** Packing/endian mistakes would corrupt protocol handling.
- **Study notes:** Core reference for timestamp conversions in bus/manager code.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd-server.c`
- **Purpose:** Manages server name/address objects, list insertion/removal, and change notification triggering.
- **Important config/symbols:** `server_name_new/free`, `server_address_new/free`, `enable_ntp_server_defer_event`, server type string table.
- **Dependencies:** manager mutation APIs (`manager_set_server_*`), list macros, bus deferred emission hook.
- **Integration role:** Data-model layer for server pools (system/link/runtime/fallback) and resolved addresses.
- **Risks:** Ownership/list consistency is critical; freeing currently-selected entries triggers manager state resets.
- **Study notes:** Change notifications are coalesced via manager defer event, reducing D-Bus chatter.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd-server.h`
- **Purpose:** Declares server type enum and server name/address structs plus APIs.
- **Important config/symbols:** `ServerType` (`SYSTEM/FALLBACK/LINK/RUNTIME`), `ServerName`, `ServerAddress`, `server_address_pretty()`.
- **Dependencies:** socket/list utilities and forward declarations.
- **Integration role:** Shared schema/API for parser, manager, and bus layers.
- **Risks:** Enum/order assumptions are used elsewhere (bitmasks/property arrays).
- **Study notes:** `_SERVER_TYPE_MAX` is used for loops and masks; keep synchronized with arrays.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd.c`
- **Purpose:** Daemon entrypoint: startup sequencing, clock timestamp bootstrap, manager setup, bus registration, config parsing, event loop lifecycle.
- **Important config/symbols:** `load_clock_timestamp()`, `advance_tstamp()`, `run()`, `TIMESYNCD_CLOCK_FILE`, `NTP_SERVERS`.
- **Dependencies:** manager/bus/conf modules, service arg parsing, clock/filesystem helpers, sd-event loop.
- **Integration role:** Orchestrates all subsystems into running `systemd-timesyncd`.
- **Risks:**  
  - Clock bootstrap behavior can affect monotonic-forward guarantees on RTC-less systems.  
  - Startup order matters (bus/config/network/event setup).
- **Study notes:** Implements “never go backwards” bias via persisted timestamp file updates.

### FILE: `sources/base-system/systemd/src/timesync/timesyncd.conf.in`
- **Purpose:** Template/sample config documenting compile-time defaults for timesyncd.
- **Important config/symbols:** `[Time]` keys `NTP`, `FallbackNTP`, `RootDistanceMaxSec`, poll/retry/save intervals; `{{NTP_SERVERS}}` templating.
- **Dependencies:** jinja2 generation during build/install.
- **Integration role:** User-facing baseline configuration and documentation.
- **Risks:** Commented defaults may be misunderstood as active runtime overrides.
- **Study notes:** Drop-in model (`/etc/systemd/timesyncd.conf.d`) is the recommended customization path.

### FILE: `sources/base-system/systemd/src/timesync/wait-sync.c`
- **Purpose:** Helper service that blocks until realtime clock is considered synchronized (kernel adjtimex state or timesyncd watchfile).
- **Important config/symbols:** `ClockState`, `clock_state_update()`, inotify watches on `/run/systemd` and `/run/systemd/timesync`, timerfd time-change monitoring, `TIME_ERROR`.
- **Dependencies:** `adjtimex(2)`, timerfd/time-change fd helper, inotify, sd-event.
- **Integration role:** Provides synchronization barrier for units needing accurate clock before start.
- **Risks:**  
  - Kernel/app sync-state edge cases are explicitly documented; watchfile fallback mitigates but couples behavior to timesyncd file semantics.  
  - If neither adjtimex sync nor watchfile appears, service waits indefinitely.
- **Study notes:** Strong inline rationale explains why both kernel state and `/run/systemd/timesync/synchronized` are checked.

