# Research: sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/themeapplicator.cpp

Source group: `group-012558-069518c7f32d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/cursortheme.cpp`
- **Purpose:** Implements common `CursorTheme` behavior: icon creation/caching and XFixes cursor naming helper.
- **Important symbols/config:**
  - `nominalCursorSize(int)` picks a “nice” cursor size below/near target icon size.
  - `icon()` caches `m_icon` via `createIcon()`.
  - `createIcon(int)` loads `sample()` cursor image, falls back to `"left_ptr"`.
  - `haveXfixes()` checks both compile-time (`HAVE_XFIXES`) and runtime X11/XFixes availability (`major >= 2`).
- **Dependencies:** Qt GUI (`QApplication`, `QStyle`, `QPixmap`), X11 Qt private API (`QX11Info`), optional XFixes/Xlib.
- **Integration role:** Base implementation reused by concrete themes (`XCursorTheme`) and model/UI code needing preview icons.
- **Risks:** Mutable icon cache is not synchronized; behavior is X11-centric; size heuristic is fixed/hardcoded.
- **Study notes:** Good example of layered fallback (`sample` -> `left_ptr`) and runtime feature probing.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/cursortheme.h`
- **Purpose:** Abstract interface + shared state for cursor themes used by model and preview UI.
- **Important symbols/config:**
  - Roles: `DisplayDetailRole`, `IsWritableRole`, `PendingDeletionRole`.
  - `CursorImage { image, hotspot, delay }` supports animated cursors.
  - Pure virtuals: `loadImage`, `loadImages`, `loadCursor`, `defaultCursorSize`.
  - Protected setters and `setName()` hashing (`m_hash = qHash(name)`).
- **Dependencies:** Qt containers/types, `<optional>`, `<chrono>`.
- **Integration role:** Contract between theme backends and UI/model (`PreviewWidget`, `CursorThemeModel`, `SortProxyModel`, applicator).
- **Risks:** Hash-based identity can theoretically collide; many getters return by value (copy cost).
- **Study notes:** Clean separation: metadata/state in base, loading logic in subclasses.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/previewwidget.cpp`
- **Purpose:** Renders cursor theme previews in QML (`QQuickPaintedItem`) and animates cursor on hover.
- **Important symbols/config:**
  - `cursor_names[]` defines preview set/order.
  - `PreviewCursor` stores loaded frames + bounding size + position.
  - `layoutItems()` wraps cursors using `padding`, `spacing`, width, and X11 DPR handling.
  - Hover logic switches widget cursor; animated cursors use `m_animationTimer`.
- **Dependencies:** Qt Quick/Painter stack, `KWindowSystem`, `CursorTheme`, `SortProxyModel`, optional X11 scaling path.
- **Integration role:** Visual inspector for selected theme/size from proxy/model.
- **Risks:**
  - `setTheme()` indexes `cursor_names[i]` up to `maximumCount` without clamping to array length.
  - Manual `new/delete` list lifecycle.
  - X11 DPR compensation path is specialized; behavior differs cross-platform.
- **Study notes:** Handles animated cursor frames via `delay`; preview drawing uses first frame only, animation appears on hover cursor.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/previewwidget.h`
- **Purpose:** Declares QML-exposed preview widget API/properties.
- **Important symbols/config:** Q_PROPERTY for `themeModel`, `currentIndex`, `currentSize`, `maximumCount`, `padding`, `spacing`; `refresh()` invokable.
- **Dependencies:** `QQuickPaintedItem`, `QTimer`, `QPointer`, `SortProxyModel`.
- **Integration role:** QML-facing control point for cursor preview behavior and layout tuning.
- **Risks:** `setUseLables(bool)` is declared but not shown implemented here; potential dead/legacy API.
- **Study notes:** Uses `QPointer` for model safety, but internal cursor list remains raw pointers.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/sortproxymodel.cpp`
- **Purpose:** Provides sorting behavior and role name mapping for theme list views.
- **Important symbols/config:**
  - Adds role name `"description"` for `DisplayDetailRole`.
  - `lessThan()` sorts by display name, then description tie-breaker.
  - `compare()` uses optional case-insensitive normalization + `localeAwareCompare`.
- **Dependencies:** Qt model framework, `CursorTheme` role constants.
- **Integration role:** UI-facing sorted projection over `CursorThemeModel`.
- **Risks:** Assumes comparable data is string-like; locale/case behavior may vary unexpectedly across locales.
- **Study notes:** Lightweight proxy; all theme ownership and mutation remain in source model.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/sortproxymodel.h`
- **Purpose:** Declares proxy model and inline helpers to access/manipulate underlying `CursorThemeModel`.
- **Important symbols/config:** `theme()`, `findIndex()`, `defaultIndex()`, `removeTheme()` map proxy<->source indices.
- **Dependencies:** `QSortFilterProxyModel`, `thememodel.h`.
- **Integration role:** Bridges view code to source model operations without exposing map calls everywhere.
- **Risks:** Inline helpers `static_cast` `sourceModel()` to `CursorThemeModel*` without runtime type check.
- **Study notes:** Assumes strict pairing with `CursorThemeModel`; misuse could cause UB.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/themeapplicator.cpp`
- **Purpose:** Applies selected cursor theme to running X11 session by rebinding standard cursor names.
- **Important symbols/config:**
  - Compile-time gate: `HAVE_XFIXES && XFIXES_MAJOR >= 2 && XCURSOR_LIB_VERSION >= 10105`.
  - Calls `runRdb(0)` to refresh X resources before cursor replacement.
  - Iterates Qt and X core cursor name lists, calling `XFixesChangeCursorByName(...)`.
