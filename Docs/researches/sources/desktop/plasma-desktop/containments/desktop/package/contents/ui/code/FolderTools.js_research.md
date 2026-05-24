# Research: sources/desktop/plasma-desktop/containments/desktop/package/contents/ui/code/FolderTools.js

Source group: `group-011773-a5c149fc981e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/containments/desktop/package/contents/ui/code/FolderTools.js`

**Purpose**
- Utility helpers for Plasma Folder View QML code: icon size lookup, keyboard navigation normalization, and drag payload type detection.

**Important symbols / configuration**
- `iconSizes`: ordered array mapping theme size indices to `Kirigami.Units.iconSizes` values, including scaled variants (`large*2`, `enormous*2`).
- `iconSizeFromTheme(size)`: returns `iconSizes[size]` directly (index-based lookup, no validation).
- `effectiveNavDirection(flow, layoutDirection, direction)`: remaps arrow keys based on:
  - `GridView.FlowLeftToRight` vs vertical flow.
  - `Qt.LeftToRight` vs RTL layout.
  - Converts logical arrows into effective movement arrows for current grid orientation.
- `isFileDrag(event)`: identifies acceptable drag content:
  - URL drags (`event.mimeData.hasUrls`)
  - Task Manager task URL MIME (`text/x-orgkdeplasmataskmanager_taskurl`)
  - Ark extract drag pair (`application/x-kde-ark-dndextract-service` + `...-path`).

**Dependencies**
- QML/JS runtime with `Kirigami.Units`, `Qt` arrow/layout enums, `GridView` flow enum, and drag `event.mimeData` API.
- KDE-specific MIME types for task manager and Ark integration.

**Integration role**
- Shared helper module likely imported by Folder View UI components to keep navigation/drag behavior consistent across desktop containment views.
- Encodes KDE/Plasma UX rules (RTL-aware navigation and nonstandard drag sources).

**Risks / edge cases**
- `iconSizeFromTheme`: out-of-range `size` yields `undefined`; caller must handle fallback.
- `effectiveNavDirection`: no default `return`; unknown `direction` returns `undefined`.
- `isFileDrag`: tightly coupled to exact MIME strings; format changes upstream can silently break detection.
- Assumes `event` and `mimeData` are present/valid.

**Study notes**
- Key logic to verify when debugging RTL keyboard behavior in Folder View.
- MIME checks document inter-component contracts (Task Manager and Ark drag-and-drop interoperability).
- Good candidate for unit-style JS tests around enum combinations and MIME permutations.

