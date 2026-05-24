# Research: sources/desktop/gnome-control-center/panels/wwan/gnome-wwan-panel.desktop.in

Source group: `group-010150-be9469b7948f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-apn-dialog.blp`
- **Purpose:** Blueprint UI for APN management dialog (list existing APNs, add/edit APN, optional LTE attach/EPS auth fields).
- **Important symbols/config:** `Stack apn_settings_stack` toggles list/edit views; header buttons (`back_button`, `add_button`, `save_button`) dispatch to C callbacks; validation driven by `changed` on `name_entry`/`apn_entry`.
- **Dependencies/integration:** Template-bound by `cc-wwan-apn-dialog.c`; uses `Gtk4` + `Adw1`; translatable labels via `_()`.
- **Risks/study notes:** `visible: bind lte_attach_combo.selected` relies on int→bool semantics (nonzero visible), which is compact but implicit; hidden global `CheckButton apn_radio_button` is a grouping hack used from C.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-apn-dialog.c`
- **Purpose:** Implements APN CRUD-ish UI logic and default-APN selection interaction.
- **Important symbols/config:** `CcWwanApnDialog`, internal row type `CcWwanApnRow`; callbacks for back/add/save/edit/activate; `cc_wwan_apn_dialog_row_new()` builds radio+labels+edit button row widgets.
- **Dependencies/integration:** Uses `CcWwanDevice` → `CcWwanData`; saves via `cc_wwan_data_save_apn()` and default selection via `cc_wwan_data_set_default_apn()` + `cc_wwan_data_save_settings()`.
- **Risks/study notes:** Save path is fire-and-forget (no async completion/error UI); LTE attach mode writes initial-EPS fields only when selected; no delete action in this dialog despite backend delete support.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-apn-dialog.h`
- **Purpose:** Public type/new-constructor declaration for APN dialog.
- **Important symbols/config:** `CC_TYPE_WWAN_APN_DIALOG`, `cc_wwan_apn_dialog_new(GtkWindow*, CcWwanDevice*)`.
- **Dependencies/integration:** GTK dialog type with device injection as construct-only property in `.c`.
- **Risks/study notes:** Minimal API surface; lifecycle and behavior are almost entirely template/callback driven in implementation.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-data.c`
- **Purpose:** Core WWAN data model for APNs, roaming/data-enabled state, APN priority, NM persistence/activation, and APN list synthesis from NM + mobile-provider DB.
- **Important symbols/config:** `CcWwanData`, `CcWwanDataApn`; priority constants for DNS/route metrics; async flows (`cc_wwan_data_save_apn`, `cc_wwan_data_save_settings`); initial-EPS auth mapping (`0..5`).
- **Dependencies/integration:** Heavy integration with `libmm-glib`, `NetworkManager`, `nma-mobile-providers`; consumed by device/page/dialog layers.
- **Risks/study notes:**  
  - APN list population is lazy and SIM/operator dependent; race/timing around operator code updates handled via notify callback.  
  - `cc_wwan_data_delete_apn()` behavior for provider-derived APNs is non-intuitive (can delete NM connection but still returns error/read-only semantics).  
  - Password getters pull NM secrets synchronously and may warn on failure.  
  - Large stateful object; key area for regressions is modified-flag handling and default/old-default transitions.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-data.h`
- **Purpose:** Public API for WWAN data/APN object operations.
- **Important symbols/config:** Priority enums (`LOW=1`, `HIGH=2`), APN getters/setters, save/delete/default/roaming/enabled APIs, initial-EPS APIs.
- **Dependencies/integration:** Shared contract used by dialogs, device page, and panel logic.
- **Risks/study notes:** API is broad; many setters only mark modified and require explicit save call.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-details-dialog.blp`
- **Purpose:** UI for read-only modem/network details.
- **Important symbols/config:** Two groups: “Modem Status” and “Device Details”; each row is `CcListRow`.
- **Dependencies/integration:** Backed by details dialog C code with dynamic label updates from `CcWwanDevice`.
- **Risks/study notes:** Pure presentation; correctness depends on device-property update callbacks.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-details-dialog.c`
- **Purpose:** Populates and updates modem details/status dialog.
- **Important symbols/config:** `cc_wwan_details_signal_changed_cb()`, `cc_wwan_details_update_network_status()`, hardware detail population in constructed().
- **Dependencies/integration:** Consumes `CcWwanDevice` getters and `notify::signal`.
- **Risks/study notes:** Own number row visibility toggles only at construction; if own numbers change later, dialog won’t reflect unless recreated.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-details-dialog.h`
- **Purpose:** Type and constructor declaration for details dialog.
- **Important symbols/config:** `CcWwanDetailsDialog` as `AdwDialog`; `cc_wwan_details_dialog_new(CcWwanDevice*)`.
- **Dependencies/integration:** Used from device page advanced settings activation.
- **Risks/study notes:** Simple wrapper header.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-device-page.blp`
- **Purpose:** Per-SIM/device settings page UI (no-SIM, SIM-locked, or full settings states).
- **Important symbols/config:** Main `Stack` with three views; rows for data toggle, roaming, network mode/name, APN, SIM lock, modem details, and SIM slot combo.
- **Dependencies/integration:** All interactions routed to callbacks in device-page C implementation.
- **Risks/study notes:** Visibility/sensitivity logic is delegated to C; template assumes callback consistency for state transitions.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-device-page.c`
- **Purpose:** Controller for one device page: toggle data/roaming, open dialogs, unlock SIM, update displayed state.
- **Important symbols/config:** `is_self_change` guard to avoid recursive switch callbacks; unlock prompt flow via GCR; dialog caching (`apn_dialog`, `network_mode_dialog`, etc.).
- **Dependencies/integration:** Bridges `CcWwanDevice` and `CcWwanData`; launches APN/mode/network/details/SIM-lock dialogs.
- **Risks/study notes:**  
  - Several operations are async fire-and-forget, minimal failure handling (errors mostly via device error toast path).  
  - SIM-slot labels use runtime strings (“Slot N [Operator/Empty]”); ordering assumes stable `cc_wwan_device_get_sim_slots()` semantics.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-device-page.h`