- **Dependencies:** Xcursor/XFixes/X11, Qt X11 info, `CursorTheme`, KRDB helper.
- **Integration role:** Runtime “apply now” path used after theme selection, independent from model/listing.
- **Risks:**
  - Returns `true` even if `haveXfixes()` is false at runtime (no changes applied).
  - Per-cursor load failures are not surfaced.
- **Study notes:** This is X11-specific operational glue, not theme parsing/loading logic.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/themeapplicator.h`
- **Purpose:** Declares `applyTheme()` and expected success/failure semantics.
- **Important symbols/config:** API accepts nullable theme pointer and size hint.
- **Dependencies:** Forward declaration of `CursorTheme`.
- **Integration role:** Public entry point for theme application module.
- **Risks:** Header docs promise behavior that may be looser in implementation (runtime partial/no-op still can return true).
- **Study notes:** Keep implementation/doc parity in mind during refactors.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/thememodel.cpp`
- **Purpose:** Builds and maintains the list model of installed cursor themes from Xcursor search paths.
- **Important symbols/config:**
  - Roles expose description/writability/pending deletion.
  - `searchPaths()` derives from `XcursorLibraryPath()` (or legacy fallback/env), dedups, expands `~/`.
  - `insertThemes()` scans directories, skips duplicates by name hash, handles `"default"` specially, whitelists active/default themes.
  - `setData(...PendingDeletionRole...)` tracks deferred removals in `pendingDeletions`.
- **Dependencies:** Qt model/filesystem/regex/logging, KDE config/i18n/settings, Xcursor API, `XCursorTheme`.
- **Integration role:** Canonical source model for UI selection, sorting proxy, and theme removal/addition flows.
- **Risks:**
  - Identity checks are hash-only in some paths.
  - Hidden themes are silently dropped.
  - Comments indicate legacy/edge-case complexity around default/inherited themes.
- **Study notes:** Key behavior is “match Xcursor resolution order” to ensure UI choice mirrors actual runtime resolution.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/thememodel.h`
- **Purpose:** Declares `CursorThemeModel` public API for listing, finding, adding/removing, refreshing themes.
- **Important symbols/config:** `searchPaths()`, `defaultIndex()`, `pendingDeletions` state.
- **Dependencies:** `QAbstractListModel`, Qt string/container types, forward `CursorTheme`.
- **Integration role:** Core model consumed by proxy/view and management actions.
- **Risks:** Ownership is raw-pointer based (`QList<CursorTheme*>`); lifecycle correctness depends on explicit deletes.
- **Study notes:** Header still references older “two-column” wording, while implementation is `QAbstractListModel` with roles.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/xcursor.knsrc`
- **Purpose:** KNewStuff provider config for downloading/installing cursor themes.
- **Important symbols/config:**
  - `Categories=X11 Mouse Theme`
  - `InstallPath=.icons`
  - `Uncompress=subdir-archive`
  - `RemoveDeadEntries=true`
  - `AdoptionCommand=plasma-apply-cursortheme %f`
- **Dependencies:** KDE KNewStuff infrastructure, external apply command.
- **Integration role:** Connects online theme distribution to local install/apply pipeline.
- **Risks:** X11-centric category/install conventions; command availability is assumed.
- **Study notes:** Localization-heavy metadata; operational behavior driven by a few key keys above.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/xcursortheme.cpp`
- **Purpose:** Concrete `CursorTheme` backend using libXcursor/X11 for metadata, cursor images, and cursor handles.
- **Important symbols/config:**
  - Constructor sets name/path/writability, parses `index.theme`, discovers available `left_ptr` sizes.
  - `findAlternative()` maps Qt/nonstandard names to X core names or MD5-named cursor assets.
  - `defaultCursorSize()` computes size from `Xft.dpi` or screen geometry heuristic.
  - `loadImage/loadImages/loadCursor()` implement fallback and conversion to Qt types.
- **Dependencies:** KDE config/i18n, Qt image/types, Xcursor/Xlib, Qt X11 info.
- **Integration role:** Primary backend object instantiated by `CursorThemeModel`; also used by applicator via base API.
- **Risks:**
  - Wayland path is TODO (`loadCursor` returns `None`, default size fallback is fixed `32` off X11).
  - `loadImage()` returns early on null `QImage` before `XcursorImageDestroy`, causing a leak in that error path.
  - Static alternatives map init is global mutable state.
- **Study notes:** Strong example of compatibility bridging between Qt cursor names and Xcursor naming ecosystem.

### `sources/desktop/plasma-workspace/kcms/cursortheme/xcursor/xcursortheme.h`
- **Purpose:** Declares Xcursor-backed theme class API and internals.
- **Important symbols/config:** Overrides base loaders and size logic; stores `inherits`; private Xcursor load helpers.
- **Dependencies:** `cursortheme.h`, Qt hash/string, forward Xcursor structs.
- **Integration role:** Backend implementation unit behind generic `CursorTheme*` interfaces.
- **Risks:** Inheritance metadata exists but usage is external; correctness depends on caller behavior.
- **Study notes:** Minimal header surface; most policy/compat logic lives in `.cpp`.

