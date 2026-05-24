# Research: sources/desktop/gtk/gtk/print/gtkprintoperationpreview.h

Source group: `group-010604-221d50ac8d77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/print/gtkprintoperation.c`

**Purpose**  
Implements `GtkPrintOperation`, GTK’s high-level print workflow controller: dialog/preview/export orchestration, pagination/draw loop, status/error lifecycle, and signal/property plumbing.

**Important symbols/configuration**  
- Type + iface: `G_DEFINE_TYPE_WITH_CODE(... G_IMPLEMENT_INTERFACE(GTK_TYPE_PRINT_OPERATION_PREVIEW, ...))`.
- Core signals: `done`, `begin-print`, `paginate`, `request-page-setup`, `draw-page`, `end-print`, `status-changed`, `preview`, custom-widget signals.
- Core properties: page setup/settings, `n-pages`, `current-page`, `use-full-page`, `unit`, async/progress flags, export filename, selection flags, status fields, `n-pages-to-print`.
- Internal flow structs: `PrintPagesData` (page sequencing state), `PreviewOp` (preview surface/context state).
- Status transition helper: `_gtk_print_operation_set_status()`.
- Export path (if built with `CAIRO_HAS_PDF_SURFACE`): `run_pdf()` with `cairo_pdf_surface_*`.

**Dependencies**  
- GLib/GObject signal/property machinery and lifecycle.
- Cairo for rendering/surfaces (`cairo_show_page`, PDF surface handling).
- GTK print types: `GtkPrintContext`, `GtkPageSetup`, `GtkPrintSettings`.
- Platform backend hooks (`_gtk_print_operation_platform_backend_*`) for native dialog/preview integration.

**Integration role**  
This is the central runtime engine tying app callbacks (signals) to backend print facilities. It consumes `GtkPrintSettings`, drives page rendering (`common_render_page`), supports sync/async execution, and emits externally observable status/result events.

**Risks/edge cases**  
- Complex state machine (`page_drawing_state`, idle handlers, recursive main loop) is sensitive to ordering and cancellation races.
- Deferred drawing requires strict caller contract (`set_defer_drawing` then `draw_page_finish`).
- Range/clamping and number-up math are intricate; regressions likely in odd/even/reverse/collation combinations.
- Preview handling depends on caller setting a valid cairo context; missing context triggers fatal programmer error.
- Async behavior differs by platform (`#ifndef G_OS_WIN32` path).

**Study notes**  
Trace end-to-end in this order: `gtk_print_operation_run()` → `print_pages()` → `print_pages_idle()`/`prepare_data()` → `common_render_page()` → `draw_page_finish()` → `END_PRINT`/`DONE`. Then separately inspect preview (`preview_*`) and PDF export (`run_pdf`).

---

## FILE: `sources/desktop/gtk/gtk/print/gtkprintoperation.h`

**Purpose**  
Public API contract for `GtkPrintOperation`: enums, class vfunc/signal surface, error domain, and callable API.

**Important symbols/configuration**  
- Enums: `GtkPrintStatus`, `GtkPrintOperationResult`, `GtkPrintOperationAction`, `GtkPrintError`.
- Public class vfunc slots mirror runtime signals (`begin_print`, `paginate`, `draw_page`, `preview`, etc.).
- Public methods expose configuration + execution (`set_*`, `run`, `cancel`, `get_status*`, selection/page-setup helpers).
- Error domain macro: `GTK_PRINT_ERROR`.

**Dependencies**  
- Public GTK print headers: page setup, settings, context, preview.
- GObject type macros and ABI padding (`padding[8]`) for extensibility.

**Integration role**  
Defines what applications implement/connect to and what backends/runtime (in `.c`) must honor. It is the stable ABI/API layer for printing behavior.

**Risks/edge cases**  
- API allows only one run per operation instance (enforced in implementation).
- Async semantics are platform-dependent; callers must handle `IN_PROGRESS` + `done` signal.
- Header comment typo (`typs`) is doc-only but indicates older API text.

**Study notes**  
Map each public method to implementation in `gtkprintoperation.c` and verify which properties/signals it affects for lifecycle correctness.

---

## FILE: `sources/desktop/gtk/gtk/print/gtkprintoperationpreview.c`

**Purpose**  
Implements `GtkPrintOperationPreview` interface type registration and thin wrappers for preview operations.

**Important symbols/configuration**  
- Interface type registration: `gtk_print_operation_preview_get_type()`.
- Base init registers signals once: `ready`, `got-page-size`.
- Dispatch wrappers: `gtk_print_operation_preview_render_page`, `..._end_preview`, `..._is_selected`.

