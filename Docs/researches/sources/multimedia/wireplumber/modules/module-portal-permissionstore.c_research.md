# Research: sources/multimedia/wireplumber/modules/module-portal-permissionstore.c

Source group: `group-026363-eb46f8dd1096`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/modules/dbus-connection-state.h`
- **Purpose:** Defines a shared DBus connection lifecycle enum for modules.
- **Important symbols/config:** `WpDBusConnectionState` with `CLOSED`, `CONNECTING`, `CONNECTED`.
- **Dependencies:** `glib-object.h` (GObject type ecosystem).
- **Integration role:** Common contract used by DBus-dependent plugins (`module-dbus-connection`, `module-mpris`, `module-modem-manager`, portal/notifications modules).
- **Risks:** Enum extension requires regenerating enum glue (`dbus-connection-enums`) and handling new states in switch statements.
- **Study notes:** Small but central API boundary; track all `notify::state` listeners.

## `sources/multimedia/wireplumber/modules/flatpak-utils.h`
- **Purpose:** Detect Flatpak sandbox status for a PID and parse `.flatpak-info`.
- **Important symbols/config:** `pw_check_flatpak_parse_metadata()`, `pw_check_flatpak()`, optional `HAVE_SYS_VFS_H`, `HAVE_GLIB2`.
- **Dependencies:** Linux `/proc`, `mmap`, GLib `GKeyFile`, SPA cleanup macros, PipeWire logging.
- **Integration role:** Used by MPRIS module to annotate players with Flatpak app/instance IDs.
- **Risks:** Linux-only behavior; malformed metadata returns parse errors; `EACCES` special-cased as “not sandboxed” workaround (security/accuracy tradeoff).
- **Study notes:** Return contract is subtle: `1` means Flatpak file found, `0` means host/non-flatpak, `<0` means error.

## `sources/multimedia/wireplumber/modules/meson.build`
- **Purpose:** Builds and installs WirePlumber module shared libraries.
- **Important symbols/config:** `shared_library(...)` targets, `gnome.mkenums_simple('dbus-connection-enums')`, conditional `module-logind`, `module_mpris_c_args`.
- **Dependencies:** `wp_dep`, `pipewire_dep`, `giounix_dep`, `wplua_dep`, `libsystemd_dep`/`libelogind_dep`, `mathlib`.
- **Integration role:** Defines module availability and compile-time feature gating.
- **Risks:** Build-time conditionals can silently exclude runtime capabilities (e.g., logind).
- **Study notes:** `module-mpris` gets `-DHAVE_SYS_VFS_H` only if header exists; enum generation ties to `dbus-connection-state.h`.

## `sources/multimedia/wireplumber/modules/module-dbus-connection.c`
- **Purpose:** Plugin that owns a DBus connection (session/system), exposes state and `GDBusConnection`.
- **Important symbols/config:** `WpDBusConnection` properties `bus-type`, `state`, `connection`; async connect path `do_connect()`/`on_got_bus()`; reconnect on `"closed"`.
- **Dependencies:** WirePlumber plugin/transition APIs, GIO DBus APIs, generated enum type `WP_TYPE_DBUS_CONNECTION_STATE`.
- **Integration role:** Foundational provider plugin consumed by notifications, portal-permissionstore, mpris, modem-manager.
- **Risks:** Reconnect flow depends on core sync; errors during reconnect are logged/not surfaced unless initial enable transition.
- **Study notes:** `disable` cancels current async call and recreates `GCancellable` for reuse.

## `sources/multimedia/wireplumber/modules/module-default-nodes-api.c`
- **Purpose:** Tracks default audio/video node metadata and exposes query/update actions.
- **Important symbols/config:** Keys `default.audio.sink/source`, `default.video.source`, configured variants; actions `get-default-node`, `get/set-default-configured-node-name`; signal `changed`.
- **Dependencies:** `WpMetadata`, `WpObjectManager`, PipeWire keys (`PW_KEY_NODE_NAME`, media class).
- **Integration role:** API layer for policy logic that needs current default targets and persisted configured defaults.
- **Risks:** JSON schema assumption (`Spa:String:JSON` with `"name"`); ignores non-subject-0 metadata.
- **Study notes:** Emits `changed` only after core sync barrier, reducing race with downstream consumers.

## `sources/multimedia/wireplumber/modules/module-file-monitor-api.c`
- **Purpose:** Exposes file watch add/remove API and emits normalized change events.
- **Important symbols/config:** Hash table of `path -> GFileMonitor`; action signals `add-watch`, `remove-watch`; output signal `changed(path, other, evtype)`.
- **Dependencies:** GLib/GIO file monitor subsystem.
- **Integration role:** Utility plugin for scripts/policy reacting to config/state file changes.
- **Risks:** Duplicate watches are no-ops; unknown event types pass `NULL` event string; flag parsing is compact/undocumented (`o,s,h,m` chars).
- **Study notes:** Monitors are dropped wholesale on plugin disable.

## `sources/multimedia/wireplumber/modules/module-log-settings.c`
- **Purpose:** Applies runtime logging level from `settings` metadata.
- **Important symbols/config:** Watches metadata key `log.level` for subject equal to own core bound id; calls `wp_log_set_level`.
- **Dependencies:** `WpObjectManager`, `WpMetadata`, PipeWire/WP logging APIs.
- **Integration role:** Runtime control-plane bridge from metadata to process log verbosity.
- **Risks:** No validation of level string beyond `wp_log_set_level`; subject scoping is strict (ignores global/other subjects).
- **Study notes:** Lightweight module: only metadata OM lifecycle.

## `sources/multimedia/wireplumber/modules/module-logind.c`
- **Purpose:** Monitors user login/activity state via systemd-logind and emits state changes.
- **Important symbols/config:** `sd_login_monitor`, action `get-state`, signal `state-changed`; maps `active + no seats` to `"online"`.
- **Dependencies:** `systemd/sd-login.h`, GLib unix FD source integration.
- **Integration role:** Session-state signal source for policies (suspend/ducking/routing decisions).
- **Risks:** Requires systemd/elogind availability (build-gated); state strings are free-form from logind API.
- **Study notes:** Uses main-context attached `GSource`; cleans monitor/source on disable.

## `sources/multimedia/wireplumber/modules/module-mixer-api.c`
- **Purpose:** Full mixer control API for node/device volume, mute, monitor volume, channel maps.
- **Important symbols/config:** `node_info` cache, actions `set-volume`/`get-volume`, signal `changed(id)`, property `scale` (`linear`/`cubic`).
- **Dependencies:** PipeWire param pods (`Props`, `Route`), SPA audio channel tables, object manager for nodes/devices.
- **Integration role:** Core audio control surface for policy/UI layers.
- **Risks:** Complex variant parsing (`double` or dict) can silently ignore malformed fields; route-vs-props split adds edge cases; memcmp of struct includes many fields (careful with initialization).
- **Study notes:** Sync-on-param-change strategy avoids stale cache but may cause high update churn.

## `sources/multimedia/wireplumber/modules/module-modem-manager.c`
- **Purpose:** Tracks ModemManager voice call activity and emits start/stop signals.
- **Important symbols/config:** Signals `voice-call-start`/`voice-call-stop`; active states (`DIALING`, `RINGING_OUT`, `ACTIVE`); depends on `"system-dbus-connection"`.
- **Dependencies:** GIO DBus object manager/proxy APIs, DBus connection state enum.
- **Integration role:** Telephony-awareness hook (e.g., duck/pause media during calls).
- **Risks:** `CallDeleted` path removes proxy but does not adjust `n_calls` directly; correctness depends on prior state-change events. Startup assumes DBus connection exists.
- **Study notes:** Handles coldplug (`ListCalls`) and hotplug (`object-added`, `CallAdded`).

## `sources/multimedia/wireplumber/modules/module-mpris.c`
- **Purpose:** Monitors MPRIS players, exposes player list, pause action, and PID ancestry match helper.
- **Important symbols/config:** `Players` refcounted+mutex state; action signals `get-players`, `pause`, `match-pid`; `WpMprisPluginOperation` async result object.
- **Dependencies:** DBus (`NameOwnerChanged`, properties), Flatpak helper (`pw_check_flatpak`), `/proc/<pid>/stat`.
- **Integration role:** Media-control integration layer for policy and external consumers.
- **Risks:** Async callbacks can arrive after state changes (mitigated by cancellable/refcount); PID parent walk capped at 100; potential stale entries if DBus calls fail.
- **Study notes:** Strong separation between plugin lifecycle and mutable player cache is intentional for callback safety.

## `sources/multimedia/wireplumber/modules/module-notifications-api.c`
- **Purpose:** Sends desktop notifications through `org.freedesktop.Notifications`.
- **Important symbols/config:** Actions `get-dbus`, `send(summary, body)`; fixed app name `"wireplumber"` and urgency hint 0.
- **Dependencies:** DBus connection plugin (`dbus-connection`), synchronous DBus call.
- **Integration role:** Utility surface for policy scripts/modules to notify user.
- **Risks:** Uses blocking `g_dbus_connection_call_sync`; failures logged only.
- **Study notes:** Requires dbus module loaded before enable; no state-change subscription (uses current connection on each send).

## `sources/multimedia/wireplumber/modules/module-portal-permissionstore.c`
- **Purpose:** Wraps XDG portal permission store DBus API with lookup/set/change signal.
- **Important symbols/config:** Actions `get-dbus`, `lookup(table,id)`, `set(table,create,id,permissions)`; signal `changed(table,id,deleted,permissions)`.
- **Dependencies:** `org.freedesktop.impl.portal.PermissionStore` DBus interface, dbus connection state tracking.
- **Integration role:** Policy persistence/permission mediation for portal-related decisions.
- **Risks:** Blocking sync DBus calls with 3s timeout; `NotFound` treated as non-error info; signal subscription tied to DBus connection lifecycle.
- **Study notes:** Explicit unsubscribe in reconnect/disable paths avoids signal leak.

## `sources/multimedia/wireplumber/modules/module-settings.c`
- **Purpose:** Loads settings schema/config, materializes metadata, and maintains persistent override state.
- **Important symbols/config:** Metadata names derived from `metadata-name`; chain: schema metadata -> persistent metadata -> live metadata; `WpState` backing store.
- **Dependencies:** WirePlumber conf/JSON APIs (`wireplumber.settings`, `wireplumber.settings.schema`), `WpImplMetadata`, `WpState`.
- **Integration role:** Central settings plane bridging static config, runtime metadata edits, and persisted values.
- **Risks:** Assumes schema entries are valid JSON objects with `default`; malformed config/schema aborts enable transition.
- **Study notes:** Persistent metadata changes immediately mirror to state file and live metadata (for non-null values).

## `sources/multimedia/wireplumber/modules/module-si-audio-adapter.c`
- **Purpose:** Session-item adapter that configures node/port audio formats and exposes linkable ports.
- **Important symbols/config:** `WpSiAdapter` interface (`get/set_ports_format`), mode management (`dsp`, `passthrough`, `convert`), `WpSiAdapterPortsState`, format negotiation from `EnumFormat`.
- **Dependencies:** PipeWire node/port params (`Format`, `PortConfig`, `Props`), SPA audio format/channel APIs.
- **Integration role:** Core bridging layer for format-consistent linking between nodes/devices.
- **Risks:** Heavy async/state transitions; race-prone around node destruction and pending `format_task` (handled with aborts/errors). String mode buffer uses `strncpy` (bounded but truncation possible).
- **Study notes:** Reconfigures only when needed; suspends node before setting format/portconfig.

## `sources/multimedia/wireplumber/modules/module-si-node.c`
- **Purpose:** Minimal session-item wrapper for a node, exposing linkable ports.
- **Important symbols/config:** Config key `item.node`; activation enables `WP_PIPEWIRE_OBJECT_FEATURES_MINIMAL | WP_NODE_FEATURE_PORTS`.
- **Dependencies:** WirePlumber session item and linkable interfaces, PipeWire node/port properties.
- **Integration role:** Generic non-adapter endpoint in linking pipeline.
- **Risks:** Requires valid pointer-like `item.node` property parsing (`sscanf("%p", ...)`) from properties.
- **Study notes:** Port export logic mirrors adapter module (context-based input/output tuples).

## `sources/multimedia/wireplumber/modules/module-si-standard-link.c`
- **Purpose:** Session-item link implementation that acquires endpoints, optionally aligns adapter formats, and creates PipeWire links.
- **Important symbols/config:** Weak refs `out_item`/`in_item`; optional `passthrough`; port scoring (`score_ports`) for channel matching; signal `link-error`.
- **Dependencies:** `WpSiLink`, `WpSiLinkable`, `WpSiAdapter`, `WpSiAcquisition`, `WpLink` factory.
- **Integration role:** Main link-construction engine between session items.
- **Risks:** Complex activation flow with multiple async branches; channel scoring heuristics may misroute exotic layouts; link activation partial failures tear down all links.
- **Study notes:** Handles adapter/non-adapter combinations explicitly; rejects mixed adapter/non-adapter links.

## `sources/multimedia/wireplumber/modules/module-standard-event-source.c`
- **Purpose:** Converts object-manager and object-level changes into prioritized WirePlumber events.
- **Important symbols/config:** Actions `get-object-manager`, `create-event`, `push-event`, `schedule-rescan`; object-type and rescan-context enums; default priority mapping.
- **Dependencies:** `WpObjectManager`, `WpEventDispatcher`, `WpEventHook`, signals from nodes/metadata/pipewire objects.
- **Integration role:** Central event ingress feeding policy/event hook pipeline.
- **Risks:** Priority policy is hardcoded and broad; unknown event/object types degrade to generic handling. Rescan dedup relies on proper completion hook firing.
- **Study notes:** Tracks proxy destruction to cancel pending subject-bound events (except `*-removed`).