- **Purpose:** Public API for per-device page widget.
- **Important symbols/config:** Constructor, getter for bound device, setter for displayed SIM index.
- **Dependencies/integration:** Used by panel stack builder.
- **Risks/study notes:** Lightweight wrapper.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-device.c`
- **Purpose:** Device abstraction over ModemManager (+ optional NetworkManager link), exposing properties/actions used by UI.
- **Important symbols/config:** Properties (`operator-name`, `enabled-locks`, `has-data`, `network-mode`, `signal`, etc.); SIM PIN/PUK APIs; network mode/scan/register APIs; string formatting for mode/signal.
- **Dependencies/integration:** `libmm-glib`, optional `NetworkManager`, `polkit` for mode changes; feeds dialogs/pages/panel.
- **Risks/study notes:**  
  - Many async callbacks copy errors into `self->error`; UI depends on consistent notify propagation.  
  - `network_is_manual` is heuristic, not authoritative modem state.  
  - `cc_wwan_device_get_string_from_mode()` has large branching matrix, prime target for translation/logic drift.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-device.h`
- **Purpose:** Device API contract.
- **Important symbols/config:** `CcWwanState` enum, lock/PIN/network/APN linkage functions, SIM-slot APIs.
- **Dependencies/integration:** Central include for WWAN UI components.
- **Risks/study notes:** API exposes broad surface; callers must handle async result/finish patterns correctly.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-errors-private.h`
- **Purpose:** Internal mapping from MM mobile equipment errors to user-facing localized messages.
- **Important symbols/config:** `ErrorTable me_errors[]`; `cc_wwan_error_get_message(GError*)`.
- **Dependencies/integration:** Used for toasts and simplified UI error reporting (not public header).
- **Risks/study notes:** Static table may lag ModemManager error enums; mixed translated/non-translated literals in table.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-mode-dialog.blp`
- **Purpose:** UI for selecting modem network mode.
- **Important symbols/config:** `network_mode_list` + `_Set` action; row activation callback updates selection.
- **Dependencies/integration:** Backed by mode-dialog C that populates rows dynamically from supported mode mask.
- **Risks/study notes:** No inline explanatory text; correctness is in generated row labels and selected checkmark behavior.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-mode-dialog.c`
- **Purpose:** Builds/selects supported mode combinations and applies chosen mode.
- **Important symbols/config:** `CcWwanModeRow` holds `allowed/preferred`; static candidate mode matrix filtered by device support.
- **Dependencies/integration:** Uses `cc_wwan_device_get_supported_modes/get_current_mode/set_current_mode`.
- **Risks/study notes:** Candidate matrix is hardcoded; if modem capabilities evolve, options could be incomplete or oddly ordered.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-mode-dialog.h`
- **Purpose:** Type/new API for mode dialog.
- **Important symbols/config:** `cc_wwan_mode_dialog_new(GtkWindow*, CcWwanDevice*)`.
- **Dependencies/integration:** Opened from device page network settings.
- **Risks/study notes:** Minimal surface.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-network-dialog.blp`
- **Purpose:** UI for automatic vs manual operator selection and provider scan results.
- **Important symbols/config:** `automatic_row`, refresh button/spinner, `operator_list_box`, apply/cancel actions.
- **Dependencies/integration:** Controlled by network-dialog C scan/apply logic.
- **Risks/study notes:** Manual list shown only when automatic is off; async scan UX depends on spinner/sensitivity updates.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-network-dialog.c`
- **Purpose:** Handles operator scanning, row selection, and registration request submission.
- **Important symbols/config:** `CcWwanNetworkRow` stores `operator_code`; `search_cancellable`; `no_update_network` guard to avoid unwanted toggle feedback loops.
- **Dependencies/integration:** Uses device scan/register APIs and error helper for toast messages.
- **Risks/study notes:**  
  - Uses transient current-operator placeholder row before full scan.  
  - On scan failure it forces automatic mode and disables manual list, which can hide recoverability details.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-network-dialog.h`
- **Purpose:** Type/new API for network dialog.
- **Important symbols/config:** Constructor accepts parent window + device.
- **Dependencies/integration:** Used from device page.
- **Risks/study notes:** Thin declaration only.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-panel.blp`
- **Purpose:** Top-level WWAN panel UI container in GNOME Control Center.
- **Important symbols/config:** Header enable switch; main stack pages (`no-wwan-devices`, `airplane-mode`, `loading-page`, `device-settings`); per-device stack and optional data-SIM selector.
- **Dependencies/integration:** Bound to panel controller C; receives dynamic device pages.
- **Risks/study notes:** State complexity primarily in C (`main_stack` transitions and revealer logic).

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-panel.c`
- **Purpose:** WWAN panel orchestrator: discovers modems, creates/removes per-device pages, tracks active data SIM, handles airplane-mode interaction and panel visibility.
- **Important symbols/config:** Object stores (`devices`, `data_devices`, `data_devices_name_list`), command-line operation parsing (`show-device`), rfkill proxy properties, static init visibility probe.
- **Dependencies/integration:** Integrates ModemManager, NMClient, GNOME SettingsDaemon rfkill D-Bus, shell model/object storage.
- **Risks/study notes:**  
  - Multi-source state (MM + NM + rfkill + UI) can desync if callbacks race.  
  - Data-SIM priority switch updates APN priority on two devices via save-settings fire-and-forget.  
  - Static init hides/shows panel based on MM availability and supported device scan.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-panel.h`
