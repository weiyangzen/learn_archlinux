# Research: sources/desktop/gnome-shell/src/calendar-server/org.gnome.Shell.CalendarServer.service.in

Source group: `group-010304-ec9951ecf491`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/src/calendar-server/README`
- **Purpose**: Minimal maintenance note: this directory’s logic is expected to stay aligned with `gnome-panel` calendar code.
- **Important symbols/config**: None.
- **Dependencies**: Human/process dependency on upstream/peer project parity.
- **Integration role**: Acts as a governance hint for contributors, not runtime behavior.
- **Risks**: Easy drift if sync is manual and undocumented beyond this one line.
- **Study notes**: When changing behavior here, compare corresponding `gnome-panel` calendar implementation/history.

## `sources/desktop/gnome-shell/src/calendar-server/calendar-debug.h`
- **Purpose**: Compile-time debug print macro wrapper (`dprintf`) for this component.
- **Important symbols/config**:
  - `CALENDAR_ENABLE_DEBUG` controls whether `dprintf(...)` emits to `stderr` or compiles to no-op.
  - Handles both `G_HAVE_ISO_VARARGS` and `G_HAVE_GNUC_VARARGS`.
- **Dependencies**: `glib.h`, `stdio.h` (only in debug-enabled branch).
- **Integration role**: Lightweight internal tracing hook for C files including this header.
- **Risks**:
  - `dprintf` name can be confused with POSIX `dprintf(int fd, ...)`.
  - In current sources, `CALENDAR_ENABLE_DEBUG` is explicitly undefined before inclusion, so macro is effectively disabled there.
- **Study notes**: Runtime debugging in this module mostly uses `print_debug()` (env-var controlled), not this macro.

## `sources/desktop/gnome-shell/src/calendar-server/calendar-sources.c`
- **Purpose**: Implements `CalendarSources`, a `GObject` singleton managing Evolution Data Server (EDS) source discovery and `ECalClient` lifecycle.
- **Important symbols/config**:
  - Type: `CalendarSources` (`G_DEFINE_TYPE`).
  - Signals: `"client-appeared"` (`ECalClient*`), `"client-disappeared"` (`ESource uid`).
  - Registry watcher callbacks: `filter`, `appeared`, `disappeared`.
  - Client map: `sources->clients` (`ESource -> ClientData`) protected by `clients_lock`.
  - Async connect API: `calendar_sources_connect_client(...)` + `_finish(...)` using `GTask`.
  - Debug helper: `print_debug()` gated by env `CALENDAR_SERVER_DEBUG`.
- **Dependencies**:
  - GLib/GObject (`GTask`, `GHashTable`, mutexes, signals).
  - EDS/libecal/libedataserver (`ESourceRegistry`, `ESourceRegistryWatcher`, `ECalClient`, `EClient`).
- **Integration role**:
  - Supplies live calendar clients to the DBus server process.
  - Emits appearance/disappearance signals consumed by `gnome-shell-calendar-server.c` to start/stop views.
  - Centralizes client de-duplication and backend crash cleanup (`backend-died`).
- **Risks**:
  - `calendar_sources_constructed()` exits process on registry startup error (`exit(EXIT_FAILURE)`), causing hard daemon stop.
  - Filter currently accepts selected calendar extension only; code paths for memos/tasks exist but may never be exercised via watcher filter.
  - Potentially subtle race windows are mitigated by double-check under lock, but still worth stress-testing under source churn.
- **Study notes**:
  - Read flow: watcher `appeared` -> async connect -> `"client-appeared"` signal.
  - Validate lock discipline around `clients` in all callbacks.
  - Compare `print_debug()` timestamp formatting vs expected precision semantics if logs are consumed programmatically.

## `sources/desktop/gnome-shell/src/calendar-server/calendar-sources.h`
- **Purpose**: Public interface for `CalendarSources`.
- **Important symbols/config**:
  - `G_DECLARE_FINAL_TYPE (CalendarSources, ...)`.
  - API:
    - `calendar_sources_get()`
    - `calendar_sources_get_registry()`
    - `calendar_sources_ref_clients()`
    - `calendar_sources_has_clients()`
    - async connect pair (`calendar_sources_connect_client`, `_finish`)
    - `print_debug(...)` (`G_GNUC_PRINTF` annotated).
  - `EDS_DISABLE_DEPRECATED` with deprecation suppression wrappers around EDS includes.
- **Dependencies**: `glib-object.h`, `libedataserver`, `libecal`.
- **Integration role**: Contract used by the calendar DBus daemon and potentially other internal modules.
- **Risks**:
  - API exposes deprecated EDS surface with suppression; future EDS API removals can break builds.
  - `print_debug` signature label `str` but used as format string; safe due to annotation but callers must treat it as `printf`-style format.
- **Study notes**: Pair header declarations with `calendar-sources.c` for signal semantics and ownership/ref expectations.

## `sources/desktop/gnome-shell/src/calendar-server/gnome-shell-calendar-server.c`
- **Purpose**: Main daemon exposing `org.gnome.Shell.CalendarServer` over session DBus; tracks calendar events in a time window and emits add/update/remove signals.
- **Important symbols/config**:
  - Bus/service constants:
    - `BUS_NAME = "org.gnome.Shell.CalendarServer"`
    - object path `/org/gnome/Shell/CalendarServer`
  - DBus API (introspection XML):
    - Method: `SetTimeRange(since:int64, until:int64, force_reload:bool)`
    - Signals: `EventsAddedOrUpdated`, `EventsRemoved`, `ClientDisappeared`
    - Properties: `Since`, `Until`, `HasCalendars`
  - Core structs:
    - `App` runtime state (window, timezone, views, pending notifications, source manager refs).
    - `CalendarAppointment` event payload.
  - Event identity: `create_event_id(source_uid, uid, rid)` joined with `\n`.
  - Calendar view lifecycle: `app_start_view()` / `app_stop_view()`, with EDS live query `"occur-in-time-range?..."`
  - Recurrence handling: `e_cal_client_generate_instances_for_object_sync(...)`.
- **Dependencies**:
  - GLib/GIO DBus and main loop.
  - EDS/libecal + libical (`ICalComponent`, timezone/time conversion APIs).
  - Local `calendar-sources` abstraction for source/client discovery.
- **Integration role**:
  - Consumer side: GNOME Shell calendar UI listens to this DBus service for incremental event updates.
  - Producer side: subscribes to `CalendarSources` client lifecycle and each `ECalClientView` object update stream.
  - Service activation via DBus `.service` file (see below).
- **Risks**:
  - Heavy synchronous calls in process (`*_sync`) can block if backends are slow (some run in worker thread in `calendar-sources`, but many here are main-thread sync).
  - Recurrence expansion and full-series fallback can be expensive for large recurring datasets.
  - Filtering logic in `app_notify_events_added()` is window-based and edge-sensitive; off-by-one/zone issues can surface around boundaries and all-day events.
  - ID concatenation relies on invariant that fields never contain `\n` (comment states this assumption).
- **Study notes**:
  - Follow runtime sequence: DBus `SetTimeRange` -> `app_update_views` -> per-client live query -> objects callbacks -> emit DBus signals.
  - Timezone flow is critical: `app_update_timezone` + setting default timezone on each `ECalClient`.
  - `stdin` HUP shutdown behavior indicates daemon is lifecycle-managed by parent/session environment.

## `sources/desktop/gnome-shell/src/calendar-server/meson.build`
- **Purpose**: Build/install definition for `gnome-shell-calendar-server` and DBus service descriptor generation.
- **Important symbols/config**:
  - Source list: `gnome-shell-calendar-server.c`, `calendar-debug.h`, `calendar-sources.c`, `calendar-sources.h`.
  - Executable deps: `ecal_dep`, `eds_dep`, `gio_dep`.
  - Compile defs include `G_LOG_DOMAIN="ShellCalendarServer"` and install-path macros (`PREFIX`, `LIBDIR`, `DATADIR`).
  - Installs binary to `libexecdir`.
  - Configures and installs `org.gnome.Shell.CalendarServer.service` from template.
- **Dependencies**: Meson build system and project-level variables (`prefix`, `libexecdir`, `service_data`, `servicedir`).
- **Integration role**: Connects source to deployable daemon and enables DBus activation metadata installation.
- **Risks**:
  - Misconfigured `libexecdir`/`servicedir` breaks DBus autostart.
  - Uses deprecated EDS APIs in code; future dependency version shifts may need build flag/source updates.
- **Study notes**: Verify generated service file path matches session bus service search paths on target distro.

## `sources/desktop/gnome-shell/src/calendar-server/org.gnome.Shell.CalendarServer.service.in`
- **Purpose**: DBus service activation template.
- **Important symbols/config**:
  - `Name=org.gnome.Shell.CalendarServer`
  - `Exec=@libexecdir@/gnome-shell-calendar-server` (Meson-substituted).
- **Dependencies**: DBus session service loader + Meson `configure_file()` substitution.
- **Integration role**: Allows on-demand daemon startup when clients request the well-known bus name.
- **Risks**:
  - Exec path mismatch after packaging/install layout changes causes silent activation failures.
- **Study notes**: Validate final installed `org.gnome.Shell.CalendarServer.service` contents in package artifacts/runtime image.

