# Research: sources/desktop/gtk/gtk/print/gtkprinteroptionsetprivate.h

Source group: `group-010602-7a632e360b13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/print/gtkcustompaperunixdialog.c`
- **Purpose:** Implements `GtkCustomPaperUnixDialog`, the Unix UI for creating/editing custom paper sizes and margins.
- **Important symbols/configuration:** `GtkCustomPaperUnixDialog` fields (`custom_paper_list`, `printer_list`, unit widgets), `_gtk_print_get_default_user_units()`, `_gtk_load_custom_papers()`, `gtk_print_load_custom_papers()`, local save/load paths (`~/.config/gtk-4.0/custom-papers`, legacy `~/.gtk-custom-papers`), async margin fetch via `details-acquired`.
- **Dependencies:** `GtkPageSetup`, `GtkPaperSize`, `GtkPrinter`, `GtkPrintBackend`, `GListStore/GListModel`, key-file persistence, `_gtk_print_convert_{to,from}_mm`.
- **Integration role:** Source of truth for user-managed custom sizes; feeds lists consumed by page setup dialog and paper-size APIs.
- **Risks:** String-based uniqueness for names can collide via localization/editing; file save ignores write errors; float equality/rounding through repeated conversions; async printer-detail signal lifecycle is easy to break if not disconnected.
- **Study notes:** Track `non_user_change` guards, `request_details_tag` cleanup, and the placeholder `"Margins from Printer…"` item semantics.

### `sources/desktop/gtk/gtk/print/gtkcustompaperunixdialog.h`
- **Purpose:** Declares the custom paper Unix dialog type and helper APIs.
- **Important symbols/configuration:** `_gtk_custom_paper_unix_dialog_new()`, `_gtk_print_get_default_user_units()`, `gtk_print_load_custom_papers()`, `_gtk_load_custom_papers()`.
- **Dependencies:** GTK object/type system; exported to print subsystem internals.
- **Integration role:** Public/internal entry points used by page setup dialog and paper-size enumeration.
- **Risks:** Contains internal-style functions (leading `_`) that are not stable API expectations.
- **Study notes:** Distinguish stable exported API from semi-private helpers when tracing callers.

### `sources/desktop/gtk/gtk/print/gtkpagesetup.c`
- **Purpose:** Core `GtkPageSetup` model (orientation, paper size, margins) plus serialization/deserialization.
- **Important symbols/configuration:** Internal storage in mm; `gtk_page_setup_set_paper_size[_and_default_margins]`, page vs paper width/height getters, key-file group `"Page Setup"`, variant conversion (`a{sv}`).
- **Dependencies:** `GtkPaperSize`, print unit conversions, `GtkPrintError` domain for parse failures.
- **Integration role:** Canonical page geometry object used by dialogs, print operations, and print context.
- **Risks:** Margin/page size arithmetic can go negative if margins exceed paper size; enum parsing from string silently maps unknown values to `0`; legacy key-file compatibility constraints.
- **Study notes:** Keep clear distinction: paper dimensions consider orientation only, page dimensions subtract print margins.

### `sources/desktop/gtk/gtk/print/gtkpagesetup.h`
- **Purpose:** Public API contract for `GtkPageSetup`.
- **Important symbols/configuration:** Constructors/copy, margin/orientation/paper/page getters-setters, file/keyfile/gvariant serialization functions.
- **Dependencies:** `GtkPaperSize`, `GtkUnit`, `GKeyFile`, `GVariant`.
- **Integration role:** ABI surface consumed by apps and GTK internals.
- **Risks:** Callers may confuse `set_paper_size` vs `set_paper_size_and_default_margins`.
- **Study notes:** Review docs around “print margins” vs application layout margins to avoid misuse.

### `sources/desktop/gtk/gtk/print/gtkpagesetupunixdialog.c`
- **Purpose:** Unix page setup dialog implementation with printer-aware paper choices and orientation UI.
- **Important symbols/configuration:** `GtkPageSetupUnixDialog` state stores (`page_setup_list`, `custom_paper_list`, `manage_papers_list`), special “Any Printer” and “Manage Custom Sizes…” entries, `common_paper_sizes[]`, `paper_size_changed()` behavior.
- **Dependencies:** UI template resource (`gtkpagesetupunixdialog.ui`), `GtkCustomPaperUnixDialog`, `GtkPrinter`/`GtkPrintBackend`, `GtkPrintSettings`.
- **Integration role:** Main Unix fallback page-setup UX; bridges printer capabilities, stored custom sizes, and resulting `GtkPageSetup`.
- **Risks:** Async printer detail callbacks plus changing selection can race logically; string compare on translated “Any Printer” is brittle; “manage custom sizes” sentinel relies on model identity checks.
- **Study notes:** Follow `internal_change` and `last_setup` logic to understand reentrancy and selection restoration.

