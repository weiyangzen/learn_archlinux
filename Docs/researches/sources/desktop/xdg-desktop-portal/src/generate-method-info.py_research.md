# Research: sources/desktop/xdg-desktop-portal/src/generate-method-info.py

Source group: `group-017755-62f69461c606`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal/src/account.c`
- **Purpose:** Implements the Account portal frontend (`XdpDbusAccountSkeleton`) and forwards `GetUserInformation` to backend `XdpDbusImplAccount`, then sanitizes/rewrites returned fields before responding to app request object.
- **Important symbols/config:** `Account` (`impl` proxy), `handle_get_user_information`, `get_user_information_done`, `send_response_in_thread_func`, `user_information_options` (`reason` max 256 UTF-8 chars), portal version set to `1`.
- **Dependencies/integration:** Uses request lifecycle (`xdp_request_*`), option filtering (`xdp_filter_options`), document portal rewriting (`xdp_register_document`) for returned `image` URI, backend impl binding via portal config (`ACCOUNT_DBUS_IMPL_IFACE`).
- **Risks/study notes:** `id`/`name` lookups are assumed present in backend result; malformed backend payload could propagate null-ish values. Image URI rewriting failure only logs warning and silently omits image. Async callback stores state via `g_object_set_data`, so key-name coupling is brittle.

### `sources/desktop/xdg-desktop-portal/src/account.h`
- **Purpose:** Public init declaration for Account portal wiring.
- **Important symbols/config:** `void init_account (XdpContext *context);`.
- **Dependencies/integration:** Included by portal startup path that conditionally exports this interface.
- **Risks/study notes:** Minimal; behavior lives entirely in `.c`.

### `sources/desktop/xdg-desktop-portal/src/background.c`
- **Purpose:** Implements Background portal: permission mediation for running in background, autostart file management, monitoring/notification/kill flow for backgrounded Flatpak apps, plus `SetStatus`.
- **Important symbols/config:** `Background` object (`impl`, `access_impl`, monitor/task state, `applications` hash with `InstanceData`), enums `AppState`/`NotifyResult`, retry constants for kill path, option validators (`reason`, `commandline`, `message`), portal version `2`.
- **Dependencies/integration:** Heavy coupling to `flatpak-instance` enumeration and backend app-state signal/methods; permission store table IDs (`BACKGROUND_PERMISSION_TABLE/ID`), backend access dialog (`XdpDbusImplAccess`), exports runtime monitor data via `XdpBackgroundMonitor`.
- **Risks/study notes:** Multi-threaded shared hash uses mutex, but many async paths mutate per-instance state; race handling is pragmatic, not strict. Uses `SIGKILL` for enforcement. Autostart writes user config `.desktop` directly and relies on validation helper. Background detection is heuristic (double-check with sleeps), so edge timing behavior is intentional.

### `sources/desktop/xdg-desktop-portal/src/background.h`
- **Purpose:** Declares background portal initializer.
- **Important symbols/config:** `init_background`.
- **Dependencies/integration:** Startup hook only.
- **Risks/study notes:** None beyond init-time dependency checks in `.c`.

### `sources/desktop/xdg-desktop-portal/src/camera.c`
- **Purpose:** Implements Camera portal permission flow and PipeWire remote handoff/monitoring (`AccessCamera`, `OpenPipeWireRemote`, camera presence property).
- **Important symbols/config:** `query_permission_sync`, `open_pipewire_camera_remote`, `create_pipewire_remote`, PipeWire reconnect rate limit (`10 tries / 10s window` via timestamp ring), portal version `1`.
- **Dependencies/integration:** Depends on access backend dialog and lockdown backend (`disable_camera`), permission store keys for camera, `pipewire.h` helper abstraction, fd passing via `GUnixFDList`.
- **Risks/study notes:** Permission must be pre-granted for `OpenPipeWireRemote`; denial path is strict. Reconnect backoff avoids tight loops but can leave monitor inactive after repeated failures. Camera presence tracking depends on PipeWire node metadata (`Video/Source`, role `Camera`).

### `sources/desktop/xdg-desktop-portal/src/camera.h`
- **Purpose:** Declares camera portal initializer.
- **Important symbols/config:** `init_camera`.
- **Dependencies/integration:** Portal bootstrap.
- **Risks/study notes:** None.

### `sources/desktop/xdg-desktop-portal/src/clipboard.c`
- **Purpose:** Implements Clipboard portal API for eligible sessions (remote desktop/input capture), including request, set selection, selection read/write with fd relays, and signal forwarding from backend.
- **Important symbols/config:** Session guard helpers (`session_supports_clipboard`, `session_can_access_clipboard`, etc.), handlers for `RequestClipboard`, `SetSelection`, `SelectionRead/Write/WriteDone`, option key `mime_types`, portal version `1`.
- **Dependencies/integration:** Integrates with `XdpSession` and specific session types (`remote-desktop`, `input-capture`), backend impl proxy `XdpDbusImplClipboard`, fd copying utility `xdp_copy_fd_to_lists`, emits frontend signals to original session sender.
- **Risks/study notes:** Authorization is stateful and session-type-specific; mistakes in session lifecycle can break clipboard access. MIME type length capped at 4KB. Backend failures intentionally mapped to generic “Internal error” for callers.

### `sources/desktop/xdg-desktop-portal/src/clipboard.h`
- **Purpose:** Declares clipboard portal initializer.
- **Important symbols/config:** `init_clipboard`.
- **Dependencies/integration:** Startup registration only.
- **Risks/study notes:** None.

### `sources/desktop/xdg-desktop-portal/src/dynamic-launcher.c`
- **Purpose:** Implements DynamicLauncher portal (prepare/install tokens, install/uninstall launchers, fetch desktop entry/icon, launch dynamic launcher).
- **Important symbols/config:** `DynamicLauncher` with transient token map guarded by mutex; token expiration at 300s; `MAX_DESKTOP_SIZE_BYTES` 1 MiB; launcher types bitmask validation; icon validation/write helpers; portal version `1`.
- **Dependencies/integration:** Backend `XdpDbusImplDynamicLauncher` for policy prompts/capabilities (`supported-launcher-types` property binding), app ID/sub-app ID validation helpers, filesystem writes under user data dirs (`XDG_PORTAL_APPLICATIONS_DIR`, `XDG_PORTAL_ICONS_DIR`) and symlink in `~/.local/share/applications`.
- **Risks/study notes:** Security posture relies on strict desktop ID/icon validation and single-use token revocation. File operations may partially succeed; cleanup exists but is not transactional across all steps. `Uninstall` tolerates some missing files but can still return backend-facing errors.

### `sources/desktop/xdg-desktop-portal/src/dynamic-launcher.h`
- **Purpose:** Declares dynamic launcher portal initializer.
- **Important symbols/config:** `init_dynamic_launcher`.
- **Dependencies/integration:** Bootstrap hook.
- **Risks/study notes:** None.

### `sources/desktop/xdg-desktop-portal/src/email.c`
- **Purpose:** Implements Email portal compose flow, validates addressing/subject inputs, rewrites attachment fds into safe paths, forwards compose request to backend.
- **Important symbols/config:** Validators `is_valid_email`, `validate_email_address(es)`, `validate_email_subject`; compose options include `address(es)`, `cc`, `bcc`, `subject`, `body`, `activation_token`; portal version `4`.
- **Dependencies/integration:** Uses request object async pattern; attachment handling depends on fd extraction (`xdp_get_portal_call_fd`) and app-aware path mapping (`xdp_app_info_get_path_for_fd`), backend impl `XdpDbusImplEmail`.
- **Risks/study notes:** Regex-based email validation is intentionally heuristic. Attachment path failures are hidden behind generic invalid-argument message to avoid leaking host filesystem info.

### `sources/desktop/xdg-desktop-portal/src/email.h`
- **Purpose:** Declares email portal initializer.
- **Important symbols/config:** `init_email`.
- **Dependencies/integration:** Startup.
- **Risks/study notes:** None.

### `sources/desktop/xdg-desktop-portal/src/file-chooser.c`
- **Purpose:** Implements FileChooser portal (`OpenFile`, `SaveFile`, `SaveFiles`) with robust option validation, backend forwarding, and returned URI registration through document portal.
- **Important symbols/config:** `send_response_in_thread_func` rewrites returned `file://` URIs, flags from request metadata (`for-save`, `directory`, writable), validators for filters/current filter/choices/type checks, portal version `4`, lockdown save-to-disk check.
- **Dependencies/integration:** Backend impl proxy + request object async pattern; uses `xdp_resolve_document_portal_path` for current folder/file options from sandbox paths; registers resulting files via `xdp_register_document`.
- **Risks/study notes:** Validation logic is dense and easy to regress. Non-`file://` URIs are ignored (warned). Document registration failures degrade partially (some results may be omitted). Lockdown enforcement only applied to save flows, not open.

