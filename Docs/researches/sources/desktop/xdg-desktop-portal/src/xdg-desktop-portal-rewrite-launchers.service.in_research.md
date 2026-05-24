# Research: sources/desktop/xdg-desktop-portal/src/xdg-desktop-portal-rewrite-launchers.service.in

Source group: `group-017758-3249e3846f15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal/src/usb.c`
- **Purpose:** Implements the USB portal D-Bus interface: session creation, device enumeration, async access flow, FD handoff, release, and live udev event propagation.
- **Important symbols/config:** `XdpUsb`, `XdpUsbSession`, `UsbSenderInfo`, `UsbOwnedDevice`; `MAX_DEVICES=8`; device identity maps `ids_to_devices` + `syspaths_to_ids`; permission keying via `unique_permission_id_for_device()` (`usb:vendor/model/serial`).
- **Dependencies:** `GUdev` for device discovery/events, portal request/session framework, `xdp-permissions`, `xdp-app-info` USB query rules (`xdp_usb_query_from_string` consumers), backend impl proxy `XdpDbusImplUsb`.
- **Integration role:** Frontend portal validates app-requested devices, forwards filtered requests to backend (`AcquireDevices`), persists per-device permissions, and returns Unix FDs in `FinishAcquireDevices`.
- **Risks:** Existing TODOs note missing strict backend result validation (subset/equality checks, writable escalation checks). Also state complexity across pending/owned devices and hotplug removal paths.
- **Study notes:** Device visibility is intersection of stored permission + app USB query rules; removal events bypass full matching and rely on per-session cached availability.

## `sources/desktop/xdg-desktop-portal/src/usb.h`
- **Purpose:** Public init entrypoint for USB portal module.
- **Important symbols/config:** `void init_usb (XdpContext *context);`
- **Dependencies:** `xdp-types.h`, `XdpContext`.
- **Integration role:** Called by context startup when GUdev support is enabled.
- **Risks:** Minimal; behavior entirely in `usb.c`.
- **Study notes:** Good anchor for module discovery in startup flow.

## `sources/desktop/xdg-desktop-portal/src/validate-icon.c`
- **Purpose:** Standalone validator binary for icon payloads (desktop/notification), optionally re-execed inside bubblewrap sandbox.
- **Important symbols/config:** `rulesets[]` (`desktop`, `notification`), `validate_icon()`, CLI options `--ruleset`, `--path|--fd`, optional `--sandbox`; accepted formats: `png/jpeg/svg`; square + size + file-size limits.
- **Dependencies:** `gdk-pixbuf`, GLib option parsing, keyfile output, optional bwrap helper (`HELPER` macro).
- **Integration role:** Defensive content-validation helper used by portals that accept icon blobs.
- **Risks:** Strict format/size checks can reject edge-case valid inputs; sandbox path assumes Linux `/proc/self/exe` and bwrap availability in helper mode.
- **Study notes:** Output is machine-readable keyfile (`[Icon Validator] format,width`) for extensible downstream parsing.

## `sources/desktop/xdg-desktop-portal/src/validate-sound.c`
- **Purpose:** Standalone validator for notification sound files, with optional sandbox rerun pattern matching `validate-icon`.
- **Important symbols/config:** `validate_sound()`, output group `Sound Validator`; accepts `wav/pcm`, `ogg/vorbis`, `ogg/opus`; enforces single stream and simple caps/container.
- **Dependencies:** GStreamer discoverer/pbutils, GLib, optional bwrap helper.
- **Integration role:** Input-hardening helper for portals consuming app-provided sounds.
- **Risks:** Runtime depends on installed GStreamer plugins; missing plugins produce validation failure. Complex but potentially safe media layouts are intentionally rejected.
- **Study notes:** Uses `/proc/self/fd/<fd>` URI for inspection without path trust assumptions.