### `sources/desktop/gtk/gtk/print/gtkpagesetupunixdialog.h`
- **Purpose:** Declares `GtkPageSetupUnixDialog` API.
- **Important symbols/configuration:** `new`, `set/get_page_setup`, `set/get_print_settings`.
- **Dependencies:** Unix print header gating (`__GTK_UNIX_PRINT_H_INSIDE__`).
- **Integration role:** Entry point for non-portable Unix print setup flow.
- **Risks:** Not cross-platform portable compared with high-level print operation flow.
- **Study notes:** Trace how `print_settings` field “format-for-printer” is propagated.

### `sources/desktop/gtk/gtk/print/gtkpagethumbnail.c`
- **Purpose:** Small widget showing a page number label, likely for preview UI elements.
- **Important symbols/configuration:** `GtkPageThumbnail` with `page-num` property, child `GtkInscription`, custom `size_allocate` placing label bottom-right.
- **Dependencies:** GTK widget lifecycle/property system.
- **Integration role:** Lightweight visual component for print/page UIs.
- **Risks:** Only textual number, no bounds/overflow strategy beyond `int`; manual allocate logic may need CSS/layout review in theme changes.
- **Study notes:** Property notification (`g_object_notify_by_pspec`) and queue draw behavior are straightforward.

### `sources/desktop/gtk/gtk/print/gtkpagethumbnailprivate.h`
- **Purpose:** Private type declaration/API for `GtkPageThumbnail`.
- **Important symbols/configuration:** `G_DECLARE_FINAL_TYPE`, ctor and page-number setter/getter.
- **Dependencies:** GTK type macros.
- **Integration role:** Internal header used by print preview-related internals.
- **Risks:** Private header stability is not guaranteed.
- **Study notes:** Simple wrapper; most behavior lives in `.c`.

### `sources/desktop/gtk/gtk/print/gtkpapersize.c`
- **Purpose:** Implements `GtkPaperSize` data model, standard-name lookup, locale defaults, and serialization.
- **Important symbols/configuration:** `PaperInfo` table lookup, parsing of self-describing names (`iso_a4_210x297mm` style), constructors from PWG/PPD/IPP/custom, default paper via locale/`nl_langinfo`, default margins, Unix custom-size inclusion via `_gtk_load_custom_papers()`.
- **Dependencies:** `paper_names_offsets.c`, print unit conversions, locale APIs, `GtkPageSetup` for custom paper loading.
- **Integration role:** Fundamental paper-size registry and conversion layer feeding page setup, dialogs, and printer backend flows.
- **Risks:** IPP name parsing block appears fragile (indexing around suffix checks); unknown names silently fall back to A4 with warning; locale heuristics are region-pattern based and limited.
- **Study notes:** Verify custom/IPP flags semantics (`is_custom`, `is_ipp`) when mapping backend-reported media.

### `sources/desktop/gtk/gtk/print/gtkpapersize.h`
- **Purpose:** Public API for `GtkPaperSize`.
- **Important symbols/configuration:** Standard name macros (`GTK_PAPER_NAME_A4`, etc.), constructors, dimension/margin/default APIs, key-file/gvariant helpers.
- **Dependencies:** `GtkUnit`, `GVariant`, `GKeyFile`.
- **Integration role:** ABI used broadly by app code and GTK print internals.
- **Risks:** API allows custom sizes with arbitrary dimensions; callers must enforce practical printer limits.
- **Study notes:** Name/display-name/PPD-name separation is key when interoperating with print drivers.

