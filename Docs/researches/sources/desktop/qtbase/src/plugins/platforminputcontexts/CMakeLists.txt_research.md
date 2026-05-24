# Research: sources/desktop/qtbase/src/plugins/platforminputcontexts/CMakeLists.txt

Source group: `group-014546-2115015a6ae2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/CMakeLists.txt`

**Purpose**
- Defines conditional build inclusion for platform input context plugins in Qt Base.
- Controls whether `compose` and `ibus` plugin subdirectories are built.

**Important symbols / configuration**
- `QT_FEATURE_xkbcommon`: gate for keyboard/XKB-related support.
  - If enabled, `compose` is included.
- `TARGET Qt::DBus`, `UNIX`, `NOT MACOS`: extra gates for `ibus`.
  - `ibus` is only included when all are true in addition to `QT_FEATURE_xkbcommon`.

**Dependencies**
- `compose` depends on `xkbcommon` feature availability.
- `ibus` depends on:
  - `xkbcommon` feature
  - DBus target presence (`Qt::DBus`)
  - Unix platform
  - non-macOS environment

**Integration role**
- Acts as a top-level selector for platform input context plugin build graph.
- Ensures platform-specific/input-method-specific code is only compiled where valid.

**Risks / edge cases**
- Feature misconfiguration (e.g., `QT_FEATURE_xkbcommon` off) silently excludes plugins.
- Missing `Qt::DBus` target on Unix non-macOS excludes `ibus` even if expected.
- Platform condition may surprise maintainers expecting `ibus` on macOS.

**Study notes**
- This file is purely orchestration; implementation details live in `compose/` and `ibus/`.
- To debug missing plugin artifacts, inspect CMake feature summary and target availability (`Qt::DBus`) first.

