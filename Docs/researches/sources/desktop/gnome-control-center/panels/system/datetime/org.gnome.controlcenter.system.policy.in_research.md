# Research: sources/desktop/gnome-control-center/panels/system/datetime/org.gnome.controlcenter.system.policy.in

Source group: `group-010099-f2ee1618bdd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/system/datetime/backward`
- **Purpose:** IANA backward-link data mapping legacy timezone names to canonical names.
- **Important symbols/configuration:** `Link TARGET LINK-NAME` rows; includes many historical aliases (`US/*`, `PRC`, `GMT0`, etc.).
- **Dependencies:** Parsed by `load_backward_tz()` in `tz.c` via GResource path `/org/gnome/control-center/system/datetime/backward`.
- **Integration role:** Normalizes old/system-reported timezone IDs so UI selection and lookup still succeed.
- **Risks:** Static snapshot can drift from upstream tzdb changes; malformed lines would reduce alias coverage.
- **Study notes:** Comments explain 1993 rename wave and special-cased UTC-ish names.

### `sources/desktop/gnome-control-center/panels/system/datetime/cc-datetime-page.blp`
- **Purpose:** Blueprint UI for the Date & Time panel and date/time edit dialogs.
- **Important symbols/configuration:** `CcDateTimePage` template; `datetime_dialog`; `timezone_dialog`; `network_time_switch`; `time_format_toggle_group`; `week_start_day_row`; `month_model/month_grid`.
- **Dependencies:** GTK4 + libadwaita widgets; callbacks bound to C functions (`list_box_row_activated`, `change_clock_settings_cb`, etc.).
- **Integration role:** Defines widget tree and signal wiring that `cc-datetime-page.c` binds and drives.
- **Risks:** Visibility/sensitivity is permission-bound; wrong bindings could hide key controls unexpectedly.
- **Study notes:** Month chooser is a popover/grid over `StringList` months; date row activation opens month picker.

### `sources/desktop/gnome-control-center/panels/system/datetime/cc-datetime-page.c`
- **Purpose:** Main controller logic for date/time/timezone settings, permissions, and system D-Bus calls.
- **Important symbols/configuration:** `CcDateTimePage`; schemas/keys (`org.gnome.desktop.interface`, `org.gnome.desktop.calendar`, `org.gnome.desktop.datetime`); polkit actions; `DEFAULT_TZ`; timedated proxy methods (`SetTime`, `SetTimezone`, `SetNTP`).
- **Dependencies:** GTK4/libadwaita, GSettings, Polkit, `timedated1` generated client, `cc-tz-dialog`, `cc-time-editor`, `date-endian`, gnome-wall-clock.
- **Integration role:** Syncs UI with settings and `org.freedesktop.timedate1`; enforces permission state; formats labels and locale-aware date ordering.
- **Risks:** `DEFAULT_TZ` mismatch noted by FIXME; `change_clock_settings_cb()` has two independent `if` branches (unexpected toggle name could leave `value` undefined); async failures are warning-only (no user-visible error flow).
- **Study notes:** Uses signal block/unblock heavily to prevent feedback loops; `on_timedated_properties_changed()` includes explicit invalidated-property refresh workaround.

### `sources/desktop/gnome-control-center/panels/system/datetime/cc-datetime-page.h`
- **Purpose:** Public type declaration for `CcDateTimePage`.
- **Important symbols/configuration:** `CC_TYPE_DATE_TIME_PAGE`, `G_DECLARE_FINAL_TYPE(..., AdwNavigationPage)`.
- **Dependencies:** libadwaita headers and GObject type system.
- **Integration role:** Enables panel type registration/instantiation in the control-center panel framework.
- **Risks:** Minimal; interface is intentionally thin.
- **Study notes:** No public methods exposed here, only type identity.

### `sources/desktop/gnome-control-center/panels/system/datetime/cc-month-row.blp`
- **Purpose:** List item UI for month selection popover entries.
- **Important symbols/configuration:** `Label` bound to `StringObject.string`; `select_image` visibility bound to `template.selected`; `SizeGroup` keeps checkmark column width stable.
- **Dependencies:** GTK4 + Adwaita blueprint.
- **Integration role:** Factory row template used by `month_grid` in `cc-datetime-page.blp`.
- **Risks:** Mostly presentation-only; wrong bindings would break selected-state affordance.
- **Study notes:** Placeholder bin prevents row text jitter when selection indicator toggles.

### `sources/desktop/gnome-control-center/panels/system/datetime/cc-tz-dialog.blp`
- **Purpose:** Blueprint UI for timezone selection dialog with search and empty state.
- **Important symbols/configuration:** `SearchBar/SearchEntry`; `Stack` with `empty_page` + `tz_page`; `ListView tz_view` using `cc-tz-row.ui` factory.
- **Dependencies:** GTK4/libadwaita and callback hooks into `cc-tz-dialog.c`.
- **Integration role:** Provides structure for searchable timezone list and activation behavior.
- **Risks:** Search UX depends entirely on filter callbacks and stack switching.
- **Study notes:** `single-click-activate: true` means immediate selection on click.

