# Research: sources/desktop/plasma-desktop/kcms/mouse/backends/x11/x11_libinput_dummydevice.cpp

Source group: `group-011895-06f698e543a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/mouse/backends/x11/libinput_settings.cpp`
- **Purpose:** Concrete template specializations for `LibinputSettings::load/save` for `bool` and `qreal`, persisting mouse KCM values in `kcminputrc` under group `"Mouse"`.
- **Important symbols/config:** `KSharedConfig::openConfig("kcminputrc")`, `KConfigGroup("Mouse")`, `readEntry`, `writeEntry`, `sync()`.
- **Dependencies:** KDE config stack (`KSharedConfig`, `KConfigGroup`), Qt string literals (`u"... "_s`).
- **Integration role:** Storage adapter used by X11 libinput dummy device to read/write UI state and remembered defaults.
- **Risks:** Re-opens config on every call (small overhead); no error reporting path; only two type specializations exist, so unsupported types would fail at link/compile depending on usage.
- **Study notes:** Save does both `group.sync()` and `kcminputPtr->sync()` (redundancy may be intentional for flush reliability).

## FILE: `sources/desktop/plasma-desktop/kcms/mouse/backends/x11/libinput_settings.h`
- **Purpose:** Minimal templated settings interface (`load`, `save`) decoupling callers from backend config API.
- **Important symbols/config:** `struct LibinputSettings` with template declarations only.
- **Dependencies:** Qt `QString`.
- **Integration role:** Injected into `X11LibinputDummyDevice` (`unique_ptr`) for config persistence.
- **Risks:** API appears generic, but actual implementation is only specialized for `bool` and `qreal`; accidental new-type usage is a maintenance trap.
- **Study notes:** Header intentionally stays backend-agnostic; specializations live in `.cpp`.

## FILE: `sources/desktop/plasma-desktop/kcms/mouse/backends/x11/x11_libinput_backend.cpp`
- **Purpose:** Thin `InputBackend` implementation wrapping a single `X11LibinputDummyDevice`.
- **Important symbols/config:** Constructor creates device with `QX11Info::display()`, forwards `save/load/defaults/isSaveNeeded`, `deviceCount() == 1`, anonymous device mode.
- **Dependencies:** Qt signal/slot, X11 display via `QX11Info`, backend/device base classes.
- **Integration role:** Entry point used by mouse KCM backend layer for X11+libinput; exposes one aggregate logical device.
- **Risks:** `errorString()` returns `m_errorString` but code never sets it here; failures in device methods are effectively silent (`bool` mostly always true downstream).
- **Study notes:** `kcmInit()` sequence is significant: read defaults from live X (`defaultsFromX()`), then `load()`, then `save()` to apply persisted values.

## FILE: `sources/desktop/plasma-desktop/kcms/mouse/backends/x11/x11_libinput_backend.h`
- **Purpose:** Declares X11 libinput backend contract implementation.
- **Important symbols/config:** `X11LibinputBackend : InputBackend`, overridden lifecycle/state methods, `m_device` (`unique_ptr<X11LibinputDummyDevice>`), `m_errorString`.
- **Dependencies:** `inputbackend.h`, `inputdevice.h`, `x11_libinput_dummydevice.h`, Qt containers.
- **Integration role:** Connects KCM backend abstraction to dummy-device implementation details.
- **Risks:** Lifetime and state are centralized in one dummy device; no multi-device extensibility in this class shape.
- **Study notes:** Class is intentionally minimal; most behavior lives in dummy device.

## FILE: `sources/desktop/plasma-desktop/kcms/mouse/backends/x11/x11_libinput_dummydevice.cpp`
- **Purpose:** Implements a synthetic/aggregate input device that applies libinput XInput properties across all pointer devices (excluding touchpads), and persists settings.
- **Important symbols/config:**  
  - Device enumeration: `XIForallPointerDevices` using `XListInputDevices`, filters by `IsXPointer`/`IsXExtensionPointer` and `dev->type != XI_TOUCHPAD`.  
  - Property write paths: `valueWriterPart<bool>` and `valueWriterPart<qreal>` with `XIGetProperty` validation + `XIChangeProperty`.  
  - Special-case booleans: accel profile (`LIBINPUT_PROP_ACCEL_PROFILE_ENABLED`) and scroll method (`LIBINPUT_PROP_SCROLL_METHOD_ENABLED`) map into multi-byte property layouts.  
  - Config key for startup default probe: `"X11LibInputXAccelProfileFlat"`.
- **Dependencies:** X11/XInput/XInput2 APIs, libinput X11 property name macros, Qt smart pointers/signals, `LibinputSettings`.
- **Integration role:** Core state machine behind UI toggles/sliders; bridges persisted KCM config and runtime XInput device properties.
- **Risks:**  
  - Largely ignores failures (returns true from `save/load/defaults` even when per-property writes fail).  
  - Uses fixed buffer + C-style cast for float serialization (`unsigned char buffer[4096]; float*`), safe here but low-level/fragile style.  
  - Static global `s_touchpadAtom` shared process-wide; not thread-safe by design (likely acceptable in KCM single-threaded context).  
  - “Dummy” aggregate behavior may hide per-device divergence.
- **Study notes:** `defaultsFromX()` captures X-configured accel-profile baseline at startup and stores it, avoiding later contamination by KCM-applied runtime changes.

## FILE: `sources/desktop/plasma-desktop/kcms/mouse/backends/x11/x11_libinput_dummydevice.h`
- **Purpose:** Declares the aggregate X11 libinput `InputDevice` implementation and its property-tracking model.
- **Important symbols/config:**  
  - `Prop<T>` helper tracks `old`, `val`, `atom`, optional changed signal, emits `needsSaveChanged`.  
  - Compile-time capability/default constants (`s_supports...`, default booleans, supported buttons).  
  - Config keys: `XLbInptLeftHanded`, `XLbInptMiddleEmulation`, `XLbInptPointerAcceleration`, `XLbInptAccelProfileFlat`, `XLbInptNaturalScroll`, `XLbInptScrollOnButtonDown`.
- **Dependencies:** `InputDevice` interface, Qt object/signals, X11 atom/display types, `qtx11extras_p.h`.
- **Integration role:** Defines full mouse-feature surface presented to KCM UI; methods map UI interactions to tracked props that later flush via `save()`.
- **Risks:**  
  - Some exposed properties are decoupled (`flat`/`adaptive` profile booleans can drift unless callers enforce mutual consistency).  
  - `supportsDisableEvents=false` and no-op scroll factor can surprise callers expecting full interface parity.
- **Study notes:** Design pattern is “stateful mirror”: UI edits mutate `Prop` values first; persistence/runtime application occurs explicitly on `save()`.

