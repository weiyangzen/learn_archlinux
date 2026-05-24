# Research: sources/desktop/gnome-control-center/panels/printers/pp-ppd-selection-dialog.blp

Source group: `group-010073-35c4cf53b43c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-new-printer.c`
- **Purpose:** Implements `PpNewPrinter` add-flow orchestration: choose/install driver, create printer via cups-pk-helper DBus, then post-configure (enable/accept jobs, autoconfigure, page size, missing executables/packages).
- **Important symbols/config:** `PpNewPrinter` fields (name/device/PPD/window/cancellable), async chain callbacks (`printer_add_async_*`, `printer_configure_async`), PackageKit DBus constants, timeouts (`DBUS_TIMEOUT`, `DBUS_TIMEOUT_LONG`), `PCData`/`IMEData` state structs, match-level parser `get_ppd_item_from_output`.
- **Dependencies:** GLib/GObject/GTask, GDBus system/session buses, CUPS dest APIs, cups-pk-helper (`MECHANISM_BUS` via `pp-utils.h`), system-config-printer DBus (`SCP_*`), PackageKit modify/query interfaces, maintenance command wrapper.
- **Integration role:** Core backend path used when user adds a printer from UI/device discovery; bridges discovery metadata to actual CUPS printer creation and immediate readiness.
- **Risks:** Long callback chain is fragile; ownership of `self->ppd_name` gets overwritten without explicit free in some paths; `self->cancellable = g_object_ref (cancellable)` assumes non-NULL; partial failures often only log warnings; cancellation propagation across sub-steps is inconsistent.
- **Study notes:** Trace `pp_new_printer_add_async()` entry and success gate in `printer_configure_async_finish()`; verify bus/interface contracts in `pp-utils`; map how `PPDName` and `PPDList` are produced upstream.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-new-printer.h`
- **Purpose:** Public API for `PpNewPrinter` object and async add operation.
- **Important symbols/config:** `PP_TYPE_NEW_PRINTER`, `pp_new_printer_new`, `pp_new_printer_add_async`, `pp_new_printer_add_finish`.
- **Dependencies:** `gio/gio.h`, `glib-object.h`.
- **Integration role:** Used by higher-level printer-setup UI/controller code.
- **Risks:** Minimal API surface; caller must handle async completion and `GError`.
- **Study notes:** Check call sites for required properties before `add_async` (name/device uri/device id/ppd data).

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-options-dialog.blp`
- **Purpose:** Blueprint template for Printer Options window.
- **Important symbols/config:** `Adw.Window` with stack pages (`spinner-page`, `pp-options-page`), sidebar `TreeView` + `Notebook`, header button wired to `test_page_cb`, category selection callback.
- **Dependencies:** GTK4 + libadwaita template binding.
- **Integration role:** UI skeleton consumed by `PpOptionsDialog` class.
- **Risks:** Fixed size/non-resizable may constrain long option labels.
- **Study notes:** Match template IDs with bound children in `.c` class init.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-options-dialog.c`
- **Purpose:** Builds categorized printer options UI from IPP attributes + PPD options; supports test page printing.
- **Important symbols/config:** Category allowlists/disallowlists (must stay sorted for `bsearch`), `populate_options_real`, `ipp_option_add`, `ppd_option_add`, localization table `ppd_option_translations`, async triplet synchronization (`ppd_filename_set`, `destination_set`, `ipp_attributes_set`).
- **Dependencies:** GTK/libadwaita, CUPS/PPD APIs, `pp-utils` async helpers (`printer_get_ppd_async`, `get_named_dest_async`, `get_ipp_attributes_async`), `PpPrinter`, `PpMaintenanceCommand`, widget subclasses.
- **Integration role:** Dialog launched from printer entry “Printing Options”; renders editable option controls.
- **Risks:** Calls `ppdLocalize (ppd_file)` before null-check after `ppdOpenFile`; multiple async dependencies can race; temporary PPD file unlinking relies on callback order.
- **Study notes:** Validate grouping behavior by inspecting real-world PPDs; verify that hidden/empty tabs behavior matches UX expectations.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-options-dialog.h`
- **Purpose:** Declares `PpOptionsDialog` type and constructor.
- **Important symbols/config:** `PP_TYPE_OPTIONS_DIALOG`, `pp_options_dialog_new (printer_name, sensitive)`.
- **Dependencies:** `adwaita.h`, `pp-utils.h`.
- **Integration role:** Entry point for launching options dialog from printer row actions.
- **Risks:** Constructor expects valid printer name; sensitivity flag controls editability.
- **Study notes:** Review call sites for lifetime/parent-window handling.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-ppd-option-widget.c`
- **Purpose:** Per-PPD-option editor widget (switch/dropdown), with async write-back and refresh from live printer state.
- **Important symbols/config:** `PpPPDOptionWidget` state (`option`, `destination`, `ppd_filename`), `construct_widget`, change callbacks (`switch_changed_cb`, `dropdown_changed_cb`), `update_widget_real`.
- **Dependencies:** GTK, CUPS PPD structures, `pp-utils` async ops (`printer_add_option_async`, `get_named_dest_async`, `printer_get_ppd_async`).
- **Integration role:** Embedded into options dialog grids for each eligible PPD option.
- **Risks:** `ppdLocalize (ppd_file)` before null-check; repeated update path may churn temporary files and async requests; uses `notify::selected`/`notify::active` so signal blocking correctness is critical.
- **Study notes:** Verify option conflict indicator (`option->conflicted`) behavior and whether PICKMANY is adequately represented by single-selection dropdown.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-ppd-option-widget.h`
- **Purpose:** Declares `PpPPDOptionWidget` and constructor.
- **Important symbols/config:** `PP_TYPE_PPD_OPTION_WIDGET`, `pp_ppd_option_widget_new`.
- **Dependencies:** GTK, CUPS headers.
- **Integration role:** Factory API used by options dialog.
- **Risks:** Constructor can return `NULL` for unsupported option types/choices.
- **Study notes:** Caller must handle nullable widget.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-ppd-selection-dialog.blp`
- **Purpose:** Blueprint UI for manual driver/PPD selection dialog.
- **Important symbols/config:** spinner page + selection page, manufacturers/models treeviews, Select/Cancel buttons, `select_cb` and `cancel_cb` callbacks.
- **Dependencies:** GTK4 + libadwaita.
- **Integration role:** Frontend for user choosing manufacturer/driver when auto-selection is insufficient.
- **Risks:** Select button initially disabled; depends on selection callbacks for state.
- **Study notes:** Ensure treeview selection internal-child bindings align with `.c` handlers.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-ppd-selection-dialog.c`
- **Purpose:** Populates manufacturer/model lists from `PPDList`, handles user selection result callbacks.
- **Important symbols/config:** `PpPPDSelectionDialog` fields (`ppd_name`, `manufacturer`, `list`), selection changed handlers, `fill_ppds_list`, `select_cb/cancel_cb`, close-request override mapping window close to cancel.
- **Dependencies:** GTK/libadwaita, `pp-utils` types/helpers (`PPDList`, `ppd_list_copy`, `get_standard_manufacturers_name`).
- **Integration role:** Modal chooser in add-printer flows when explicit driver selection is needed.
- **Risks:** Ownership ambiguity in `pp_ppd_selection_dialog_set_ppd_list` (assigns pointer directly); no visible free of `self->list` in dispose; potential leak depending `PPDList` contract.
- **Study notes:** Audit `PPDList` ownership semantics in `pp-utils` to confirm leak/double-free risk.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-ppd-selection-dialog.h`
- **Purpose:** Public interface for PPD selection dialog.
- **Important symbols/config:** constructor, getters for selected PPD name/display name, setter for list replacement.
- **Dependencies:** `adwaita.h`, `pp-utils.h`.
- **Integration role:** Used by add-printer UI controller.
- **Risks:** Getter returns duplicated strings; caller owns return values.
- **Study notes:** Confirm whether `set_ppd_list` should copy/free list by convention.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-print-device.c`
- **Purpose:** Data model object for discovered print devices/printers.
- **Important symbols/config:** GObject properties for identity, URI, IDs, host/auth flags, acquisition method, network flag; `pp_print_device_copy`.
- **Dependencies:** GLib/GObject only.
- **Integration role:** Common transport object between discovery backends (e.g., Samba) and add-printer UI logic.
- **Risks:** Getter API returns mutable internal `gchar *` pointers (not `const`), increasing accidental mutation risk.
- **Study notes:** Search for property-based construction patterns and where acquisition method constants are interpreted.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-print-device.h`
- **Purpose:** Header for `PpPrintDevice` model and getters.
- **Important symbols/config:** `pp_print_device_new`, `pp_print_device_copy`, full getter set.
- **Dependencies:** `gio/gio.h`, `glib-object.h`.
- **Integration role:** Shared model API across discovery/add flows.
- **Risks:** Ownership semantics of returned strings are implicit (internal pointers).
- **Study notes:** Consider const-correctness audit in future cleanup.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-printer-entry.blp`
- **Purpose:** Blueprint template for printer row in printers list.
- **Important symbols/config:** labels for model/location/status, ink-level drawing area, jobs button, “View More” menu actions (`printer.options`, `printer.details`, `printer.default`, `printer.clean-heads`, `printer.remove`), error/restart section.
- **Dependencies:** GTK4 template/actions.
- **Integration role:** Primary list item UI shown in printers panel.
- **Risks:** Dense row with multiple dynamic states; label truncation/visibility toggles must be kept in sync with code.
- **Study notes:** Menu actions map directly to class-installed actions in `.c`.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-printer-entry.c`
- **Purpose:** Implements printer row behavior: status rendering, ink visualization, jobs count/dialog, maintenance actions, details/options dialogs, default/remove actions.
- **Important symbols/config:** `PpPrinterEntry` state, `InkLevelData`, supply bar drawing (`supply_levels_draw_cb`), update parser for CUPS options (`pp_printer_entry_update`), signals (`printer-changed`, `printer-delete`, `printer-renamed`), property actions.
- **Dependencies:** GTK/libadwaita, CUPS dest options, `PpPrinter`, `PpJobsDialog`, `PpDetailsDialog`, `PpOptionsDialog`, `PpMaintenanceCommand`, `pp-utils` printer setters/helpers.
- **Integration role:** Binds backend printer state to user-visible row and user actions in main printers list.
- **Risks:** `sanitize_printer_model` input not NULL-guarded; `self->printer_make_and_model` replaced without free on update; visibility toggles for model/location hide paths may not explicitly re-show; many async callbacks depend on object lifetime/cancellable cleanup.
- **Study notes:** Good file for UX-state regression testing (status reasons, stopped/offline handling, ink parsing, jobs button label updates).

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-printer-entry.h`
- **Purpose:** Public API for printer row widget.
- **Important symbols/config:** constructor, getters, update/jobs helpers, dialogs/authenticate entry points.
- **Dependencies:** GTK, CUPS.
- **Integration role:** Used by printers panel list controller.
- **Risks:** Caller must pass valid `cups_dest_t` snapshot and keep updates flowing.
- **Study notes:** Inspect caller refresh cadence to ensure UI remains current.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-printer.c`
- **Purpose:** Backend object wrapping printer-level operations: rename, delete, list jobs, print file.
- **Important symbols/config:** async APIs using `GTask`; DBus rename/delete via cups-pk-helper; thread workers for job enumeration and file printing; CUPS compatibility define for older versions.
- **Dependencies:** GLib/GIO, CUPS, IPP, `pp-utils` (`printer_rename` fallback), `PpJob`.
- **Integration role:** Service layer consumed by dialogs/entries for operational printer commands.
- **Risks:** `print_file_thread` continues after `dest == NULL` (no early return), risking NULL dereference/double task completion; `pp_printer_delete_sync` writes `*error` without checking caller passed non-NULL; cancellation in thread paths is partial.
- **Study notes:** Prioritize audit/fix of `print_file_thread` control flow; confirm fallback rename path thread safety and behavior on old cups-pk-helper.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-printer.h`
- **Purpose:** Declares `PpPrinter` API for rename/delete/jobs/print operations.
- **Important symbols/config:** async+finish pairs and sync delete variant.
- **Dependencies:** GIO/GObject, `pp-utils.h`.
- **Integration role:** Shared backend contract for printers panel components.
- **Risks:** Mixed sync/async API increases error-handling inconsistency if call sites differ.
- **Study notes:** Check which consumers use sync delete and whether UI thread blocking is possible.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-samba.c`
- **Purpose:** SMB discovery backend (`PpHost` subclass) that crawls SMB workgroups/servers/printer shares and emits `PpPrintDevice` entries, with optional auth prompting.
- **Important symbols/config:** `PpSamba` auth state (`username/password/waiting`), `SMBData`, synchronous libsmbclient auth callback bridge (`auth_fn` + idle signal `authentication-required` + polling loop), recursive `list_dir`, acquisition method tagging.
- **Dependencies:** libsmbclient, GLib/GTask/main context, `PpHost`, `PpPrintDevice`, `pp-utils` constants (allowed chars, acquisition method enums).
- **Integration role:** Network discovery source feeding add-printer workflow, especially SMB printers.
- **Risks:** Auth callback uses busy-wait polling (`g_usleep`) and shared mutable state; recursive traversal can be slow/deep; static mutex serializes all SMB scans (safe but throughput-limiting); credential handling lifecycle is sensitive.
- **Study notes:** Trace `authentication-required` signal consumers to understand credential UX; test cancellation and auth-cancel behavior on protected shares.

### FILE: `sources/desktop/gnome-control-center/panels/printers/pp-samba.h`
- **Purpose:** Public API for SMB host discovery class.
- **Important symbols/config:** constructor, async device discovery + finish, auth setter.
- **Dependencies:** `pp-host.h`, `pp-utils.h`.
- **Integration role:** Adapter used by discovery manager code to query SMB printers.
- **Risks:** Caller must coordinate credential retries via `pp_samba_set_auth_info`.
- **Study notes:** Verify signal contract (`authentication-required`) and expected timing with async discovery callbacks.