- **Purpose:** Panel type declaration and static init hook.
- **Important symbols/config:** `cc_wwan_panel_static_init_func()` for startup visibility wiring.
- **Dependencies/integration:** Consumed by panel registration/bootstrap code.
- **Risks/study notes:** Minimal interface; behavior is in `.c`.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-sim-lock-dialog.blp`
- **Purpose:** UI flow for enabling/disabling SIM PIN lock and changing PIN.
- **Important symbols/config:** `button_stack` (`next`/`apply`), `pin_settings_stack` (`pin-settings`/`pin-entry`), PIN/new PIN/confirm entries with input filtering callbacks.
- **Dependencies/integration:** Drives SIM lock operations in dialog C.
- **Risks/study notes:** Input constraints are strict numeric PIN with 4–8 length; UX split across two stacked views.

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-sim-lock-dialog.c`
- **Purpose:** Implements SIM lock toggle/change PIN workflow.
- **Important symbols/config:** PIN validators (`cc_wwan_pin_entry_text_inserted_cb`, `cc_wwan_pin_entry_changed_cb`, `cc_wwan_pin_entered_cb`); operations call `enable_pin`, `disable_pin`, or `change_pin`.
- **Dependencies/integration:** Uses `CcWwanDevice` SIM lock APIs; shown from device page.
- **Risks/study notes:** Hides dialog before issuing async operations; no direct completion/error feedback in this class (relies on broader device error signaling).

### `sources/desktop/gnome-control-center/panels/wwan/cc-wwan-sim-lock-dialog.h`
- **Purpose:** Type/new API for SIM lock dialog.
- **Important symbols/config:** Constructor requires parent window and device.
- **Dependencies/integration:** Opened from advanced settings row.
- **Risks/study notes:** Thin declaration.

### `sources/desktop/gnome-control-center/panels/wwan/gnome-wwan-panel.desktop.in`
- **Purpose:** Desktop entry metadata for launching the WWAN panel.
- **Important symbols/config:** `Exec=gnome-control-center wwan`, icon, search `Keywords`.
- **Dependencies/integration:** Installed via Meson i18n merge; panel discoverability in shell/settings search.
- **Risks/study notes:** `NoDisplay=true` indicates internal settings panel entry rather than standalone app UX.

### `sources/desktop/gnome-control-center/panels/wwan/meson.build`
- **Purpose:** Build recipe for WWAN panel sources, blueprint compilation, resources, and desktop file install.
- **Important symbols/config:** `deps` include NM/gcr/polkit; blueprint batch compile; `gnome.compile_resources` with `wwan.gresource.xml`; static library appended to panel libs.
- **Dependencies/integration:** Ties UI `.blp` → generated `.ui` → gresource embedding; registers panel in control-center build.
- **Risks/study notes:** Build correctness depends on blueprint compiler availability and synchronized `ui_sources`/`gresource` lists.

### `sources/desktop/gnome-control-center/panels/wwan/wwan.gresource.xml`
- **Purpose:** Declares UI resource bundle paths used by template-based dialogs/pages/panel.
- **Important symbols/config:** Prefix `/org/gnome/control-center/wwan`; includes all generated `.ui` files with `xml-stripblanks`.
- **Dependencies/integration:** Loaded via `cc_wwan_get_resource()` and `g_resources_register()` in panel init.
- **Risks/study notes:** Missing entries here would break `gtk_widget_class_set_template_from_resource()` lookups at runtime.