## `sources/desktop/xdg-desktop-portal/src/wallpaper.c`
- **Purpose:** Implements wallpaper portal methods (`SetWallpaperURI`, `SetWallpaperFile`) with permission gating and optional access dialog.
- **Important symbols/config:** `Wallpaper` object with `impl` + `access_impl`; validated options `show-preview`, `set-on` (`both/background/lockscreen`); worker thread handler `handle_set_wallpaper_in_thread_func`.
- **Dependencies:** request framework, permission store (`WALLPAPER_PERMISSION_*`), access backend (`XdpDbusImplAccess`), wallpaper backend (`XdpDbusImplWallpaper`), fd-path translation via `xdp_app_info_get_path_for_fd`.
- **Integration role:** Mediates user consent and forwards sanitized request to desktop backend.
- **Risks:** Async/threaded state carried via `g_object_set_data` requires careful lifecycle discipline; permission changes between calls handled but can produce user-visible race outcomes.
- **Study notes:** If `show-preview=false` and permission not pre-granted, portal actively prompts and persists decision when previously unset.

## `sources/desktop/xdg-desktop-portal/src/wallpaper.h`
- **Purpose:** Wallpaper portal init declaration.
- **Important symbols/config:** `init_wallpaper (XdpContext *context)`.
- **Dependencies:** `xdp-types.h`.
- **Integration role:** Startup hook used by `xdp_context_register`.
- **Risks:** None in header.
- **Study notes:** Symmetric pattern with other portal module headers.

## `sources/desktop/xdg-desktop-portal/src/xdg-desktop-portal-rewrite-launchers.service.in`
- **Purpose:** Systemd user unit template to run launcher rewrite helper before graphical session.
- **Important symbols/config:** `ExecStart=@libexecdir@/xdg-desktop-portal-rewrite-launchers`, `PartOf/WantedBy=graphical-session-pre.target`, `Type=oneshot`.
- **Dependencies:** systemd user session and installed helper binary.
- **Integration role:** Ensures dynamic launcher entries are rewritten early enough for autostarted launchers.
- **Risks:** If helper fails, launcher metadata may remain stale.
- **Study notes:** Runs in `session.slice`; no long-lived process.

## `sources/desktop/xdg-desktop-portal/src/xdg-desktop-portal.gresource.xml`
- **Purpose:** Declares embedded XML interface resources bundled into the portal binary.
- **Important symbols/config:** Prefix `/org/freedesktop/portal/desktop`; includes FileChooser/OpenURI/Print XML files.
- **Dependencies:** GLib resource compilation.
- **Integration role:** Ships D-Bus interface metadata inside executable.
- **Risks:** Drift between embedded XML and runtime implementation can confuse tooling/consumers.
- **Study notes:** Only three interfaces are listed here in this snippet.

