# Research: sources/desktop/qtbase/tests/manual/examples/widgets/application/images/paste.png

Source group: `group-017108-ef9f2460ca0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/examples/widgets/application/images/copy.png`
- **Purpose:** Fallback PNG icon for the **Copy** action in the manual Qt Widgets application example.
- **Important symbols/config:** Used by `QIcon::fromTheme("edit-copy", QIcon(":/images/copy.png"))` in `createActions()`; packaged via `application.qrc` and `qt_add_resources(...)` (`PREFIX "/"`, resource path `:/images/copy.png`).
- **Dependencies:** Qt resource system (`.qrc` / `rcc`), `QIcon` theme lookup, `QAction` wiring in `MainWindow`.
- **Integration role:** Provides icon when system theme does not supply `edit-copy`; action appears in Edit menu + toolbar.
- **Risks:** If not listed in resource manifests, icon silently disappears; visual consistency depends on fallback art matching theme icons.
- **Study notes:** PNG metadata shows `32x32`, `8-bit RGBA`, non-interlaced, small asset (~1.3 KB), Adobe ImageReady software text chunk.

## `sources/desktop/qtbase/tests/manual/examples/widgets/application/images/cut.png`
- **Purpose:** Fallback icon for the **Cut** action.
- **Important symbols/config:** Referenced by `QIcon::fromTheme("edit-cut", QIcon(":/images/cut.png"))`; included in both `application.qrc` and CMake resource file list.
- **Dependencies:** Same icon/resource chain as `copy.png`; action is under `#ifndef QT_NO_CLIPBOARD`.
- **Integration role:** Used for Edit menu/toolbar Cut action when theme icon is unavailable.
- **Risks:** Clipboard-disabled builds exclude this path; missing resource entry gives empty fallback.
- **Study notes:** `32x32`, `8-bit RGBA`, non-interlaced, ~1.3 KB, Adobe ImageReady metadata.

## `sources/desktop/qtbase/tests/manual/examples/widgets/application/images/new.png`
- **Purpose:** Fallback icon for **New file** action.
- **Important symbols/config:** Used by `QIcon::fromTheme("document-new", QIcon(":/images/new.png"))`; declared in `.qrc` and CMake resources.
- **Dependencies:** Qt Widgets action creation (`QAction`, `QToolBar`, `QMenu`), Qt resource lookup.
- **Integration role:** File menu + toolbar icon fallback for `New`.
- **Risks:** If resource path changes without code update, fallback breaks; visual style may differ from system theme icons.
- **Study notes:** `32x32`, `8-bit RGBA`, non-interlaced, smallest file in set (~852 B), Adobe ImageReady metadata.

## `sources/desktop/qtbase/tests/manual/examples/widgets/application/images/open.png`
- **Purpose:** Fallback icon for **Open** action.
- **Important symbols/config:** Bound via `QIcon::fromTheme("document-open", QIcon(":/images/open.png"))`; included in `.qrc`/CMake resource list.
- **Dependencies:** Qt icon theme fallback mechanism and resource embedding.
- **Integration role:** File menu + toolbar Open action icon when theme lookup misses.
- **Risks:** Theme/fallback visual mismatch can make toolbar inconsistent; asset must stay in resource bundle.
- **Study notes:** `32x32`, `8-bit RGBA`, non-interlaced, ~2.1 KB, Adobe ImageReady metadata.

## `sources/desktop/qtbase/tests/manual/examples/widgets/application/images/paste.png`
- **Purpose:** Fallback icon for **Paste** action.
- **Important symbols/config:** Used by `QIcon::fromTheme("edit-paste", QIcon(":/images/paste.png"))`; action compiled only when clipboard support is enabled.
- **Dependencies:** Qt clipboard-capable build (`!QT_NO_CLIPBOARD`), resource system, action wiring.
- **Integration role:** Edit menu + toolbar Paste icon fallback.
- **Risks:** Compile-time clipboard exclusion means this asset is present but unused; missing resource entries cause null icon fallback.
- **Study notes:** `32x32`, `8-bit RGBA`, non-interlaced, ~1.6 KB, Adobe ImageReady metadata.

## `sources/desktop/qtbase/tests/manual/examples/widgets/application/images/save.png`
- **Purpose:** Fallback icon for **Save** action.
- **Important symbols/config:** Referenced by `QIcon::fromTheme("document-save", QIcon(":/images/save.png"))`; included in both qmake/CMake resource declarations.
- **Dependencies:** Qt resource system and icon-theme fallback behavior.
- **Integration role:** File menu + toolbar Save action fallback icon.
- **Risks:** This file is `128x128` while others are `32x32`; runtime downscaling may introduce softness or inconsistent stroke weight at toolbar sizes.
- **Study notes:** `128x128`, `8-bit RGBA`, non-interlaced, largest file (~2.7 KB), Adobe ImageReady metadata.

