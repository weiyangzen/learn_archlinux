# Research: sources/desktop/gnome-control-center/panels/common/gnome-control-center.rules.in

Source group: `group-010033-5e67e367046d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/common/cc-timelike-entry.c`
- **Purpose:** Custom `GtkWidget` implementing `GtkEditable` for strict `HH:MM` input with keyboard-only editing and optional 12h/24h semantics.
- **Important symbols/config:** `CcTimelikeEntry` fields (`hour`, `minute`, `is_am_pm`, `is_am`, `minute_increment`); constants `SEPARATOR_INDEX=2`, `END_INDEX=4`, delayed emission via `EMIT_CHANGED_TIMEOUT=100`; signals `change-value` (action), `time-changed`; property `minute-increment` (`1..59`).
- **Dependencies:** GTK4 editable delegate APIs, key/event controllers, `GtkText`, Pango attrs (`tnum` feature), Graphene point math.
- **Integration role:** Core time-entry primitive used by higher-level time editors; enforces format, cursor behavior, spin via Up/Down, and exposes alignment helpers (`get_hours_and_minutes_midpoints`).
- **Risks:** Complex signal-block/unblock flow is fragile; behavior depends on exact cursor indices; `editable_insert_text_cb` has unusual 5-char template check logic; deferred `time-changed` may cause ordering surprises.
- **Study notes:** Validate 12h conversion edge cases (`12 AM/PM`), verify minute wrap behavior for increments not dividing 60, and trace consumers of `time-changed` for debounce assumptions.

## `sources/desktop/gnome-control-center/panels/common/cc-timelike-entry.h`
- **Purpose:** Public API for `CcTimelikeEntry`.
- **Important symbols/config:** Type macro `CC_TYPE_TIMELIKE_ENTRY`; constructors/getters/setters for time, AM/PM mode, `minute_increment`, midpoint query API.
- **Dependencies:** GTK/GObject type system.
- **Integration role:** Contract used by UI/editor widgets and panel code.
- **Risks:** API exposes mixed 12h/24h getters; callers must respect conversion semantics.
- **Study notes:** Cross-check caller expectations of `get_hour()` (always 24h output).

## `sources/desktop/gnome-control-center/panels/common/cc-ui-util.c`
- **Purpose:** Small focus-navigation helpers for vertical keynav propagation.
- **Important symbols/config:** `cc_util_keynav_propagate_vertical()`, `cc_util_keynav_propagate_up()`.
- **Dependencies:** GTK root/focus APIs.
- **Integration role:** Reused by widgets needing “bubble focus to window/root” behavior on up/down.
- **Risks:** Assumes root-level `child_focus` direction mapping is appropriate for all containers.
- **Study notes:** Review call sites in composite rows to ensure no focus loops.

## `sources/desktop/gnome-control-center/panels/common/cc-ui-util.h`
- **Purpose:** Declarations for keynav helpers.
- **Important symbols/config:** Two exported boolean helper signatures.
- **Dependencies:** GTK types.
- **Integration role:** Shared utility header for panel common widgets.
- **Risks:** None beyond caller misuse of direction enums.
- **Study notes:** Keep as minimal, no private state.

## `sources/desktop/gnome-control-center/panels/common/cc-util.c`
- **Purpose:** General string/date/time/app-name utilities for UI formatting and normalization.
- **Important symbols/config:** `cc_util_normalize_casefold_and_unaccent`, smart date/date-time formatters, duration-to-text, `.desktop` app-id display-name lookup, localized weekday name.
- **Dependencies:** GLib (`GDateTime`, UTF-8, i18n), GIO desktop app info.
- **Integration role:** Cross-panel formatting helper layer.
- **Risks:** `cc_util_get_smart_date()` labels future dates as “Today”; `"\%X"` format string is unusual and may indicate escaping confusion; locale-dependent outputs can affect tests.
- **Study notes:** Add/verify unit tests for future dates, DST boundaries, and accented-string normalization.

## `sources/desktop/gnome-control-center/panels/common/cc-util.h`
- **Purpose:** Public declarations for common formatting/normalization helpers.
- **Important symbols/config:** Exported function prototypes returning allocated strings.
- **Dependencies:** GLib types.
- **Integration role:** Shared utility contract across panels.
- **Risks:** Ownership is caller-frees; easy leak point if misused.
- **Study notes:** Document transfer semantics at call sites.

## `sources/desktop/gnome-control-center/panels/common/check-outlined-symbolic.svg`
- **Purpose:** Outlined circular checkmark symbolic icon asset (16x16).
- **Important symbols/config:** Hardcoded fill `#222222`; two paths (check + ring).
- **Dependencies:** Included via GResource icon prefix.
- **Integration role:** Action/confirmation visuals in GNOME Settings UI.
- **Risks:** Hardcoded color may reduce theme flexibility if not recolored by style pipeline.
- **Study notes:** Confirm symbolic recoloring behavior in runtime theme stack.