### `sources/desktop/xdg-desktop-portal/src/file-chooser.h`
- **Purpose:** Declares file chooser portal initializer.
- **Important symbols/config:** `init_file_chooser`.
- **Dependencies/integration:** Bootstrap.
- **Risks/study notes:** None.

### `sources/desktop/xdg-desktop-portal/src/flatpak-instance.c`
- **Purpose:** Local object model for running Flatpak sandbox instances; reads runtime metadata from `$XDG_RUNTIME_DIR/.flatpak/<id>/`, exposes app/runtime/pid fields, and enumerates all instances.
- **Important symbols/config:** `FlatpakInstancePrivate` cached fields, parsers for `info`, `pid`, `bwrapinfo.json` (`child-pid`), `flatpak_instance_get_all`, `flatpak_instance_is_running`.
- **Dependencies/integration:** Consumed by background monitoring logic; depends on GLib filesystem APIs and `json-glib`.
- **Risks/study notes:** Process lifecycle is explicitly racy. Reads may fail at any point as instances disappear. `is_running` uses `kill(pid, 0)`; PID reuse remains a theoretical edge case.

### `sources/desktop/xdg-desktop-portal/src/flatpak-instance.h`
- **Purpose:** Public API/type declarations for `FlatpakInstance`.
- **Important symbols/config:** GObject type macros, getters for metadata and pid fields, `flatpak_instance_get_all`, `flatpak_instance_is_running`.
- **Dependencies/integration:** Shared utility API used by background portal and potentially others.
- **Risks/study notes:** Header notes inability to use `G_DECLARE_FINAL_TYPE` due to naming prefix constraints.