## `sources/desktop/xdg-desktop-portal/src/xdg-desktop-portal.service.in`
- **Purpose:** Main systemd user D-Bus service unit template for portal daemon.
- **Important symbols/config:** `Type=dbus`, `BusName=org.freedesktop.portal.Desktop`, `ExecStart=@libexecdir@/xdg-desktop-portal`.
- **Dependencies:** session bus + systemd user target ordering (`graphical-session.target`).
- **Integration role:** Activates and anchors daemon lifecycle.
- **Risks:** Ordering assumptions with graphical session target affect startup timing.
- **Study notes:** Service exits when bus name is lost (see `xdp-main.c` behavior).

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info-flatpak-private.h`
- **Purpose:** Private type declaration for Flatpak-specific `XdpAppInfo` subclass.
- **Important symbols/config:** `XDP_TYPE_APP_INFO_FLATPAK`, constructor `xdp_app_info_flatpak_new(...)`.
- **Dependencies:** base `xdp-app-info-private.h`.
- **Integration role:** Enables runtime app-kind detection/instantiation pipeline.
- **Risks:** Private API; ABI expectations are internal.
- **Study notes:** Constructor takes `pid`, optional `pidfd` ownership-transfer pointer, and `GError**`.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info-flatpak.c`
- **Purpose:** Flatpak app identity/provider implementation: metadata parsing, path remap, launcher/autostart rewriting, USB query extraction, pidfd derivation via bwrap info.
- **Important symbols/config:** `flatpak_is_valid_name`, `xdp_app_info_flatpak_remap_path`, `rewrite_commandline`, `xdp_app_info_flaptak_get_usb_queries` (typo in symbol name), `xdp_app_info_flatpak_validate_dynamic_launcher`, `get_bwrap_pidfd`.
- **Dependencies:** `.flatpak-info` format, JSON `bwrapinfo.json`, `xdp-usb-query`, keyfile parsing, Linux `/proc`.
- **Integration role:** Supplies container-aware behavior to generic portal operations (path trust, launcher rewriting, USB policy).
- **Risks:** Heavy reliance on runtime file formats/paths and container invariants; failures in bwrap info parsing block flatpak identification. Typoed symbol name is harmless internally but worth noting for maintainability.
- **Study notes:** Flatpak detection is strict; non-wrong-kind errors propagate and abort app-info creation path.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info-host-private.h`
- **Purpose:** Private declarations for host-app `XdpAppInfo` subclass.
- **Important symbols/config:** constructors `xdp_app_info_host_new`, `xdp_app_info_host_new_registered`; optional test-export parser `_xdp_app_info_host_parse_app_id_from_unit_name`.
- **Dependencies:** base app-info private API; optional systemd.
- **Integration role:** Fallback/host identity path when container kinds do not match.
- **Risks:** Host path intentionally weaker security assumptions than container-specific paths.
- **Study notes:** `new_registered` supports externally provided app id with validation path.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info-host.c`
- **Purpose:** Host app-info implementation, including permissive USB query default (`all`) and optional app-id inference via systemd user unit naming.
- **Important symbols/config:** `_xdp_app_info_host_parse_app_id_from_unit_name`, `get_app_from_pid`, `maybe_get_pidfd_from_pid`, constructors.
- **Dependencies:** optional `libsystemd` (`sd_pid_get_user_unit`), `xdp-usb-query`, base `XdpAppInfo`.
- **Integration role:** Last-resort app identity model and host behavior provider.
- **Risks:** PID-based pidfd fallback is explicitly racy; acceptable by design for host trust model. App-id detection may fail for non-DE/systemd-launched apps.
- **Study notes:** If no detectable app id, host id becomes empty string.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info-linyaps-private.h`
- **Purpose:** Private type declaration for Linyaps app-info subclass.
- **Important symbols/config:** `XDP_TYPE_APP_INFO_LINYAPS`, constructor `xdp_app_info_linyaps_new`.
- **Dependencies:** base app-info private header.
- **Integration role:** Adds a third container engine in app-kind detection chain.
- **Risks:** Internal-only API.
- **Study notes:** Mirrors Flatpak/Snap private header structure.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info-linyaps.c`
- **Purpose:** Linyaps container metadata detection and app-info construction from `.linyaps`.
- **Important symbols/config:** `open_linyaps_info`, metadata keys (`General/Application/Instance/Context`), constructor with testing override env vars.
- **Dependencies:** Linux `/proc/<pid>/root`, keyfile parsing, optional `statfs` fuse check.
- **Integration role:** Enables container-specific identity/flags (`HAS_NETWORK` when `Network=shared`).
- **Risks:** Limited subclass overrides (only constructor/metadata storage); less feature-rich than Flatpak path rewriting. Detection semantics depend on `.linyaps` format stability.
- **Study notes:** Comment states implementation references flatpak approach.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info-private.h`
- **Purpose:** Internal virtual interface contract for app-info subclasses.
- **Important symbols/config:** `XdpAppInfoFlags` (`HAS_NETWORK`, `SUPPORTS_OPATH`, `REQUIRE_GAPPINFO`); class vfuncs: sub-app-id, path remap, USB queries, autostart validation, dynamic launcher validation, `create_gappinfo`.
- **Dependencies:** public app-info and utility headers.
- **Integration role:** Central polymorphic seam across host/flatpak/snap/linyaps behavior.
- **Risks:** Missing/incorrect subclass vfunc implementations affect security-sensitive path handling.
- **Study notes:** Use this file as map for where subclass-specific behavior can diverge.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info-registry.c`
- **Purpose:** Thread-safe sender->`XdpAppInfo` cache with lifecycle operations.
- **Important symbols/config:** `app_infos` hash table protected by `GMutex`; `ensure_for_invocation_sync` lazy-creates via `xdp_app_info_new_for_invocation_sync`.
- **Dependencies:** `xdp-app-info` constructors; D-Bus invocation sender names.
- **Integration role:** Shared identity cache used in authorization and portal request setup.
- **Risks:** Correct sender cleanup depends on disconnect tracking (handled in context); stale cache risk if disconnect path breaks.
- **Study notes:** Lookup returns new ref; insert stores duplicated sender key + ref.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info-registry.h`
- **Purpose:** Public API for app-info registry object.
- **Important symbols/config:** create/lookup/has/insert/delete/ensure methods.
- **Dependencies:** `gio`, `glib-object`, `xdp-types`.
- **Integration role:** Consumed primarily by `xdp-context` and portal handlers.
- **Risks:** API allows manual insert/delete; misuse could desync cache.
- **Study notes:** `ensure_for_invocation_sync` is the preferred high-level entrypoint.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info-snap-private.h`
- **Purpose:** Private declaration for Snap-specific app-info subclass.
- **Important symbols/config:** constructor `xdp_app_info_snap_new`; test helper `_xdp_app_info_snap_parse_cgroup_file`.
- **Dependencies:** base app-info private API.
- **Integration role:** Snap detection path in app-kind chain.
- **Risks:** Internal-only; parsing helper correctness is security-relevant.
- **Study notes:** Exposes parser for tests via `XDP_EXPORT_TEST`.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info-snap.c`
- **Purpose:** Snap app-info implementation: detect snap membership, query `snap routine portal-info`, populate app id/desktop file/network flag.
- **Important symbols/config:** `_xdp_app_info_snap_parse_cgroup_file`, `pid_is_snap`, constructor with testing path, `create_gappinfo` override using `desktop-file`.
- **Dependencies:** `/proc/<pid>/cgroup`, external `snap` command, keyfile parsing, base app-info.
- **Integration role:** Supplies snap identity and GAppInfo requirements to portal authorization flow.
- **Risks:** Depends on external command availability/format; cgroup heuristics might miss edge cgroup layouts.
- **Study notes:** Early cgroup check is a quick non-snap rejection before spawning command.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info.c`
- **Purpose:** Core abstract `XdpAppInfo` implementation and app-kind factory orchestration.
- **Important symbols/config:** private fields (engine/id/instance/gappinfo/pidfd/sender/flags/pidns cache); constructor chain `flatpak -> snap -> linyaps -> host`; `xdp_app_info_get_path_for_fd` validation pipeline.
- **Dependencies:** subclass constructors, D-Bus peer pid/pidfd fetch (`xdp_connection_get_pidfd_sync`), filesystem/proc utilities, docs portal alternate-path utility.
- **Integration role:** Security-critical normalization layer for caller identity, fd-path verification, and per-engine policy hooks.
- **Risks:** Complex fd validation and remap logic; subtle filesystem semantics (deleted paths, O_PATH, document portal inode mismatch) can cause regressions/security bugs if changed.
- **Study notes:** Non-`WRONG_APP_KIND` errors from candidate engines are fatal and stop fallback progression.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-info.h`
- **Purpose:** Public API for app identity abstraction used throughout portals.
- **Important symbols/config:** constructors from invocation/registered app; getters; fd-path validator; autostart/dynamic launcher/USB query methods.
- **Dependencies:** GLib/GIO types, `struct stat`.
- **Integration role:** Common contract consumed by portal modules and request logic.
- **Risks:** Callers must honor ownership/error contracts (notably returned path strings, nullable values).
- **Study notes:** `xdp_app_info_get_path_for_fd()` is the key high-assurance path extraction entrypoint.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-launch-context.c`
- **Purpose:** Custom `GAppLaunchContext` carrying an activation/startup token.
- **Important symbols/config:** `XdpAppLaunchContext::token`, setter `xdp_app_launch_context_set_activation_token`, override `get_startup_notify_id`.
- **Dependencies:** GIO app launch framework.
- **Integration role:** Allows portal-launched apps/actions to propagate startup notification/activation token.
- **Risks:** Minimal; token is opaque string and lifecycle-managed.
- **Study notes:** Returns duplicated token on query; no extra policy logic.

