# Research: sources/desktop/gtk/gtk/print/gtkprintutilsprivate.h

Source group: `group-010605-c5dda602f28f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/print/gtkprintunixdialog.c`
- **Purpose:** Full Unix print dialog implementation (`GtkPrintUnixDialog`) for platforms without a native dialog, including printer discovery, per-printer option UI, page setup, and print settings round-trip.
- **Important symbols/configuration:**  
  `GtkPrintUnixDialog` struct state; property IDs (`PROP_PAGE_SETUP`, `PROP_PRINT_SETTINGS`, etc.); template resource `/org/gtk/libgtk/print/ui/gtkprintunixdialog.ui`; capability gating via `manual_capabilities | printer_capabilities`; async printer details flow (`request_details_tag`, `printer_details_acquired`); conflict detection (`schedule_idle_mark_conflicts`); preview drawing (`draw_page`); page-range parser (`dialog_get_page_ranges`).
- **Dependencies:** GTK/GObject/GIO/GDK/Pango/Cairo, internal print stack (`gtkprintbackendprivate.h`, `gtkprinteroptionwidgetprivate.h`, `_gtk_printer_get_options`, `_gtk_printer_mark_conflicts`), custom paper dialog, page thumbnail widget.
- **Integration role:** Core bridge between app-level `GtkPrintSettings`/`GtkPageSetup` and backend-specific `GtkPrinterOptionSet`. It loads backend printer models, reacts to selection/details/status, builds option pages/groups dynamically, and serializes dialog choices back to `GtkPrintSettings`.
- **Risks:**  
  `error_dialogs()` uses a nested `GMainLoop` to block on overwrite confirmation (reentrancy/complex event-order risk).  
  Custom option handling relies on internal/private option names (`gtk-*` keys), so backend contract drift can break UI behavior.  
  Manual memory ownership around synthesized `number_up_layout_*_option` choices is delicate and easy to regress.  
  Page range parsing is permissive and may accept ambiguous user input.
- **Study notes:** Follow with `gtkprintoperation-unix.c` for call-site behavior and response handling; inspect backend option key producers (e.g., CUPS backend) to understand which dynamic groups/options appear.

## FILE: `sources/desktop/gtk/gtk/print/gtkprintunixdialog.h`
- **Purpose:** Public Unix-print dialog API declaration and type macros.
- **Important symbols/configuration:**  
  Include guard policy enforces inclusion via `<gtk/gtkunixprint.h>`.  
  Type API: `GTK_TYPE_PRINT_UNIX_DIALOG`, cast/check macros.  
  Public methods cover page setup/current page/settings/manual capabilities/selection support/embed-page-setup/custom tab.  
  `GDK_AVAILABLE_IN_ALL` marks exported API availability.
- **Dependencies:** `<gtk/gtk.h>`, `gtkprinter.h`, `gtkprintjob.h`; GObject type system.
- **Integration role:** Stable external contract for applications using Unix print dialog directly.
- **Risks:** API exposes behavior controlled by private backend option conventions; callers may assume platform parity with native dialogs where behavior differs.
- **Study notes:** Cross-check each API with implementation side effects in `gtkprintunixdialog.c` (especially settings and capability methods).

## FILE: `sources/desktop/gtk/gtk/print/gtkprintutils.c`
- **Purpose:** Unit conversion helpers for print dimensions.
- **Important symbols/configuration:** `_gtk_print_convert_to_mm`, `_gtk_print_convert_from_mm`; conversion constants come from private header.
- **Dependencies:** `gtkprintutilsprivate.h`, `GtkUnit`.
- **Integration role:** Shared low-level conversion utility likely used by page/paper-size logic across print components.
- **Risks:** `GTK_UNIT_NONE` falls through to points conversion after warning, which is permissive but potentially semantically surprising.
- **Study notes:** Track all call sites to confirm whether `GTK_UNIT_NONE` can be user-visible or only internal fallback.

## FILE: `sources/desktop/gtk/gtk/print/gtkprintutilsprivate.h`
- **Purpose:** Private print-utils declarations/constants.
- **Important symbols/configuration:** `MM_PER_INCH` (`25.4`), `POINTS_PER_INCH` (`72`), prototypes for mm conversion helpers.
- **Dependencies:** `gdk/gdk.h`, `gtkenums.h` (`GtkUnit`).
- **Integration role:** Internal header shared within GTK print subsystem, not public API.
- **Risks:** Macros are global within includers; naming is generic but prefixed by file scope conventions.
- **Study notes:** Small but foundational; verify consistency with any duplicated conversion constants elsewhere in GTK.

## FILE: `sources/desktop/gtk/gtk/print/meson.build`
- **Purpose:** Build manifest for print subsystem sources/headers by platform.
- **Important symbols/configuration:**  
  `gtk_print_sources` always includes core print files (`gtkprintutils.c` included).  
  `os_unix` block adds Unix print dialog/backend/job sources and `subdir('backends')`.  
  `os_win32` block adds Win32 print sources and optional `HAVE_IPRINTDIALOGCALLBACK` feature detection.
- **Dependencies:** Meson conditionals, compiler symbol checks, backend subdir.
- **Integration role:** Defines which print stack is compiled into GTK on Unix vs Windows.
- **Risks:** Platform-conditional source drift can cause behavior mismatch; backend modules are loaded dynamically on Unix and may vary at runtime.
- **Study notes:** For runtime/backend behavior, inspect `print/backends/meson.build` and backend module list/loading expectations.

## FILE: `sources/desktop/gtk/gtk/print/paper_names.c`
- **Purpose:** Canonical static data for paper sizes: standardized name, dimensions string, display name, and preferred PPD mapping.
- **Important symbols/configuration:** `PaperInfo` struct; `standard_names[]` sorted-by-name table; `extra_ppd_names[]` for duplicate/alias PPD names.
- **Dependencies:** Translation marker macro `N_`; consumed by paper-size logic elsewhere.
- **Integration role:** Primary lookup dataset for paper name normalization and display/PPD interoperability.
- **Risks:** Manual sorted-table maintenance is error-prone; inconsistent alias updates can break PPD resolution.
- **Study notes:** Check consumer lookup/search code (likely in `gtkpapersize.c`) to understand required sort order and duplicate handling semantics.

## FILE: `sources/desktop/gtk/gtk/print/paper_names_offsets.c`
- **Purpose:** Generated compact representation of paper metadata (string pool + offset tables), replacing repetitive literals at runtime.
- **Important symbols/configuration:**  
  `paper_names[]` packed string blob; `standard_names_offsets[]` with name/display/ppd offsets and numeric width/height; `extra_ppd_names_offsets[]` alias mapping.  
  `#if 0` `NC_("paper size", ...)` block preserves translatable strings for extraction while remaining non-executable.
- **Dependencies:** Generated by `gen-paper-names` (not hand-authored).
- **Integration role:** Efficient runtime lookup backend for paper names and dimensions.
- **Risks:** Generated artifact can desync from source table if generation step is skipped; manual edits are fragile and likely overwritten.
- **Study notes:** Treat as derived data; modify `paper_names.c`/generator inputs, then regenerate rather than patching this file directly.