### `sources/desktop/gnome-control-center/panels/system/datetime/cc-tz-dialog.c`
- **Purpose:** Implements timezone picker model loading, filtering, selection, and dialog lifecycle.
- **Important symbols/configuration:** `CcTzDialog`; signal `tz-selected`; `match_tz_item()` tokenized UTF-8 casefold search; `cc_tz_dialog_set_tz()` canonicalized matching via `tz_info_get_clean_name()`.
- **Dependencies:** `tz.c` DB loader/utilities, `CcTzItem`, GTK list models (`GListStore`, `GtkSortListModel`, `GtkFilterListModel`, `GtkNoSelection`).
- **Integration role:** Supplies selected `TzLocation` back to page controller; owns searchable sorted timezone list.
- **Risks:** Full in-memory store of all zones is fine now but linear scans in `set_tz`; search split only by spaces; relies on resource/data correctness.
- **Study notes:** `map` override forces search entry visible/focused to avoid ESC-hidden search-bar issue.

### `sources/desktop/gnome-control-center/panels/system/datetime/cc-tz-dialog.h`
- **Purpose:** Public API for timezone dialog type and selection helpers.
- **Important symbols/configuration:** constructor `cc_tz_dialog_new()`, selection APIs `set_tz/get_selected_tz/get_selected_location`.
- **Dependencies:** libadwaita and `cc-tz-item.h`.
- **Integration role:** Interface consumed by `cc-datetime-page.c`.
- **Risks:** API returns internal object pointers; caller must respect ownership conventions.
- **Study notes:** Lightweight, focused surface.

### `sources/desktop/gnome-control-center/panels/system/datetime/cc-tz-item.c`
- **Purpose:** Per-timezone model object backing timezone list rows.
- **Important symbols/configuration:** readable props `country/name/offset/time/zone`; lazy `time` generation via `gnome_wall_clock_string_for_datetime`; `generate_city_name()` uses timezone translation domain.
- **Dependencies:** GSettings (`clock-format`), `GnomeWallClock`, `tz_info_from_location()`, country lookup in libgnome-desktop.
- **Integration role:** Bridges raw `TzLocation` into localized, display-ready list data.
- **Risks:** `DEFAULT_TZ` macro defined but unused; per-item `wall_clock` + settings listeners can be heavy with many items; translation split assumptions for zone names.
- **Study notes:** Offset formatting strips seconds and hides `UTC0000` suffix for cleaner display.

### `sources/desktop/gnome-control-center/panels/system/datetime/cc-tz-item.h`
- **Purpose:** Type declaration and constructor/accessor for timezone list item object.
- **Important symbols/configuration:** `cc_tz_item_new()`, `cc_tz_item_get_location()`.
- **Dependencies:** GObject and `tz.h`.
- **Integration role:** Shared contract for list view bindings and timezone retrieval.
- **Risks:** Minimal.
- **Study notes:** Keeps `TzLocation` reachable from UI selection.

### `sources/desktop/gnome-control-center/panels/system/datetime/cc-tz-row.blp`
- **Purpose:** Visual row template for each timezone entry in list view.
- **Important symbols/configuration:** binds to `$CcTzItem` properties (`name`, `country`, `zone`, `offset`, `time`); 3-column grid with metadata line.
- **Dependencies:** GTK4 blueprint and `CcTzItem` property notifications.
- **Integration role:** Human-readable representation used by `CcTzDialog` list factory.
- **Risks:** Long strings rely on ellipsizing; layout density may vary by locale.
- **Study notes:** Time label uses `numeric` + dim style; offset and zone shown together with bullet separator.

### `sources/desktop/gnome-control-center/panels/system/datetime/date-endian.c`
- **Purpose:** Detects locale date component ordering and converts it to enum.
- **Important symbols/configuration:** `date_endian_get_default()`, `date_endian_get_for_lang()`, parser over `nl_langinfo(D_FMT)`, `DEFAULT_ENDIANESS` fallback.
- **Dependencies:** libc locale APIs (`newlocale`, `uselocale`, `nl_langinfo`) + GLib.
- **Integration role:** Drives date row sorting in `cc-datetime-page.c` to match locale conventions.
- **Risks:** Parser is heuristic and ASCII-oriented; malformed/complex locale formats fall back to DMY.
- **Study notes:** Special-cases `%F` as YMD and supports alternate specifier prefixes (`O`, `-`, `E`).