## `sources/desktop/xdg-desktop-portal/src/xdp-app-launch-context.h`
- **Purpose:** Public declaration for launch context helper type.
- **Important symbols/config:** constructor + token setter.
- **Dependencies:** `gio`, `glib-object`.
- **Integration role:** Shared utility for launch-related portal code.
- **Risks:** None in header.
- **Study notes:** Thin API surface intentionally.

## `sources/desktop/xdg-desktop-portal/src/xdp-background-monitor.c`
- **Purpose:** Exposes a dedicated background monitor D-Bus skeleton on a separate connection and owns `org.freedesktop.background.Monitor`.
- **Important symbols/config:** `request_freedesktop_background_name`, initable init creating explicit session-bus connection and exporting at `/org/freedesktop/background/monitor`.
- **Dependencies:** GDBus sync calls, generated background monitor DBus skeleton.
- **Integration role:** Separate monitor service path likely consumed by background portal ecosystem.
- **Risks:** Name acquisition failure aborts object init; dual-bus-connection behavior is more complex than normal portal skeleton export.
- **Study notes:** Uses `HANDLE_METHOD_INVOCATIONS_IN_THREAD`; code contains TODO about authorization hook.

## `sources/desktop/xdg-desktop-portal/src/xdp-background-monitor.h`
- **Purpose:** Declaration for background monitor object constructor/type.
- **Important symbols/config:** `xdp_background_monitor_new(...)`.
- **Dependencies:** background D-Bus generated header.
- **Integration role:** Entry point for whichever component instantiates the monitor.
- **Risks:** None in header.
- **Study notes:** Final type deriving from generated skeleton.

