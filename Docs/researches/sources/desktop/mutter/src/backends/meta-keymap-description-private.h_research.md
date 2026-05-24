# Research: sources/desktop/mutter/src/backends/meta-keymap-description-private.h

Source group: `group-011624-d58d5b4da9a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/backends/meta-input-settings.c`
- **Purpose:** Central input-policy engine for Mutter. Watches GSettings and applies per-device runtime configuration (mouse, touchpad, trackball, pointing stick, keyboard, tablet, stylus, a11y).
- **Important symbols/config:** `MetaInputSettings` private state (`devices`, `mappable_devices`, `current_tools`, `two_finger_devices`), `KBD_A11Y_CHANGED` signal, many `update_*` handlers keyed by schema keys like `"speed"`, `"left-handed"`, `"tap-to-click"`, `"accel-profile"`.
- **Dependencies:** Clutter input APIs, GSettings schemas under `org.gnome.desktop.peripherals.*` and `org.gnome.desktop.a11y.keyboard`, optional `libwacom`, backend virtual methods (`MetaInputSettingsClass->set_*`).
- **Integration role:** Bridges persistent desktop settings + hotplug/tool-change events into backend-specific device programming; also handles tablet mapping/stylus settings and numlock persistence.
- **Risks:** `update_stylus_pressure()` has early returns after `g_settings_get_value()` without `g_variant_unref()` (leak paths); behavior precedence (edge vs two-finger scroll, touchpad-handedness follows mouse) is state-coupled and easy to regress.
- **Study notes:** Track flow `meta_input_settings_changed_cb` → `update_*`; map each GSettings key to specific backend vfunc to understand effective runtime behavior.

## `sources/desktop/mutter/src/backends/meta-keymap-description-private.h`
- **Purpose:** Private API for keymap description objects and ownership/locking semantics.
- **Important symbols/config:** `MetaKeymapDescriptionSource` (`RULES` vs `FD`), `MetaKeymapDescriptionOwner`, lock/unlock/reset-owner functions, constructor from sealed FD.
- **Dependencies:** public `meta-keymap-description.h`, `MetaSealedFd`, xkb types.
- **Integration role:** Contract layer used by keyboard/keymap management code to build xkb keymaps and track ownership of mutable keymap state.
- **Risks:** Locking API correctness is critical; misuse can silently break ownership arbitration.
- **Study notes:** Read alongside `.c` implementation; verify invariants expected by callers around owner transitions.

## `sources/desktop/mutter/src/backends/meta-keymap-description.c`
- **Purpose:** Implements boxed `MetaKeymapDescription` with two backing modes: xkb rules tuple or serialized keymap from sealed FD.
- **Important symbols/config:** `DEFAULT_XKB_RULES_FILE` (`evdev`), `DEFAULT_XKB_MODEL` (`pc105+inet`), `meta_keymap_description_create_xkb_keymap()`, owner/refcount handling.
- **Dependencies:** `xkbcommon`, `xkbregistry` (`rxkb`), `meta-keymap-utils` (`meta_create_xkb_context()`), `MetaSealedFd`.
- **Integration role:** Produces runtime `xkb_keymap` and optional display/short layout names for compositor keyboard stack.
- **Risks:** In provided code, `meta_keymap_description_lock()/unlock()` preconditions and behavior look inverted (unlock still refs owner and never clears lock); error path references `rules.rules` though constructor never sets it.
- **Study notes:** Audit owner state machine first; then validate name-derivation fallback paths (`display_names`/`short_names`) for FD-origin keymaps.

## `sources/desktop/mutter/src/backends/meta-keymap-utils.c`
- **Purpose:** Creates xkb context with deterministic include-path ordering.
- **Important symbols/config:** `meta_create_xkb_context()`, `XKB_CONTEXT_NO_DEFAULT_INCLUDES`, XDG config path injection (`$XDG_CONFIG_HOME/xkb` or `$HOME/.config/xkb`), then default include paths.
- **Dependencies:** `glib`, `xkbcommon`.
- **Integration role:** Shared utility used by keymap compilation code to honor per-user XKB overlays.
- **Risks:** Depends on environment variables; malformed/very long env paths are truncated by fixed buffer (bounded, but behavior may surprise).
- **Study notes:** Useful when debugging “custom symbols not found” issues.

## `sources/desktop/mutter/src/backends/meta-keymap-utils.h`
- **Purpose:** Small header exposing xkb-context helper.
- **Important symbols/config:** `struct xkb_context * meta_create_xkb_context (void);`
- **Dependencies:** `xkbcommon/xkbcommon.h`.
- **Integration role:** Common include for backend modules that compile keymaps.
- **Risks:** Minimal; API is tiny but global behavior-changing.
- **Study notes:** Treat as policy entry-point for xkb include paths.

## `sources/desktop/mutter/src/backends/meta-launcher.c`
- **Purpose:** Session/seat launcher integration with systemd-logind (session discovery, active-state tracking, VT switching, session control acquisition/release).
- **Important symbols/config:** `MetaLauncher` object, `session-active` property, fallback chain `XDG_SESSION_ID` → pid lookup → display session lookup, `meta_launcher_take_control()`.
- **Dependencies:** `sd-login`, generated `meta-dbus-login1` proxies, GLib/GDBus.
- **Integration role:** Backend gatekeeper for privileged session operations and active-session awareness.
- **Risks:** Environment and logind state variability can cause startup failures; greeter/display-session fallback heuristics may misclassify edge sessions.
- **Study notes:** Follow error logging in `get_session_proxy()` for real-world failure triage.

