# Research: sources/desktop/gtk/demos/gtk-demo/icons/16x16/actions/application-exit.png

Source group: `group-010387-deb1422fcc83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/demos/gtk-demo/icons/16x16/actions/application-exit.png`
- Purpose: Action icon asset for an “application exit/quit” command (inferred from filename and `actions/` path).
- Important symbols/configuration: PNG with `IHDR` 16x16, 8-bit, color type 6 (RGBA); contains `IDAT` + `IEND`.
- Dependencies: Any PNG-capable loader in GTK stack (typically `gdk-pixbuf` via icon/theme/resource loading).
- Integration role: Part of the GTK demo action icon set under `icons/16x16/actions`, likely consumed by demo UI elements that request named action icons.
- Risks: Binary-only review surface; no semantic metadata; fixed 16x16 may look soft when scaled on HiDPI.
- Study notes: Validate with `pngcheck`/`identify`; cross-check where this filename is mapped in demo resources/theme indices.

### `sources/desktop/gtk/demos/gtk-demo/icons/16x16/actions/document-new.png`
- Purpose: Action icon for “new document”.
- Important symbols/configuration: PNG `IHDR` 16x16, 8-bit RGBA (color type 6); `IDAT` compressed raster payload.
- Dependencies: GTK icon loading path and PNG decoding.
- Integration role: Small toolbar/menu icon candidate in document workflows inside gtk-demo.
- Risks: Hard to diff meaningfully in code review; potential visual inconsistency if adjacent action icons are from mixed styles.
- Study notes: Compare dimensions/format against sibling action icons to ensure consistent packing and rendering behavior.

### `sources/desktop/gtk/demos/gtk-demo/icons/16x16/actions/document-open.png`
- Purpose: Action icon for “open document”.
- Important symbols/configuration: 16x16 RGBA PNG (`IHDR` color type 6, bit depth 8).
- Dependencies: PNG decoder + icon lookup path.
- Integration role: Part of canonical document action triplet (`new/open/save`) in demo UI.
- Risks: If icon naming doesn’t match lookup keys, fallback icons may be used silently.
- Study notes: Trace icon-name resolution in gtk-demo source/resources to confirm this exact file is reachable.

### `sources/desktop/gtk/demos/gtk-demo/icons/16x16/actions/document-save.png`
- Purpose: Action icon for “save document”.
- Important symbols/configuration: PNG with `IHDR` 16x16, 8-bit RGBA; standard `IDAT/IEND`.
- Dependencies: Same GTK image pipeline as other action icons.
- Integration role: Completes common document action set; likely shown in toolbars/menus/buttons.
- Risks: 16x16-only source may not provide best quality on scaled environments if larger variants are absent.
- Study notes: Check for parallel sizes (`22x22`, `24x24`, scalable) in sibling directories to assess coverage.

### `sources/desktop/gtk/demos/gtk-demo/icons/16x16/actions/edit-copy.png`
- Purpose: Action icon for “copy”.
- Important symbols/configuration: 16x16 RGBA PNG (bit depth 8, color type 6).
- Dependencies: GTK icon theme/resource system and PNG loader.
- Integration role: Edit command icon in the demo’s standard clipboard action group.
- Risks: Accessibility risk if contrast is low at 16x16; binary updates are difficult to audit semantically.
- Study notes: Test rendered visibility at 100% and fractional scaling; verify disabled-state handling in UI code.

### `sources/desktop/gtk/demos/gtk-demo/icons/16x16/actions/edit-cut.png`
- Purpose: Action icon for “cut”.
- Important symbols/configuration: PNG `IHDR` indicates 16x16 RGBA, 8-bit channels.
- Dependencies: Same as other action icons.
- Integration role: Clipboard/edit action set entry for gtk-demo command surfaces.
- Risks: Potential style drift vs `copy`/`paste` if assets came from different icon packs or revisions.
- Study notes: Visual QA should evaluate trio consistency (`cut/copy/paste`) in one toolbar context.

### `sources/desktop/gtk/demos/gtk-demo/icons/16x16/actions/edit-paste.png`
- Purpose: Action icon for “paste”.
- Important symbols/configuration: 16x16, 8-bit RGBA PNG (`IHDR` color type 6).
- Dependencies: PNG decode + icon discovery by path/name.
- Integration role: Third member of clipboard action trio in demo interactions.
- Risks: Filename/path coupling can break if resource manifests are renamed without updates.
- Study notes: Confirm packaging/install scripts include this asset and preserve relative path.

### `sources/desktop/gtk/demos/gtk-demo/icons/16x16/actions/go-home.png`
- Purpose: Navigation action icon for “home”.
- Important symbols/configuration: PNG with 16x16 RGBA layout (standard chunk flow).
- Dependencies: GTK icon loading and rendering stack.
- Integration role: Navigation-related control icon in demo components that expose location traversal.
- Risks: Ambiguity if multiple “home” icon names exist across themes; may resolve to theme override.
- Study notes: Check whether gtk-demo uses explicit file resources or freedesktop icon-name lookup precedence.

### `sources/desktop/gtk/demos/gtk-demo/icons/16x16/actions/go-up.png`
- Purpose: Navigation action icon for “up one level”.
- Important symbols/configuration: 16x16 RGBA PNG with standard `IHDR/IDAT/IEND`.
- Dependencies: PNG decode and icon rendering in GTK widgets.
- Integration role: Companion navigation icon to `go-home`, likely used in file/location demos.
- Risks: Directional semantics can be locale-sensitive in some UX contexts; tiny size limits clarity.
- Study notes: Validate visual meaning in RTL/localized UI flows if demo supports them.

### `sources/desktop/gtk/demos/gtk-demo/icons/16x16/actions/process-stop.png`
- Purpose: Action icon for “stop/cancel process”.
- Important symbols/configuration: PNG uses indexed color (color type 3) with `PLTE` palette and `tRNS` transparency chunk; 16x16.
- Dependencies: PNG decoder must handle palette + transparency correctly.
- Integration role: Distinct from RGBA siblings; likely optimized legacy-style small icon for stop action.
- Risks: Palette-based icon can show slight color/alpha differences versus true RGBA assets; editing pipeline may be less straightforward.
- Study notes: If modernizing assets, consider converting to RGBA for consistency, but verify no size/regression constraints first.