## `sources/desktop/xdg-desktop-portal/src/xdp-context.c`
- **Purpose:** Central runtime context: D-Bus registration, portal module init, authorization hook, app-info registry/cache, object-path claim tracking.
- **Important symbols/config:** `xdp_context_register`, `xdp_context_take_and_export_portal`, `authorize_callback`, `method_needs_request`; `peer-disconnect` signal; hashes for exported portals and claimed object paths.
- **Dependencies:** nearly all portal modules, permission/doc initialization, config lookup, generated impl proxies.
- **Integration role:** Bootstraps daemon and enforces per-method pre-processing (app-info creation + request object init).
- **Risks:** Authorization path correctness is critical; threading mode for method handling is intentionally set and affects ordering assumptions (notably host portal flag exception).
- **Study notes:** On peer disconnect, cached app-info for sender is removed; prevents stale identity retention.

## `sources/desktop/xdg-desktop-portal/src/xdp-context.h`
- **Purpose:** Public context API for daemon setup and portal export coordination.
- **Important symbols/config:** create/register/getters/export/get portal/object-path claim API; `XdpContextExportFlags`.
- **Dependencies:** GIO and xdp core types.
- **Integration role:** Primary glue surface across top-level daemon modules.
- **Risks:** Misuse of claim/unclaim can leak or collide object paths.
- **Study notes:** `HOST_PORTAL` export flag alters authorization/thread behavior.

## `sources/desktop/xdg-desktop-portal/src/xdp-documents.c`
- **Purpose:** Client-side integration with Documents portal: proxy init, document registration, document-path resolution.
- **Important symbols/config:** global `documents` proxy and mountpoint; `xdp_register_document`, `xdp_get_real_path_for_doc_id`, `xdp_resolve_document_portal_path`.
- **Dependencies:** Documents D-Bus API versions (feature branching for add/add_full/add_named_full), Unix FD passing, URI/path conversion.
- **Integration role:** Allows other portals to grant sandboxed file access via doc IDs and reverse-map doc paths to host paths.
- **Risks:** API-version branching complexity; permission grant fallback for older docs portal versions; assumptions in document-path heuristics.
- **Study notes:** For-save and non-save flows differ; permissions array includes `grant-permissions` and optional `delete`.