### `sources/desktop/gtk/gtk/print/gtkprint-win32.c`
- **Purpose:** Win32 utility conversions between GTK print-device struct and Windows `DEVNAMES`/printer APIs.
- **Important symbols/configuration:** `GtkPrintWin32Devnames`, UTF-16/UTF-8 conversion helpers, `GlobalLock/GlobalAlloc` handling, lookup from `OpenPrinterW` + `GetPrinterW`.
- **Dependencies:** Win32 spooler APIs and global memory handles.
- **Integration role:** Bridges GTK print settings with native Win32 print dialog/devmode structures.
- **Risks:** Minimal error-path checks around `GetPrinterW` calls; assumptions on valid `HGLOBAL`; memory ownership must stay exact.
- **Study notes:** Useful seam for platform bug triage in Windows print selection persistence.

### `sources/desktop/gtk/gtk/print/gtkprint-win32.h`
- **Purpose:** Declares Win32 print helper struct/functions.
- **Important symbols/configuration:** `GtkPrintWin32Devnames` and conversion/free APIs.
- **Dependencies:** `gdkwin32.h` types (`HGLOBAL` etc.).
- **Integration role:** Platform-specific helper interface for GTK print internals on Windows.
- **Risks:** Not portable; consumers must follow Win32 memory ownership rules.
- **Study notes:** Pair every alloc/conversion path with the matching free path.

### `sources/desktop/gtk/gtk/print/gtkprintbackend.c`
- **Purpose:** Base class implementation for print backends, backend module discovery/loading, printer list lifecycle, and auth prompt UI.
- **Important symbols/configuration:** Extension point `gtk-print-backend`, settings key `gtk-print-backends`, `GtkPrintBackendPrivate` printer store/status/auth buffers, signals (`printer-added`, `printer-list-done`, `request-password`, etc.), `gtk_print_backend_destroy()` cycle-break.
- **Dependencies:** GIO module system, GTK settings/module paths, concrete backends (`file`, optional CUPS/CPDB), `GtkPrinter`.
- **Integration role:** Central runtime hub connecting printer backends to dialogs, printer model objects, and print job streaming.
- **Risks:** Ref-cycle complexity between backend and printers; auth secrets handled in-process (explicit zeroing helps but remains sensitive); fallback virtual methods return empty defaults if backend incomplete.
- **Study notes:** Understand difference between `dispose` (drops printers to break cycles) and `finalize`.

### `sources/desktop/gtk/gtk/print/gtkprintbackendprivate.h`
- **Purpose:** Semi-private backend interface contract for alternate print backend modules.
- **Important symbols/configuration:** `GtkPrintBackendClass` vfunc matrix (printer details, options, margins, stream printing, password handling), extension point name constant, backend/printer helper APIs.
- **Dependencies:** Requires `GTK_PRINT_BACKEND_ENABLE_UNSUPPORTED`.
- **Integration role:** Plugin ABI between GTK core and backend implementations.
- **Risks:** Explicitly unsupported/stability-not-guaranteed; backend authors must implement critical vfuncs correctly or dialogs degrade.
- **Study notes:** Start backend debugging from this vfunc surface plus emitted signals.

### `sources/desktop/gtk/gtk/print/gtkprintcontext.c`
- **Purpose:** Implements `GtkPrintContext`, encapsulating cairo drawing state, page setup, DPI/unit scaling, orientation transforms, and Pango integration.
- **Important symbols/configuration:** `gtk_print_context_set_cairo_context()`, `_gtk_print_context_rotate_according_to_orientation()`, `_gtk_print_context_translate_into_margin()`, width/height getters respecting `use_full_page`, hard-margin storage/getter.
- **Dependencies:** `GtkPrintOperationPrivate`, cairo, Pango/Cairo.
- **Integration role:** Runtime drawing context passed to print operation callbacks (`draw-page`, etc.).
- **Risks:** Coordinate transforms depend on orientation ordering; comments indicate ambiguity around dpi axis semantics in landscape; callers must respect unit scaling.
- **Study notes:** Trace transform order (scale -> rotate/reverse -> margin translate) when debugging layout offsets.

### `sources/desktop/gtk/gtk/print/gtkprintcontext.h`
- **Purpose:** Public API for print drawing context access.
- **Important symbols/configuration:** cairo access, page geometry getters, DPI/hard-margin getters, Pango context/layout creators, preview-only `set_cairo_context`.
- **Dependencies:** cairo, Pango, `GtkPageSetup`.
- **Integration role:** App-facing bridge for rendering into print/preview surfaces.
- **Risks:** Misuse of preview-only setup API can desynchronize expected GTK-managed context state.
- **Study notes:** Width/height returned in current print operation unit-scaled space, not raw device pixels.

