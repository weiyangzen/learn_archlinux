# Research: sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/dockwidgets/images/print.png

Source group: `group-017130-aa5b7885d1de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/dockwidgets/images/new.png`
- **Purpose:** Icon asset for the dockwidgets manual example; filename strongly suggests the “New” action.
- **Important symbols/configuration:** PNG with `IHDR` showing `32x32`, `8-bit`, color type `6` (RGBA). Contains `gAMA` and `tEXt Software=Adobe ImageReady`.
- **Dependencies:** Loaded through Qt image handling/resource usage (typically `QIcon`/`QPixmap` via file path or `.qrc`).
- **Integration role:** UI chrome asset used by manual test/example actions, not core runtime logic.
- **Risks:** Binary-only diffs are hard to review; metadata/tooling (`Adobe ImageReady`) may be legacy; accidental removal/rename breaks icon lookup paths.
- **Study notes:** Verify where this filename is referenced (likely action setup or resource file) and whether high-DPI variants are expected.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/dockwidgets/images/print.png`
- **Purpose:** Icon asset likely used for a “Print” action in the same dockwidgets example.
- **Important symbols/configuration:** PNG `32x32`, `8-bit RGBA`; includes `gAMA`; compressed pixel data in `IDAT`.
- **Dependencies:** Qt PNG decode support and correct resource/path binding.
- **Integration role:** Visual action affordance in manual UI testing flows.
- **Risks:** No semantic info in-file beyond filename; path coupling to code/resources can silently fail if renamed.
- **Study notes:** Cross-check action-to-icon mapping consistency with other toolbar/menu assets.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/dockwidgets/images/save.png`
- **Purpose:** Icon asset likely for a “Save” action.
- **Important symbols/configuration:** PNG `32x32`, `8-bit RGBA`; `IDAT` payload present; no visible `tEXt Software` chunk in provided bytes.
- **Dependencies:** Same Qt image/resource pipeline as sibling icons.
- **Integration role:** Part of the example’s action icon set; supports manual UX validation, not functional behavior.
- **Risks:** Inconsistent metadata/chunk profile versus sibling images can cause minor rendering differences across platforms; binary churn in VCS.
- **Study notes:** Validate packaging in example resource manifest and inspect for stylistic consistency with `new/print/undo`.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/dockwidgets/images/undo.png`
- **Purpose:** Icon asset likely for an “Undo” action.
- **Important symbols/configuration:** PNG `32x32`, `8-bit RGBA`; includes `gAMA` and `tEXt Software=Adobe ImageReady`.
- **Dependencies:** Qt image loader + resource/path references from the dockwidgets example.
- **Integration role:** Completes common editor-style action icon group for manual UI example coverage.
- **Risks:** Legacy authoring metadata; binary assets are opaque in code review; missing file causes runtime icon fallback/blank icon.
- **Study notes:** Confirm this file is included wherever the example bundles image assets (resource collection/install rules).