## `sources/desktop/gnome-control-center/panels/common/check-plain-symbolic.svg`
- **Purpose:** Plain checkmark symbolic icon.
- **Important symbols/config:** Single path, fill `#222222`.
- **Dependencies:** GResource packaging.
- **Integration role:** Lightweight confirmation/toggle icon.
- **Risks:** Same potential theming rigidity from explicit fill.
- **Study notes:** Compare usage contexts with outlined variant for consistency.

## `sources/desktop/gnome-control-center/panels/common/cog-wheel-symbolic.svg`
- **Purpose:** Settings gear symbolic icon.
- **Important symbols/config:** Complex single path, fill `#2e3436`.
- **Dependencies:** GResource packaging.
- **Integration role:** Represents configuration/actions across UI.
- **Risks:** Path complexity can be harder to maintain manually.
- **Study notes:** If icon updates are needed, prefer source vector tool chain rather than hand edits.

## `sources/desktop/gnome-control-center/panels/common/common.gresource.xml`
- **Purpose:** Declares bundled UI templates and symbolic icons for the common panel library.
- **Important symbols/config:** Two prefixes:
  - `/org/gnome/control-center/common` for `.ui` files.
  - `/org/gnome/Settings/icons/scalable/actions` for SVG action icons.
- **Dependencies:** `gnome.compile_resources`, blueprint-generated `.ui` files.
- **Integration role:** Central resource map consumed at runtime by GTK builders/icon lookups.
- **Risks:** Missing file entries or prefix mismatches break runtime resource loads.
- **Study notes:** Keep in sync with `meson.build` blueprint outputs and icon additions/removals.

## `sources/desktop/gnome-control-center/panels/common/cross-small-symbolic.svg`
- **Purpose:** Small close/cancel symbolic icon.
- **Important symbols/config:** Single path, fill `#222222`.
- **Dependencies:** GResource icon bundle.
- **Integration role:** Used for dismiss/remove affordances.
- **Risks:** Fixed color may conflict with themed symbolic rendering expectations.
- **Study notes:** Verify visual weight against other 16px action icons.

## `sources/desktop/gnome-control-center/panels/common/external-link-symbolic.svg`
- **Purpose:** External-link symbolic icon.
- **Important symbols/config:** Single compact path, fill `#222222`.
- **Dependencies:** GResource icon bundle.
- **Integration role:** Marks links/actions opening outside current context.
- **Risks:** Dense path at 16px can blur on some scale factors.
- **Study notes:** Check crispness under fractional scaling.

## `sources/desktop/gnome-control-center/panels/common/gnome-control-center.rules.in`
- **Purpose:** Polkit JavaScript rule template granting privileged actions to a configured group.
- **Important symbols/config:** Action allowlist (`locale1`, `ModemManager1`, `hostname1`, datetime configure); conditions `subject.local`, `subject.active`, `subject.isInGroup("@PRIVILEGED_GROUP@")`.
- **Dependencies:** Polkit runtime; Meson substitution for `@PRIVILEGED_GROUP@`.
- **Integration role:** Installed policy bridge enabling non-root control-center operations for privileged local users.
- **Risks:** Group-based broad allow can over-authorize if `privileged_group` is too permissive.
- **Study notes:** Audit deployment default for `privileged_group` and distro overrides.

## `sources/desktop/gnome-control-center/panels/common/gsd-device-manager.c`
- **Purpose:** UDev-backed input-device registry (`GsdDeviceManager`) and device model (`GsdDevice`) with signals and settings mapping.
- **Important symbols/config:**  
  - Device metadata props: name, node path, vendor/product IDs, type flags, dimensions, libinput group.  
  - Manager signals: `device-added`, `device-removed`, `device-changed` (declared).  
  - Type detection via udev properties (`ID_INPUT_*`).  
  - Singleton attachment to `GdkDisplay` (`gsd_device_manager_get`).
- **Dependencies:** GUdev, GDK (incl. Wayland node path API), GSettings schemas (`org.gnome.desktop.peripherals.*`), GLib object/signals.
- **Integration role:** Shared hardware-discovery backend for input-related panels/helpers.
- **Risks:** `lookup_device` duplicates node-path string and never frees it (leak path); `device-changed` signal declared but not emitted; settings path composition depends on vendor/product presence.
- **Study notes:** Verify behavior on non-Wayland backends, hotplug storms, and missing `ID_VENDOR_ID/ID_MODEL_ID`.

