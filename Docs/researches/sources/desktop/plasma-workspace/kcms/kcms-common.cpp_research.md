# Research: sources/desktop/plasma-workspace/kcms/kcms-common.cpp

Source group: `group-012543-5882d35f2d1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/CMakeLists.txt`

**Purpose**
- Top-level build wiring for Plasma Workspace KCMs (System Settings modules) under `kcms/`.

**Important symbols/configuration**
- Unconditional subdirs: `krdb`, `desktoptheme`, `icons`, `style`, `lookandfeel`, `colors`, `autostart`, `region_language`, `notifications`, `nightlight`, `nighttime`, `users`, `soundtheme`, `wallpaper`, `componentchooser`.
- Conditional gates:
  - `if(KF6UserFeedback_FOUND)`: enables `feedback`.
  - `if(WITH_X11 AND X11_Xcursor_FOUND)`: enables `cursortheme`.
  - `if(FONTCONFIG_FOUND)`: enables `kfontinst`; plus nested `if(WITH_X11)` enables `fonts`.

**Dependencies**
- Build-time feature toggles depend on presence of KF6 UserFeedback, X11/Xcursor, and Fontconfig.

**Integration role**
- Central feature matrix for which KCM modules are compiled into the workspace build, based on platform/dependency availability.

**Risks**
- Behavior divergence across builds/platforms due to conditional compilation.
- X11-specific font/cursor paths remain legacy (explicit TODO indicates technical debt for Xcursor dependency).

**Study notes**
- For missing KCMs at runtime, check these CMake conditions first.
- Map each subdirectory to its own `CMakeLists.txt` for deeper dependency/installation behavior.

---

## `sources/desktop/plasma-workspace/kcms/kcms-common.cpp`

**Purpose**
- Provides a shared helper to broadcast KCM-triggered global setting changes over D-Bus.

**Important symbols/configuration**
- `notifyKcmChange(GlobalChangeType changeType, int arg)`.
- Emits signal:
  - Object path: `"/KGlobalSettings"`
  - Interface: `"org.kde.KGlobalSettings"`
  - Signal name: `"notifyChange"`
- Arguments sent: `{changeType, arg}`.

**Dependencies**
- Qt D-Bus runtime (`QDBusMessage`, `QDBusConnection::sessionBus()`), declarations from `kcms-common_p.h`.

**Integration role**
- Decouples KCM modules from low-level D-Bus signal construction; standardizes how setting changes are announced to listeners.

**Risks**
- No explicit error handling/check on `send(...)` result; failures may be silent.
- Contract depends on correct enum/value interpretation by receivers.

**Study notes**
- Track callers of `notifyKcmChange` to understand which setting domains trigger global refreshes.
- Verify listener side expects exact signal signature/order.

---

## `sources/desktop/plasma-workspace/kcms/kcms-common_p.h`

**Purpose**
- Internal shared header defining change/category enums and helper declaration for KCM global-change notifications.

**Important symbols/configuration**
- `enum GlobalChangeType` (e.g., `PaletteChanged`, `FontChanged`, `StyleChanged`, `IconChanged`, `CursorChanged`, etc.).
- `enum GlobalSettingsCategory` (`SETTINGS_MOUSE`, `SETTINGS_LOCALE`, `SETTINGS_STYLE`, etc.).
- `void notifyKcmChange(GlobalChangeType changeType, int arg = 0);`
- Comment notes enums are copied from `KHintSettings`/`KGlobalSettings`.

**Dependencies**
- Qt D-Bus headers included directly (`<QDBusConnection>`, `<QDBusMessage>`), enabling users of this header to access function declaration context.

**Integration role**
- Defines the shared semantic vocabulary for change notifications used by KCM code and D-Bus emission helper.

**Risks**
- Enum copy can drift from upstream canonical definitions, causing mismatch bugs.
- Implicit integer values form part of protocol contract; reordering would be breaking.

**Study notes**
- Treat enum numeric stability as ABI/protocol-sensitive.
- Cross-check with current `KHintSettings`/`KGlobalSettings` during upgrades/refactors.

