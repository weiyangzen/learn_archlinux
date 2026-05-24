# Research: sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/logout/dummydata/screenGeometry.qml

Source group: `group-012678-93415a82eada`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/logout/dummydata/screenGeometry.qml`

**Purpose**
- Provides minimal dummy screen geometry data for the logout Look-and-Feel QML context.
- Specifically exposes a `width` value used by UI code that expects a screen-like object during preview/testing.

**Important Symbols / Configuration**
- `QtObject { property int width: 1024 }`
- Hardcoded width (`1024`) acts as a fallback/mock value; no height or other geometry fields are defined here.

**Dependencies**
- `import QtQuick`
- Uses only core QML type `QtObject`; no KDE-specific imports in this file.

**Integration Role**
- Located under `dummydata`, so it is intended for design-time/demo/mock data rather than real runtime screen probing.
- Likely consumed by logout QML components that bind to `screenGeometry.width` (or equivalent) when rendering previews.

**Risks / Limitations**
- Single fixed width may not reflect responsive edge cases.
- Missing additional geometry properties (e.g., `height`, DPI/scale) can hide layout issues in preview environments.

**Study Notes**
- If researching layout behavior, compare bindings in neighboring logout QML files to see exactly how this mock object is referenced.
- Validate whether other dummydata files provide complementary properties (height, user/session state) to understand full preview model completeness.

