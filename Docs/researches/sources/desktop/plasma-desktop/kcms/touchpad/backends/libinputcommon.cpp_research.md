# Research: sources/desktop/plasma-desktop/kcms/touchpad/backends/libinputcommon.cpp

Source group: `group-011920-7088df18cbbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/touchpad/backends/CMakeLists.txt`

- **Purpose**
  - Build wiring for touchpad backend sources into `touchpad_common`, with conditional inclusion for Wayland (`kwin`) and X11 implementations.
  - Defines an extra X11 utility executable `kcm-touchpad-list-devices`.

- **Important Symbols / Configuration**
  - `BUILD_KCM_TOUCHPAD_KWIN_WAYLAND`: gates Wayland backend files and links `KF6::I18n`, `kwindevices`.
  - `BUILD_KCM_TOUCHPAD_X11`: gates X11 backend files, multiple X11/XCB/pkg-config deps, and utility tool build/install.
  - `target_sources(touchpad_common PUBLIC ...)`: exposes backend sources as part of shared target.
  - `install(TARGETS kcm-touchpad-list-devices DESTINATION ${KDE_INSTALL_TARGETS_DEFAULT_ARGS})`.

- **Dependencies**
  - Wayland path: `kwindevices`, `KF6::I18n`.
  - X11 path: `Qt::GuiPrivate`, `XCB::ATOM`, `XCB::RECORD`, `X11::X11`, `X11::Xi`, `X11::XCB`, `PkgConfig::XORGSERVER`, `PkgConfig::XORGLIBINPUT`.
  - Utility tool depends on `X11::X11`, `X11::Xi`.

- **Integration Role**
  - Central backend selection point at build time; directly determines which runtime backend code is compiled and linked into touchpad KCM support.

- **Risks**
  - Feature skew between Wayland/X11 if one flag path is less maintained.
  - `Qt::GuiPrivate` indicates reliance on private Qt API (possible fragility across Qt updates).
  - Packaging/runtime failures if optional X11/Wayland deps are missing or mismatched.

- **Study Notes**
  - Track CI/build matrix for both flags.
  - Verify whether utility executable is used by tests, diagnostics, or deployment scripts.

---

## `sources/desktop/plasma-desktop/kcms/touchpad/backends/libinputcommon.cpp`

- **Purpose**
  - Minimal translation unit for `LibinputCommon`; includes generated MOC implementation.

- **Important Symbols / Configuration**
  - Includes `"libinputcommon.h"` and `"moc_libinputcommon.cpp"` directly.

- **Dependencies**
  - Qt MOC generation for `QObject` metadata/signals/properties.

- **Integration Role**
  - Ensures meta-object code is compiled for the abstract shared backend class.

- **Risks**
  - Direct MOC include requires build system to reliably generate `moc_libinputcommon.cpp`; misconfigured automoc/manual moc steps can break build.

- **Study Notes**
  - Confirm project-wide MOC strategy (manual include vs automoc conventions) for consistency.

---

## `sources/desktop/plasma-desktop/kcms/touchpad/backends/libinputcommon.h`

- **Purpose**
  - Defines `LibinputCommon`, an abstract `QObject` base for touchpad configuration backends (Wayland/X11), exposing a large Q_PROPERTY surface for UI binding and persistence flows (`load/save/defaults/isSaveNeeded`).

- **Important Symbols / Configuration**
  - `Q_PROPERTY` set covers:
    - General state (`enabled`, support flags).
    - Advanced behavior (left-handed, disable-on-external-mouse, typing/middle emulation).
    - Pointer acceleration + profile modes.
    - Tapping/dragging behaviors.
    - Scrolling modes/buttons.
    - Click methods.
  - Abstract virtuals define backend contract (`supports*`, getters/setters, lifecycle methods).
  - `Prop<T>` helper:
    - Tracks `old` vs `val`, availability (`avail`), property name, changed signal callback.
    - Emits property-specific signal and `needsSaveChanged()` on mutation.
  - `valueLoaderPart<T>(QVariant)` template specializations convert variant replies to concrete types (`bool`, `int`, `quint32`, `qreal`, `QString`, `Qt::MouseButtons`).

- **Dependencies**
  - Qt Core types: `QObject`, `QVariant`, `QString`, `qreal`, `quint32`, `Qt::MouseButtons`.
  - QML/Qt meta-object system via `Q_OBJECT` + properties/signals.

- **Integration Role**
  - Shared model/state layer between platform-specific backend implementations and KCM UI.
  - Standardizes change notification and “dirty state” (`needsSaveChanged`) behavior across all backend properties.

- **Risks**
  - `Prop::set` only mutates when `avail` is true; if backends fail to set availability correctly, UI edits may silently no-op.
  - Large property surface increases risk of incomplete backend implementations or mismatched support flags.
  - `valueLoaderPart<quint32>` uses `toInt()`; signed/width conversion edge cases possible for large values.
  - Some defaults are hardcoded (e.g., `horizontalScrollingByDefault() -> true`) while others are state-backed; potential inconsistency.

- **Study Notes**
  - Review concrete backend classes for:
    - How `avail`, `old`, and `val` are initialized during `load/defaults`.
    - How `isSaveNeeded()` is computed from `Prop::changed()`.
    - Correct implementation of mutually related flags (e.g., click methods, scroll modes).
  - Map each Q_PROPERTY to backend protocol keys (X11 properties / Wayland DBus names) using `Prop::name`.