### `sources/desktop/xdg-desktop-portal/src/gamemode.c`
- **Purpose:** Implements GameMode portal proxying to `com.feralinteractive.GameMode`, including PID and pidfd-based register/query/unregister methods with permission checks and pid namespace mapping.
- **Important symbols/config:** `GameMode` (`client` proxy), `game_mode_is_allowed_for_app` (permission-store lookup), `CallData`/threaded handler pipeline, active property derived from backend `ClientCount`, portal version `4`.
- **Dependencies/integration:** Uses permission store keys (`GAMEMODE_PERMISSION_*`), app-info pid namespace helpers (`xdp_app_info_get_pidns`, `xdp_map_pids`), pidfd verification (`xdp_pidfds_to_pids`), D-Bus proxy calls with optional fd passing.
- **Risks/study notes:** Thread worker currently assigns mapped PIDs with `pids[0] = call->ids[i]` in loop; this looks suspicious for multi-PID calls and merits close review. Error model returns integer status from backend even when backend call fails (`-2` fallback), so callers must interpret both transport and semantic failures.

### `sources/desktop/xdg-desktop-portal/src/gamemode.h`
- **Purpose:** Declares gamemode portal initializer.
- **Important symbols/config:** `init_game_mode`.
- **Dependencies/integration:** Startup export point.
- **Risks/study notes:** None.

### `sources/desktop/xdg-desktop-portal/src/generate-method-info.py`
- **Purpose:** Build-time code generator: parses portal XML introspection files and emits C table (`XdpMethodInfo[]`) containing interface/method metadata (`uses_request`, `option_arg` index).
- **Important symbols/config:** `handle_interface`, `parse_portal_xml`, method detection rules (`out` object handle named `handle`/`request_handle`, and input `options` typed `a{sv}`), outputs helper functions for table pointer/count.
- **Dependencies/integration:** Depends on Python stdlib (`argparse`, `xml.etree.ElementTree`); generated C is consumed by runtime method metadata lookup.
- **Risks/study notes:** Detection is name/type-convention based; schema naming drift can silently misclassify methods. Generator prints directly to stdout, so build scripts must handle redirection deterministically.

