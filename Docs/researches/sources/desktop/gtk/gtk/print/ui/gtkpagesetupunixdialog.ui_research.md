# Research: sources/desktop/gtk/gtk/print/ui/gtkpagesetupunixdialog.ui

Source group: `group-010609-dd7c2ce6388a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/print/ui/gtkpagesetupunixdialog.ui`

**Purpose**
- Declares the GTK Builder template for `GtkPageSetupUnixDialog` (a dedicated “Page Setup” dialog).
- Provides printer-targeted page setup controls: target printer, paper size, and orientation.

**Important symbols / configuration**
- Template root: `class="GtkPageSetupUnixDialog"` with `parent="GtkDialog"`, non-resizable, title “Page Setup”, CSS class `pagesetup`.
- Key controls:
  - `printer_combo` (`GtkDropDown`) with `notify::selected -> printer_changed_callback`.
  - `paper_size_combo` (`GtkDropDown`) with `notify::selected -> paper_size_changed`.
  - Orientation radio group implemented with grouped `GtkCheckButton`s:
    - `portrait_radio`, `reverse_portrait_radio`, `landscape_radio`, `reverse_landscape_radio`.
- Accessibility/UX wiring:
  - Mnemonics via `mnemonic-widget` (`_Format for`, `_Paper size`, `_Orientation` labels).

**Dependencies**
- GTK widget types: `GtkDialog`, `GtkBox`, `GtkGrid`, `GtkLabel`, `GtkDropDown`, `GtkCheckButton`.
- Runtime handlers expected in the owning implementation:
  - `printer_changed_callback`
  - `paper_size_changed`

**Integration role**
- Acts as a focused sub-dialog for page setup state that likely feeds/updates `GtkPageSetup` in print workflows.
- UI object IDs are the contract used by C code to bind models, set state, and react to user input.

**Risks**
- Multiple orientation buttons have `active=1` in UI markup; correctness depends on group resolution and runtime initialization order.
- If handler signatures or IDs drift from code, selections stop propagating.
- `paper_size_label` is empty in markup and must be populated dynamically; omission may reduce user clarity.

**Study notes**
- Compare this dialog’s paper/orientation controls with similar controls in `gtkprintunixdialog.ui` to understand shared vs. separate state paths.
- Trace `printer_changed_callback` / `paper_size_changed` in source to confirm model population and page setup mutation flow.

---

## `sources/desktop/gtk/gtk/print/ui/gtkprintunixdialog.ui`

**Purpose**
- Defines the full multi-tab `GtkPrintUnixDialog` UI for Unix printing: printer selection, range/copies, page setup/layout, job scheduling, and printer-option tabs.

**Important symbols / configuration**
- Template root: `class="GtkPrintUnixDialog"` (`GtkDialog`).
- Top-level dialog signals:
  - `notify::page-setup -> redraw_page_layout_preview`
  - `response -> error_dialogs`
- Core structure:
  - `GtkNotebook` tabs: `General`, `Page Setup`, `Job`, `Image Quality`, `Color`, `Finishing`, `Advanced`.
- Printer list:
  - `printer_list` (`GtkColumnView`) with inline `GtkBuilderListItemFactory` XML.
  - Binds to `GtkPrinter` properties (`icon-name`, `name`, `location`, `state-message`, `accepting-jobs`).
- Range/copies controls:
  - Radio group (`all_pages_radio`, `current_page_radio`, `selection_radio`, `page_range_radio`).
  - `page_range_entry` focus signal for selection behavior.
  - `copies_spin` with `copies_spin_adjustment` (1..999), collate/reverse toggles, thumbnail preview (`GtkPageThumbnail`).
- Page setup controls:
  - `duplex`, `pages_per_sheet`, `number_up_layout` (`GtkPrinterOptionWidget`), `page_set_combo`, `scale_spin` (`scale_spin_adjustment` 1..1000), paper/orientation controls.
  - `page_layout_preview` drawing area.
- Job controls:
  - Priority/billing widgets.
  - Print timing radios (`print_now_radio`, `print_at_radio`, `print_hold_radio`) + `print_at_entry`.
- Dynamic option pages:
  - Empty containers/grids (`image_quality_table`, `color_table`, `finishing_table`, `advanced_vbox`) for runtime-populated printer options.
- Conflict surfacing:
  - `conflicts_widget` action bar with warning icon/label.

**Dependencies**
- Standard GTK classes plus print-specific/custom classes:
  - `GtkPrinter`, `GtkPrinterOptionWidget`, `GtkPageThumbnail`.
- Strong dependency on runtime callbacks:
  - `redraw_page_layout_preview`, `error_dialogs`, `update_dialog_from_capabilities`,
    `update_page_range_entry_sensitivity`, `page_range_entry_focus_changed`,
    `update_collate_icon`, `update_number_up_layout`,
    `update_print_at_option`, `update_print_at_entry_sensitivity`.
- Depends on translation domain `gtk40` and translatable strings/comments for i18n.

**Integration role**
- Primary UI contract for print operations in GTK Unix backend.
- Bridges printer capability models/options into user-editable controls, then back into `GtkPrintSettings`/job attributes.
- Provides extension points (`extension_point`, dynamic tables/vbox) for capability-driven option injection.

**Risks**
- High coupling via widget IDs + callback names; refactors can silently break behavior if not updated in both UI and code.
- Dynamic pages are empty-by-default; failures in runtime population can leave tabs blank.
- Capability-sensitive controls (many initially `sensitive=0`) rely on update logic; missed updates can block valid features.
- Complex signal graph increases risk of state inconsistency (preview redraw, range sensitivity, print-at option parsing).

**Study notes**
- Trace callback implementations first; they define real behavior beyond static UI.
- Map each tab’s controls to print settings keys/capability queries to understand data flow.
- Verify how/when dynamic tables (`image_quality_table`, `color_table`, etc.) are populated and conflict detection is triggered.