## `sources/desktop/xdg-desktop-portal/src/xdp-documents.h`
- **Purpose:** API declarations for documents proxy utilities.
- **Important symbols/config:** `XdpDocumentFlags`; init/register/resolve helpers.
- **Dependencies:** GIO + xdp types.
- **Integration role:** Imported by modules that need document portal interop.
- **Risks:** Flag combinations determine permission semantics; caller responsibility.
- **Study notes:** `xdp_resolve_document_portal_path` is safe “best effort” remap API.

## `sources/desktop/xdg-desktop-portal/src/xdp-main.c`
- **Purpose:** Daemon entrypoint: parse CLI flags, set environment/logging, own D-Bus name, run main loop, wire signal and lifecycle callbacks.
- **Important symbols/config:** options `--verbose`, `--replace`, `--version`; bus own callbacks; `XDG_DESKTOP_PORTAL_WAIT_FOR_DEBUGGER`; unsets `GTK_USE_PORTAL`, sets `GIO_USE_VFS=local`.
- **Dependencies:** GLib main loop/options/unix signal handling; `xdp-context`.
- **Integration role:** Process bootstrap and clean shutdown orchestration.
- **Risks:** Name-loss handling exits daemon (expected, but operationally important). Environment manipulation can affect child behavior if assumptions change.
- **Study notes:** `on_bus_acquired` does actual portal registration; startup failures terminate with non-zero exit.

## `sources/desktop/xdg-desktop-portal/src/xdp-method-info.c`
- **Purpose:** Lookup helper for method metadata table (generated elsewhere).
- **Important symbols/config:** `xdp_method_info_find(interface, method)` linear scan with interface block optimization.
- **Dependencies:** generated `xdp_method_info_get_all()` ordering assumptions.
- **Integration role:** Used in context authorization path to decide if method needs request object wrapping.
- **Risks:** Relies on table grouped by interface for early break optimization.
- **Study notes:** Missing metadata logs warning and defaults to request-needed behavior upstream.

## `sources/desktop/xdg-desktop-portal/src/xdp-method-info.h`
- **Purpose:** Declares method metadata struct and generated table accessors.
- **Important symbols/config:** `XdpMethodInfo {interface, method, uses_request, option_arg}`.
- **Dependencies:** generated C output from `generate-method-info.py`.
- **Integration role:** Shared contract for request/authorization behavior decisions.
- **Risks:** Generator/runtime mismatch can misclassify methods.
- **Study notes:** `option_arg` is present in schema though not used in shown lookup function.

## `sources/desktop/xdg-desktop-portal/src/xdp-permissions.c`
- **Purpose:** Permission store abstraction for portal permission reads/writes and tristate conversions.
- **Important symbols/config:** global `permission_store` proxy; `xdp_get_permission_sync`/`xdp_set_permission_sync`; conversion helpers `xdp_permissions_to_tristate` and reverse.
- **Dependencies:** `org.freedesktop.impl.portal.PermissionStore` D-Bus backend.
- **Integration role:** Core cross-portal persistence/decision substrate (USB, wallpaper, etc.).
- **Risks:** Incorrect permission string format handled with warnings and coerced to UNSET; backend availability required at context register time.
- **Study notes:** Lookup is per table + id + app-id key; writes use `set_permission_sync(..., TRUE, ...)` replace behavior.

## `sources/desktop/xdg-desktop-portal/src/xdp-permissions.h`
- **Purpose:** Public permission helper API.
- **Important symbols/config:** `XdpPermission` enum (`UNSET/NO/YES/ASK`), sync get/set APIs, init/get-store accessors.
- **Dependencies:** GIO, app-info, generated impl DBus header.
- **Integration role:** Included by portal modules requiring persisted decisions.
- **Risks:** Sync API can block if backend slow/unavailable.
- **Study notes:** `xdp_get_permissions_sync` exposes raw string-array layer for specialized callers.