**Dependencies**  
- GType interface machinery.
- GTK marshallers for typed signal args.

**Integration role**  
Acts as the abstraction boundary for preview consumers/providers. `GtkPrintOperation` implements this interface and custom preview handlers call these wrappers to drive rendering/selection/end semantics.

**Risks/edge cases**  
- Wrappers assume iface methods are implemented; contract violations in implementers would fail at runtime.
- Signal setup happens in base init; incorrect reuse assumptions can cause confusion when debugging preview emission timing.

**Study notes**  
Read with `gtkprintoperationpreview.h` first, then see `gtkprintoperation.c`’s `preview_iface_*` methods for concrete behavior.

---

## FILE: `sources/desktop/gtk/gtk/print/gtkprintoperationpreview.h`

**Purpose**  
Declares the preview interface used by print operations and custom preview implementations.

**Important symbols/configuration**  
- Interface struct methods: `render_page`, `is_selected`, `end_preview`.
- Interface signals hooks: `ready`, `got_page_size`.
- Type/check/get-iface macros and public wrapper prototypes.

**Dependencies**  
- `GtkPrintContext`, `GtkPageSetup`, GObject interface ABI.

**Integration role**  
Defines the contract used in `GtkPrintOperation::preview` flows: caller receives preview object, checks page selection, renders pages, and must end preview.

**Risks/edge cases**  
- Misuse risk: forgetting `end_preview()` can leave operation unfinished.
- ABI stability relies on reserved slots; implementers must not repurpose them.

**Study notes**  
Key mental model: this is an interface API, not a standalone object; concrete behavior is supplied by `GtkPrintOperation`.

---

## FILE: `sources/desktop/gtk/gtk/print/gtkprintsettings.c`

**Purpose**  
Implements `GtkPrintSettings` as a portable key/value store for print preferences, with typed accessors and serialization.

**Important symbols/configuration**  
- Storage: `GHashTable *hash` in `_GtkPrintSettings`.
- Generic operations: `get/set/unset/has_key/foreach`, copy.
- Typed adapters: bool/int/double/length conversions, enum/string mappings (orientation, duplex, quality, page set/pages, number-up layout).
- Range parsing/formatting: `gtk_print_settings_get_page_ranges`, `...set_page_ranges`.
- Persistence: file/keyfile load/save (`KEYFILE_GROUP_NAME` default `"Print Settings"`).
- Variant serialization: `to_gvariant` / `new_from_gvariant` (`a{sv}` strings).

**Dependencies**  
- GLib hash tables, key files, variants, string utilities.
- GTK enums/types (`GtkPageOrientation`, `GtkPrintPages`, `GtkPaperSize`, etc.).
- Private conversion helpers from `gtkprintutilsprivate.h` for mm/unit conversions.

**Integration role**  
Shared configuration object passed into `GtkPrintOperation`; dialog/backends populate it, apps persist/reload it, and print engine reads specific keys to drive behavior.

**Risks/edge cases**  
- Numeric parsing uses `atoi`/`strtod` without strict validation; malformed values silently coerce/default.
- Page ranges parser accepts raw numbers; invalid ranges are handled later by operation logic.
- `set_resolution_xy` sets combined `resolution` from X only, which may hide asymmetric DPI intent.

**Study notes**  
For behavior debugging, follow key string constants in header and where `GtkPrintOperation` reads them (print pages, scale, reverse, number-up, ranges).

---

## FILE: `sources/desktop/gtk/gtk/print/gtkprintsettings.h`

**Purpose**  
Public declaration of `GtkPrintSettings` API and canonical key namespace for print settings interchange.

**Important symbols/configuration**  
- Core API: constructors/copy/load/save, generic typed getters/setters, foreach.
- Helper APIs for common print dimensions and options (printer, paper, duplex, quality, copies, ranges, resolution, media, etc.).
- Key constants: `GTK_PRINT_SETTINGS_*` (printer, orientation, paper, output uri/format, Win32 driver fields, etc.).
- `GtkPageRange` struct definition for range APIs.

**Dependencies**  
- GTK types (`GtkUnit`, `GtkPaperSize`, print enums), GLib error/keyfile/variant ecosystem.

**Integration role**  
Serves as the stable key contract between app code, GTK print UI/backend, and `GtkPrintOperation` runtime logic.

**Risks/edge cases**  
- Free-form key/value model is flexible but weakly typed; callers can store inconsistent strings.
- Some keys are backend/platform-specific (e.g., Win32 driver extras), reducing portability of persisted settings.

**Study notes**  
Treat this header as the authoritative schema. Cross-reference each key’s runtime use before changing defaults or serialization behavior.