### `sources/desktop/gnome-control-center/panels/system/datetime/date-endian.h`
- **Purpose:** Enum and function declarations for date endianness detection.
- **Important symbols/configuration:** `DateEndianess` values: `YMD/DMY/MDY/YDM`.
- **Dependencies:** Used by panel logic.
- **Integration role:** Shared contract between parser and UI sorter.
- **Risks:** Typo in enum spelling (`ENDIANESS`) is entrenched API naming.
- **Study notes:** Includes human-readable conversion API `date_endian_to_string()`.

### `sources/desktop/gnome-control-center/panels/system/datetime/gnome-datetime-panel.desktop.in`
- **Purpose:** Desktop entry metadata for Date & Time control-center panel.
- **Important symbols/configuration:** `Exec=gnome-control-center system datetime`; icon; hidden app (`NoDisplay=true`); search `Keywords`.
- **Dependencies:** Installed via Meson/i18n merge.
- **Integration role:** Makes panel discoverable/launchable via shell/search and control-center routing.
- **Risks:** Keyword quality affects discoverability; Exec args must stay aligned with panel ID/tag.
- **Study notes:** Marked GNOME-only and notification-capable.

### `sources/desktop/gnome-control-center/panels/system/datetime/meson.build`
- **Purpose:** Build/install orchestration for datetime panel assets, UI compilation, policy, D-Bus codegen.
- **Important symbols/configuration:** blueprint `batch-compile`; `gnome.gdbus_codegen` from `timedated1-interface.xml`; desktop/polkit `i18n.merge_file`; `subdir('po-timezones')`.
- **Dependencies:** Meson, blueprint compiler, GDBus codegen, gettext infra.
- **Integration role:** Produces `.ui`, generated timedated client sources, installs desktop/policy resources and timezone translations.
- **Risks:** Build breaks if blueprint or introspection XML drifts; policy/action filenames depend on `cappletname`.
- **Study notes:** Contains commented command recipe used to regenerate interface XML from live D-Bus.

### `sources/desktop/gnome-control-center/panels/system/datetime/org.gnome.controlcenter.system.policy.in`
- **Purpose:** Polkit policy defining authorization for changing date/time settings.
- **Important symbols/configuration:** action `org.gnome.controlcenter.datetime.configure`; default active auth `auth_admin_keep`; implied timedated actions list.
- **Dependencies:** Polkit and installed action XML path from Meson.
- **Integration role:** Enables privileged timedated operations through a single control-center permission gate.
- **Risks:** If imply list mismatches timedated requirements, UI permission state and operation success can diverge.
- **Study notes:** `allow_any` and `allow_inactive` are `no`, restricting non-active sessions.

### `sources/desktop/gnome-control-center/panels/system/datetime/timedated1-interface.xml`
- **Purpose:** D-Bus introspection spec for `org.freedesktop.timedate1` used to generate client bindings.
- **Important symbols/configuration:** properties `Timezone`, `LocalRTC`, `CanNTP`, `NTP`; methods `SetTime`, `SetTimezone`, `SetLocalRTC`, `SetNTP`.
- **Dependencies:** Consumed by `gnome.gdbus_codegen`.
- **Integration role:** Defines ABI contract that `cc-datetime-page.c` calls through generated `Timedate1` proxy.
- **Risks:** Stale XML vs runtime daemon interface can cause missing props/method mismatch.
- **Study notes:** `SetTime` expects UTC microseconds and includes interactive auth flag.

### `sources/desktop/gnome-control-center/panels/system/datetime/tz.c`
- **Purpose:** Core timezone database loader, alias normalization, and timezone utility operations.
- **Important symbols/configuration:** `tz_load_db()`, `load_backward_tz()`, `tz_info_get_clean_name()`, alias table, `TZ_DATA_FILE`, `base_offset_overrides`.
- **Dependencies:** zone tab file (`/usr/share/zoneinfo/zone.tab`), bundled `backward` resource, libc time APIs, GLib containers.
- **Integration role:** Supplies timezone locations and canonicalization used by timezone dialog and initial timezone mapping.
- **Risks:** `tz_info_from_location()` mutates process `TZ` env (global/thread-safety concern); parsing relies on tab format stability; alias table is manual and partial.
- **Study notes:** Backward-link hash maps aliases to canonical names, with UTC variants collapsed to `Etc/GMT`.

### `sources/desktop/gnome-control-center/panels/system/datetime/tz.h`
- **Purpose:** Public data structures and APIs for timezone DB/location/info utilities.
- **Important symbols/configuration:** `TzDB`, `TzLocation`, `TzInfo`; load/free/query APIs; `TZ_DATA_FILE`; autoptr cleanup macros.
- **Dependencies:** GLib.
- **Integration role:** Shared interface for `cc-tz-dialog.c` and `cc-tz-item.c`.
- **Risks:** Exposes struct fields publicly, so ABI-sensitive changes require care.
- **Study notes:** Includes cross-platform `__sun` zone table path handling.