## `sources/desktop/mutter/src/backends/meta-launcher.h`
- **Purpose:** Public-ish launcher interface for backend code/tests.
- **Important symbols/config:** constructor, VT activation, active-state query, take-control, seat/session accessors.
- **Dependencies:** GObject, backend types.
- **Integration role:** Stable API boundary around logind/session plumbing.
- **Risks:** Callers must handle `NULL` seat/session and failed control acquisition.
- **Study notes:** `meta_launcher_get_session_proxy()` is test-exported; useful for integration tests/mocks.

## `sources/desktop/mutter/src/backends/meta-logical-monitor-private.h`
- **Purpose:** Internal definition/API for logical monitor abstraction (group of physical monitors sharing geometry/scale/transform).
- **Important symbols/config:** `MetaLogicalMonitor` fields (`rect`, `scale`, `transform`, `is_primary`), `MetaLogicalMonitorId`, CRTC iteration callback API.
- **Dependencies:** monitor manager/config/private monitor types, `meta/boxes.h`.
- **Integration role:** Core data model between config planning and renderer/output assignment.
- **Risks:** Internal struct exposure means tight coupling; field semantics must stay consistent with config manager.
- **Study notes:** Pair with `.c` to understand identity generation and update matching.

## `sources/desktop/mutter/src/backends/meta-logical-monitor.c`
- **Purpose:** Implements logical monitor lifecycle, monitor membership, identity, neighbor detection, and CRTC traversal.
- **Important symbols/config:** `generate_id()` (EDID-based or connector fallback), `meta_logical_monitor_update()` compatibility checks, `meta_logical_monitor_foreach_crtc()`.
- **Dependencies:** monitor manager/monitor/mode/output/crtc APIs.
- **Integration role:** Runtime representation used after config selection; links physical monitors to logical grouping and geometry.
- **Risks:** `meta_logical_monitor_update()` returns `FALSE` on several mismatches but partially rebuilds monitor lists; identity based on first monitor can be unstable across reorderings.
- **Study notes:** Neighbor checks are strict edge-adjacency; important for workspace navigation and placement logic.

## `sources/desktop/mutter/src/backends/meta-monitor-config-manager.c`
- **Purpose:** Builds, validates, stores, and history-tracks monitor configurations; computes CRTC/output assignments; generates switch/orientation presets.
- **Important symbols/config:** `MetaMonitorConfigManager`, `MetaMonitorsConfig`, `CONFIG_HISTORY_MAX_SIZE`, assignment pipeline (`find_unassigned_crtc` → `assign_monitor_crtc`), creation modes (linear/fallback/suggested/mirror/external/builtin), verification helpers.
- **Dependencies:** monitor manager/store/utils, CRTC/output/monitor mode APIs, backend lid/orientation state.
- **Integration role:** Central policy engine for display topology decisions and transition history; feeds low-level KMS assignment structures.
- **Risks:** Complex branching around scale/layout/rotation and reserved CRTCs; subtle regressions possible in mirror/common-mode and fallback-primary selection.
- **Study notes:** Start from `meta_monitor_config_manager_assign()` and `create_monitors_config()`; then inspect `meta_verify_*` invariants to understand accepted config space.

## `sources/desktop/mutter/src/backends/meta-monitor-config-manager.h`
- **Purpose:** Type/struct/function declarations for monitor config manager and monitor config objects.
- **Important symbols/config:** `MetaMonitorConfig`, `MetaLogicalMonitorConfig`, `MetaMonitorsConfigKey`, `MetaMonitorsConfig`, creation/assignment/verification APIs.
- **Dependencies:** private monitor/manager headers.
- **Integration role:** Shared contract for monitor configuration subsystems and tests.
- **Risks:** API evolution-sensitive; callers depend on struct fields directly in some internal code.
- **Study notes:** Use this header as canonical map of configuration object graph.

## `sources/desktop/mutter/src/backends/meta-monitor-config-migration.c`
- **Purpose:** Migrates legacy `monitors.xml` (v1 schema) into current `MetaMonitorsConfig` store format.
- **Important symbols/config:** custom GMarkup state machine (`ConfigParser`), legacy structs (`MetaLegacyMonitorsConfig`, `MetaOutputKey/Config`), tiled-monitor derivation, backup of user config.
- **Dependencies:** GIO file APIs, monitor config manager/store, monitor manager, geometry/transforms.
- **Integration role:** One-time compatibility bridge preserving user monitor layouts across schema generations.
- **Risks:** Parser is strict and partial (ignores unknown content with depth counting, limited transform/reflection support); tiled-monitor inference can fail for non-main tile/origin ambiguity; provided snippet shows possible API/flag drift vs manager header (worth reconciling in-tree).
- **Study notes:** Trace `meta_migrate_old_user_monitors_config()` → `load_config_file()` → `migrate_config()`; verify migration flag and `new_full()` signature against current branch before modifying.

