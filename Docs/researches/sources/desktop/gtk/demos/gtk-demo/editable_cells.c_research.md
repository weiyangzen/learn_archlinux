# Research: sources/desktop/gtk/demos/gtk-demo/editable_cells.c

Source group: `group-010377-268290376ca6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/demos/gtk-demo/ducky.png`

- **Purpose**: Binary PNG asset used by the GTK demo suite (likely a visual resource for one of the demo views).
- **Important metadata visible from chunks**:
  - `IHDR` present with 8-bit RGBA (`color type 6`).
  - `pHYs` chunk indicates 2835 pixels/meter (72 DPI style metadata).
  - Embedded ICC profile (`iCCP`, “Photoshop ICC profile”).
  - `cHRM`, `IDAT`, and `IEND` chunks present.
- **Dependencies**: Loaded via GTK/GDK image stack (PNG decoding typically through GdkPixbuf/libpng in runtime/tooling paths).
- **Integration role**: Static UI/demo media artifact; no executable logic.
- **Risks**:
  - Binary/non-text file is hard to diff/review in source workflows.
  - Large embedded color/profile metadata can increase size.
- **Study notes**:
  - If this asset is packaged as a resource, check the corresponding `.gresource.xml`/build manifest entry.
  - If startup size matters, consider whether ICC/chromaticity metadata is necessary for this demo asset.

## FILE: `sources/desktop/gtk/demos/gtk-demo/editable_cells.c`

- **Purpose**: Demonstrates editable `GtkTreeView` cells using:
  - `GtkCellRendererCombo` (editable number),
  - `GtkCellRendererText` (editable product),
  - `GtkCellRendererProgress` (read-only “yummy” bar).
- **Key symbols/configuration**:
  - `Item` struct + global `GArray *articles` as backing state.
  - Column enums:
    - Items model: `COLUMN_ITEM_NUMBER`, `COLUMN_ITEM_PRODUCT`, `COLUMN_ITEM_YUMMY`.
    - Numbers model: `COLUMN_NUMBER_TEXT`.
  - `create_items_model()` seeds sample shopping data.
  - `create_numbers_model()` builds combo values `"0"`..`"9"`.
  - `editing_started()` sets combo row-separator callback (`separator_row`, separator at index 5).
  - `cell_edited()` writes edits back to both model and `articles`.
  - `add_item()` inserts below current row and focuses the new row.
  - `remove_item()` removes selected row from both model and `articles`.
  - `do_editable_cells()` builds/toggles demo window and widgets.
- **Dependencies**:
  - GTK (`gtk/gtk.h`) for widgets/models/renderers/signals.
  - GLib (`GArray`, `g_strdup`, `g_free`, `g_return_if_fail`, etc.).
  - C stdlib/string (`atoi`, basic C headers).
- **Integration role**:
  - Self-contained demo module in `gtk-demo`; not production data-model architecture.
  - Shows signal-driven model updates and editor customization.
- **Risks / gotchas**:
  - **Varargs column-type mismatch**: `gtk_list_store_new(NUM_ITEM_COLUMNS, ...)` and `gtk_list_store_new(NUM_NUMBER_COLUMNS, ...)` pass extra `GType` args beyond declared column count.
  - Global `articles` lifetime is unmanaged (no teardown/free path in this file).
  - `remove_item()` removes from `GArray` without freeing removed `product` string first.
  - `cell_edited()` uses `atoi()` with no validation; invalid input becomes `0`.
  - Model and `articles` are manually kept in sync; easy to desynchronize if logic changes.
- **Study notes**:
  - This is a useful pattern reference for `GtkCellRenderer::editing-started` customization.
  - For production, prefer one source of truth (model-only or object model) instead of parallel `GArray` + `GtkListStore`.
  - Add explicit cleanup (`g_array_set_clear_func` / free on destroy) if adapting this code outside demo context.