### `sources/desktop/gtk/gtk/print/gtkprinter.c`
- **Purpose:** Implements `GtkPrinter` object, printer metadata/state properties, backend delegation for printer capabilities/details/options, and global printer enumeration utilities.
- **Important symbols/configuration:** `GtkPrinterPrivate` flags (`has_details`, `accepts_pdf`, etc.), `details-acquired` signal, delegation methods (`gtk_printer_list_papers`, `gtk_printer_get_hard_margins`), `gtk_enumerate_printers()` with optional blocking loop, `gtk_printer_find()`.
- **Dependencies:** `GtkPrintBackend` vfuncs, printer option sets/jobs.
- **Integration role:** Per-printer façade consumed by dialogs and print operation plumbing.
- **Risks:** Async enumeration + backend status transitions can be subtle; string name matching is identity basis; many setters do not emit notify unless explicitly done.
- **Study notes:** Enumeration framework owns backend lifecycle and explicitly calls `gtk_print_backend_destroy()` to break cycles.

### `sources/desktop/gtk/gtk/print/gtkprinter.h`
- **Purpose:** Public API and capability flags for `GtkPrinter`.
- **Important symbols/configuration:** `GtkPrintCapabilities` flag enum, printer property/query APIs, enumeration callback type and function.
- **Dependencies:** cairo/GTK types, Unix print include guard.
- **Integration role:** App/backend contract for printer querying outside fully portable print APIs.
- **Risks:** Capability flags must stay synchronized with manual GFlags registration in `.c`.
- **Study notes:** `gtk_enumerate_printers(wait=TRUE)` can enter recursive loop; treat carefully in UI-thread code.

### `sources/desktop/gtk/gtk/print/gtkprinteroption.c`
- **Purpose:** Implements mutable printer option item model (`GtkPrinterOption`) with value/choices/conflict state and change signaling.
- **Important symbols/configuration:** `GtkPrinterOptionType`, `"value"` property, `gtk_printer_option_set()` validation for pick-one types (case-insensitive match), conflict helpers, choice allocation/copy helpers.
- **Dependencies:** GObject only (plus private struct definitions).
- **Integration role:** Building blocks for backend-provided printer settings UIs and conflict resolution.
- **Risks:** Option values are strings; type safety is logical, not enforced at compile time; invalid pick-one values are silently ignored.
- **Study notes:** `activates_default` is UI behavior metadata (enter key default activation), not option semantics.

### `sources/desktop/gtk/gtk/print/gtkprinteroptionprivate.h`
- **Purpose:** Semi-private declaration of `GtkPrinterOption` data and API for backend modules.
- **Important symbols/configuration:** Option groups (`ImageQuality`, `Finishing`), option type enum including password/passcode/file-save/info variants.
- **Dependencies:** Unsupported backend API guard macro.
- **Integration role:** Shared schema for backend option production and dialog rendering.
- **Risks:** ABI instability for third-party modules.
- **Study notes:** Direct struct field visibility means backend code can couple tightly to internals.

### `sources/desktop/gtk/gtk/print/gtkprinteroptionset.c`
- **Purpose:** Implements `GtkPrinterOptionSet`, a named collection of options with group queries and change propagation.
- **Important symbols/configuration:** Internal `GPtrArray` + `GHashTable`, `"changed"` signal, add/remove/lookup/foreach APIs, group extraction.
- **Dependencies:** `GtkPrinterOption`.
- **Integration role:** Container used by backend/printer option negotiation and print dialog panels.
- **Risks:** `add` path relies on name uniqueness; aliasing workaround (`#undef gtk_printer_option_set`) suggests namespace collision risk; lifetime correctness depends on signal disconnect in remove/finalize.
- **Study notes:** Group iteration functions are key for sectioned UI rendering of options.

### `sources/desktop/gtk/gtk/print/gtkprinteroptionsetprivate.h`
- **Purpose:** Semi-private header for `GtkPrinterOptionSet`.
- **Important symbols/configuration:** Struct with `array` and `hash`, function typedef `GtkPrinterOptionSetFunc`, APIs for grouped iteration and conflict clearing.
- **Dependencies:** Private printer option header and unsupported backend guard.
- **Integration role:** Backend-facing option-set manipulation contract.
- **Risks:** Internal container details exposed to unsupported consumers.
- **Study notes:** Prefer API functions over direct field access when extending code to reduce breakage risk.

