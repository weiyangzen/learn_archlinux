# Research: sources/desktop/qtbase/src/gui/platform/android/qandroidnativeinterface.cpp

Source group: `group-014382-1a163da4a95a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/platform/android/qandroidnativeinterface.cpp`

### Purpose
Defines Android-specific native interface bindings in QtGui, mainly:
- Offscreen surface interop (`QAndroidOffscreenSurface`)
- Screen interop (`QAndroidScreen`)

It exposes these through Qt’s `nativeInterface()` pattern (`QOffscreenSurface` / `QScreen`) and wires creation of Qt objects from Android native handles.

### Important symbols / configuration
- `using namespace QNativeInterface::Private;`
- `QT_DEFINE_NATIVE_INTERFACE(QAndroidOffscreenSurface);`
- `QT_DEFINE_PRIVATE_NATIVE_INTERFACE(QAndroidOffScreenIntegration);`
- `QNativeInterface::QAndroidOffscreenSurface::fromNative(ANativeWindow *nativeSurface)`
  - Delegates to platform integration via:
    - `QGuiApplicationPrivate::platformIntegration()`
    - `call<&QAndroidOffScreenIntegration::createOffscreenSurface>(nativeSurface)`
- `QT_DEFINE_NATIVE_INTERFACE(QAndroidScreen);`
- Documented API contract:
  - `QAndroidScreen::displayId() const` returns underlying Android display ID (declared via interface macros/docs; implementation is elsewhere).

### Dependencies
- QPA and platform internals:
  - `<qpa/qplatformoffscreensurface.h>`
  - `<qpa/qplatformintegration.h>`
  - `<QtGui/qpa/qplatformscreen_p.h>`
- Qt GUI internals:
  - `<QtGui/private/qguiapplication_p.h>`
  - `<QtGui/qoffscreensurface_platform.h>`
- Android NDK type use:
  - `ANativeWindow *` (passed through API boundary)

### Integration role
Acts as thin glue between public/native-interface-facing Qt API and Android backend implementation in platform integration:
- Converts a native Android window/surface handle into a Qt `QOffscreenSurface`.
- Registers Android screen native interface type so `QScreen::nativeInterface()` can expose Android-specific data (`displayId`).

### Risks / caveats
- Relies on `QGuiApplicationPrivate::platformIntegration()` availability and correct Android platform backend implementation.
- `fromNative()` assumes backend supports `QAndroidOffScreenIntegration::createOffscreenSurface`; missing/incorrect implementation would fail at runtime.
- Uses private Qt headers/macros (`_p.h`, private namespace), so internal ABI/API churn risk across Qt versions.
- Native handle lifetime/threading expectations are not shown here; misuse of `ANativeWindow*` ownership could cause instability elsewhere.

### Study notes
- This file is intentionally minimal: most behavior lives in platform integration implementations and macro expansions.
- To trace actual creation logic, inspect Android QPA backend implementation of `QAndroidOffScreenIntegration::createOffscreenSurface`.
- To understand `displayId()` behavior, follow `QAndroidScreen` native interface implementation in Android screen backend files/macros.

