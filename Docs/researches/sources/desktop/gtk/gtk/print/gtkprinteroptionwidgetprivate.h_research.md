# Research: sources/desktop/gtk/gtk/print/gtkprinteroptionwidgetprivate.h

Source group: `group-010603-3620936d1b8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/print/gtkprinteroptionwidget.c`
**Purpose:** Implements `GtkPrinterOptionWidget` (`GtkBox` subclass) that renders and synchronizes one `GtkPrinterOption` into concrete controls (check, dropdown, entry, radio-like alternatives, file-save chooser, info label).  
**Important symbols/config:** `GtkPrinterOptionWidgetPrivate`, `PROP_SOURCE`, `CHANGED` signal, `FILENAME_LENGTH_MAX`, `construct_widgets()/update_widgets()/deconstruct_widgets()`, `trim_long_filename()`, `filter_numeric()`, `handle_combo_entry_change()`.  
**Dependencies:** GTK widgets (`GtkDropDown`, `GtkEntry`, `GtkCheckButton`, `GtkFileDialog`), GIO (`GFile`, `GFileInfo`), private print option internals (`gtkprinteroptionprivate.h` fields like `type/value/choices`), `GtkStringPair` model objects.  
**Integration role:** Used by print UI to bind printer backend option metadata to editable controls; exposes external label support for dialog layout and conflict icon visibility (`source->has_conflict`).  
**Risks:** Strong coupling to private `GtkPrinterOption` struct layout; async file dialog callback uses raw widget pointer/lifecycle assumptions; numeric filtering is locale-simplified; some value paths assume non-`NULL` strings and matched choices.  
**Study notes:** Signal block/unblock patterns prevent feedback loops; editable-combo path enforces type-specific constraints (int/real/passcode); mnemonic routing chooses whichever child control exists.

## `sources/desktop/gtk/gtk/print/gtkprinteroptionwidgetprivate.h`
**Purpose:** Private type/API declaration for `GtkPrinterOptionWidget`.  
**Important symbols/config:** Type macros, instance/class structs, `changed` virtual method, constructor/accessors (`set_source`, `get_value`, external label helpers).  
**Dependencies:** GTK core headers plus `gtkprinteroptionprivate.h`.  
**Integration role:** Internal contract between widget implementation and print dialog code.  
**Risks:** Private header exposes ABI-sensitive struct/class shape; relies on legacy type macros.  
**Study notes:** API is small; main behavior lives in `.c`.

## `sources/desktop/gtk/gtk/print/gtkprinterprivate.h`
**Purpose:** Private `GtkPrinter` internals and helper entry points for backend interaction.  
**Important symbols/config:** `_gtk_printer_get_options`, `_gtk_printer_mark_conflicts`, `_gtk_printer_get_settings_from_options`, `_gtk_printer_prepare_for_print`, `_gtk_printer_create_cairo_surface`, `gtk_printer_find`, plus private `GtkPrintJob` status setter exposure.  
**Dependencies:** `gtkunixprint.h`, printer option set private API, cairo surface creation path.  
**Integration role:** Bridges high-level print operation/job logic with printer backend-specific capabilities and option reconciliation.  
**Risks:** Internal-only functions mean tight coupling across print subsystem modules.  
**Study notes:** Key seam to trace when following “settings -> printer options -> spool surface” flow.

## `sources/desktop/gtk/gtk/print/gtkprintjob.c`
**Purpose:** Implements `GtkPrintJob` object lifecycle, spool source management, cairo output surface creation, status signaling, and job parameter getters/setters.  
**Important symbols/config:** Properties (`title/printer/settings/page-setup/track-print-status`), `status-changed` signal, `gtk_print_job_get_surface()`, `gtk_print_job_send()`, source setters (`set_source_file`, `set_source_fd`), many print parameter setters (ranges, copies, n-up, scale, rotate, collate, reverse).  
**Dependencies:** GLib/GObject, GIO channels, temp file APIs, cairo, printer/backend private hooks (`_gtk_printer_prepare_for_print`, `_gtk_printer_create_cairo_surface`, `gtk_print_backend_print_stream`).  
**Integration role:** Core data/transport object between `GtkPrintOperation` and backend stream submission.  
**Risks:** Setter APIs perform little validation (negative/invalid values possible); file descriptor ownership expectations in `set_source_fd` must be understood by caller; async completion behavior delegated to backend.  
**Study notes:** Constructor copies settings (intentional mutability isolation) and requires printer/settings/page_setup before `constructed` phase.

## `sources/desktop/gtk/gtk/print/gtkprintjob.h`
**Purpose:** Public Unix-print API for `GtkPrintJob`.  
**Important symbols/config:** Opaque `GtkPrintJob`, completion callback typedef, creation/getters, source selection (`file`/`fd`), surface retrieval, status tracking toggle, send call, and print-parameter accessors.  
**Dependencies:** Cairo, GTK print/printer headers, inclusion restricted via `gtkunixprint.h`/`GTK_COMPILATION`.  
**Integration role:** Stable public contract consumed by applications using low-level print job path.  
**Risks:** API exposes many mutable knobs with minimal guardrails; behavior details depend on backend implementation.  
**Study notes:** Pair with `.c` for lifecycle and ownership semantics.