## `sources/desktop/gnome-control-center/panels/common/gsd-device-manager.h`
- **Purpose:** Public API/types for device and manager abstractions.
- **Important symbols/config:** `GsdDeviceType` bitflags; derivable class hooks (`list_devices`, `lookup_device`, device signals); getters/settings APIs.
- **Dependencies:** GDK/GIO/GObject headers.
- **Integration role:** Interface boundary for callers needing device introspection and presence checks.
- **Risks:** Flag combinations can be ambiguous if udev tags overlap.
- **Study notes:** Confirm consumers treat `GsdDeviceType` as bitmask, not enum singleton.

## `sources/desktop/gnome-control-center/panels/common/gsd-input-helper.c`
- **Purpose:** Convenience booleans for presence of key input device categories.
- **Important symbols/config:** `device_type_is_present()` wrapper over manager list query; exports `touchscreen_is_present`, `touchpad_is_present`, `mouse_is_present`, `pointingstick_is_present`.
- **Dependencies:** `gsd-device-manager`.
- **Integration role:** Simplifies panel conditional UI logic based on available hardware.
- **Risks:** Presence check allocates/list-walks each call; may be chatty if used frequently in UI refresh paths.
- **Study notes:** Consider caching/listening to manager signals if high-frequency callers exist.

## `sources/desktop/gnome-control-center/panels/common/gsd-input-helper.h`
- **Purpose:** Declarations for input-presence helper functions.
- **Important symbols/config:** Four exported `gboolean` checks.
- **Dependencies:** GLib/GDK type includes.
- **Integration role:** Minimal API for panel code gating UI sections.
- **Risks:** None significant.
- **Study notes:** Keep signatures stable for wide call-site use.

## `sources/desktop/gnome-control-center/panels/common/hostname-helper.c`
- **Purpose:** Converts human-friendly hostnames into static hostnames/SSIDs with validity and byte-length constraints.
- **Important symbols/config:** Pipeline helpers (`allowed_chars`, apostrophe/dash cleanup, FQDN validation); `pretty_hostname_to_static(pretty, for_display)`; `pretty_hostname_to_ssid` with `SSID_MAX_LEN=32`.
- **Dependencies:** GLib UTF-8, normalization, transliteration (`g_str_to_ascii`), i18n for fallback “Hotspot”.
- **Integration role:** Shared sanitization used by hostname/network UI paths.
- **Risks:** ASCII transliteration can collapse many scripts into empty/poor identifiers; FQDN acceptance bypasses later normalization; truncation for SSID is byte-based with UTF-8 boundary handling but still semantics-lossy.
- **Study notes:** Test non-Latin inputs, apostrophe-heavy names, and edge lengths around 32-byte SSID limit.

## `sources/desktop/gnome-control-center/panels/common/hostname-helper.h`
- **Purpose:** Public API for hostname/SSID transformation helpers.
- **Important symbols/config:** Two allocation-returning function declarations.
- **Dependencies:** GLib boolean type.
- **Integration role:** Used by hostname-related panels/services.
- **Risks:** Caller ownership/lifetime management required.
- **Study notes:** Add API docs for `for_display` behavior nuances.

## `sources/desktop/gnome-control-center/panels/common/info-outline-symbolic.svg`
- **Purpose:** Outlined information icon asset.
- **Important symbols/config:** Single path, fill `#222222`, 16px symbolic format.
- **Dependencies:** GResource icon bundle.
- **Integration role:** Used in info/help affordances (e.g., infobars/rows).
- **Risks:** Hardcoded fill/theming consistency considerations.
- **Study notes:** Confirm visual consistency with GNOME symbolic icon style.

## `sources/desktop/gnome-control-center/panels/common/meson.build`
- **Purpose:** Build orchestration for common panel code: enum generation, Blueprint compilation, resources, static libs, and polkit rule installation.
- **Important symbols/config:**  
  - `gnome.mkenums_simple` for `gsd-common-enums`, `cc-number-row-enums`, `cc-timelike-editor-enums`.  
  - Blueprint batch compile from `.blp` to `.ui`.  
  - `gnome.compile_resources` for `common.gresource.xml` (`c_name: cc_common`, `export: true`).  
  - Static libs: `widgets`, `language`, `device`; dependencies include `gudev`, `fontconfig`, `polkit_gobject_dep`.  
  - `configure_file` substitutes `@PRIVILEGED_GROUP@` into polkit rules.
- **Dependencies:** Meson GNOME module, Blueprint compiler, GLib/GTK stack, distro-provided deps.
- **Integration role:** Defines artifact boundaries consumed by the larger control-center build.
- **Risks:** `cc-util.c` appears in both `widgets` and `language` libs (intentional but duplicate code risk); resource/ui lists must stay synchronized with filesystem.
- **Study notes:** Track why both libs need `cc-util.c`; verify no ODR/link duplication issues in final link graph.