## `sources/desktop/gtk/gtk/print/gtkprintoperation-portal.c`
**Purpose:** Implements print operation flow through XDG desktop portal (`org.freedesktop.portal.Print`) for sandboxed/portal-enabled environments.  
**Important symbols/config:** Portal constants, `PortalData`, `GtkPrintOperationPortal`, request path/token generation, `PreparePrint`/`Response`/`Print` DBus call chain, `portal_start_page/end_page/end_run`, `portal_job_complete`, `find_file_printer`.  
**Dependencies:** GDBus, Unix FD passing (`GUnixFDList`), GTK print operation internals, file-backend printer selection, cairo PDF/PS surface sizing hooks, `GtkFileLauncher` for preview.  
**Integration role:** Alternate backend path selected by Unix platform dispatcher when portal is required; converts portal-returned settings/page-setup into normal print execution.  
**Risks:** Multiple async stages with manual loop/signals increase race/lifecycle complexity; custom print widgets explicitly unsupported; depends on availability/shape of “file printer” backend.  
**Study notes:** Mirrors Unix backend flow but inserts portal consent + file handoff to portal print service.

## `sources/desktop/gtk/gtk/print/gtkprintoperation-portal.h`
**Purpose:** Declares portal-specific run and preview entry points.  
**Important symbols/config:** Sync/async run dialog APIs and preview launcher.  
**Dependencies:** `GtkPrintOperation` types and cairo surface type.  
**Integration role:** Called by Unix platform backend selector; not general public app surface.  
**Risks:** Thin header; correctness depends entirely on `.c`.  
**Study notes:** Good anchor for call graph from `_gtk_print_operation_platform_backend_*`.

## `sources/desktop/gtk/gtk/print/gtkprintoperation-private.h`
**Purpose:** Defines private state for `GtkPrintOperation` plus internal platform/context hooks.  
**Important symbols/config:** `_GtkPrintOperationPrivate` fields (status/error, settings/page setup, page selection, manual fallback flags, custom widget, backend hooks), `GtkPageDrawingState`, platform backend function prototypes, `_gtk_print_operation_set_status`, private `GtkPrintContext` helpers.  
**Dependencies:** Core print operation types and cairo surface interfaces.  
**Integration role:** Shared internal contract used by Unix/portal/Win32 implementations to plug start/end-page logic, preview, and dialog handling.  
**Risks:** Large mutable private state is error-prone; platform code must keep many fields consistent.  
**Study notes:** Central map for understanding how platform backends feed the common print engine.

## `sources/desktop/gtk/gtk/print/gtkprintoperation-unix.c`
**Purpose:** Unix(-like) print backend implementation: dialog handling, printer selection, preview launch, printing execution, page setup dialogs, and portal-vs-native routing.  
**Important symbols/config:** `GtkPrintOperationUnix`, `PrintResponseData`, `PrinterFinder`, `PageSetupResponseData`, `get_print_dialog()`, `finish_print()`, sync/async run functions, preview command substitution, printer discovery callbacks, platform dispatch wrappers (`_gtk_print_operation_platform_backend_*`).  
**Dependencies:** GTK Unix print/page-setup dialogs, print backends/modules, portal module, cairo PDF/PS, GModule, shell/app-launch APIs.  
**Integration role:** Primary non-Windows backend; orchestrates user dialog -> selected printer/settings -> `GtkPrintJob` surface/stream flow; delegates to portal backend when `gdk_display_should_use_portal(...)` is true.  
**Risks:** Recursive main loops and async callbacks can be reentrancy-sensitive; preview command comes from settings (command safety depends on source, though filenames are quoted); printer finder intentionally skips virtual printers in one path.  
**Study notes:** Compare `finish_print()` with portal variant to see shared manual-copy/n-up handling and where behavior diverges.

## `sources/desktop/gtk/gtk/print/gtkprintoperation-win32.c`
**Purpose:** Win32 print backend implementation with native `PrintDlgEx`/`PageSetupDlg`, DEVMODE/DEVNAMES translation, cairo win32 surfaces, and print status polling via spooler APIs.  
**Important symbols/config:** `GtkPrintOperationWin32`, extensive paper/orientation conversion helpers, `devmode_to_settings()`/`devmode_from_settings()`, run-with/without-dialog paths, COM-style `IPrintDialogCallback`, custom tab embedding (`create_application_page`/`pageDlgProc`), job polling (`STATUS_POLLING_TIME`, `win32_poll_status`).  
**Dependencies:** Win32 APIs (`windows.h`, printing/spooler calls), cairo-win32, GDK Win32 internals, GTK private helpers.  
**Integration role:** Platform-specific implementation of the same `_gtk_print_operation_platform_backend_*` hooks used by common print operation code.  
**Risks:** Large mapping tables can drift from OS capabilities; known TODOs include property-sheet template leak and incomplete preview resize/multipage handling; many global handle/error paths increase leak/regression surface.  
**Study notes:** Critical area for round-trip fidelity between GTK print settings and Windows DEVMODE fields.

