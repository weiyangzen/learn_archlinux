# Research: sources/desktop/qtbase/tests/manual/examples/corelib/permissions/CMakeLists.txt

Source group: `group-017095-f4073cd08b90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/examples/corelib/permissions/CMakeLists.txt`

**Purpose**
Builds and installs a manual Qt example app (`permissions`) that exercises runtime permission APIs across desktop/mobile targets.

**Important symbols / configuration**
- `project(permissions LANGUAGES CXX)`: defines standalone C++ example project.
- `INSTALL_EXAMPLESDIR` / `INSTALL_EXAMPLEDIR`: install path defaults to `examples/corelib/permissions`.
- `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`: required Qt modules.
- `qt_add_executable(permissions ... main.cpp android/AndroidManifest.xml)`: includes Android manifest in target sources.
- `set_target_properties(...)`:
  - `MACOSX_BUNDLE TRUE`
  - custom `Info.plist`
  - bundle id `io.qt.examples.permissions`
  - Android package source dir set to `android/`.
- `install(TARGETS permissions ...)`: installs runtime/bundle/library artifacts.
- Apple-specific post-build `codesign -s - permissions.app` when not using Xcode.
- `qt_finalize_executable(permissions)`: final Qt target setup.

**Dependencies**
- CMake >= 3.16
- Qt6 Core/Gui/Widgets
- Platform signing tool on Apple (`codesign`) for non-Xcode builds.

**Integration role**
Connects platform metadata (macOS `Info.plist`, Android manifest) with the permission demo binary so runtime permission prompts can be tested with proper OS declarations.

**Risks**
- Ad-hoc signing (`-s -`) is suitable for local/manual testing, not production signing.
- Missing or mismatched manifest/plist entries can make permission checks fail at runtime despite successful build.
- Bundle identifier is fixed; conflicts possible if reused broadly.

**Study notes**
- Good reference for minimal cross-platform Qt permission-example wiring.
- Shows where platform permission metadata is attached in CMake rather than code.

---

## FILE: `sources/desktop/qtbase/tests/manual/examples/corelib/permissions/Info.plist`

**Purpose**
macOS/iOS bundle metadata template for the permissions example, including user-visible usage descriptions required by Apple privacy enforcement.

**Important symbols / configuration**
- Standard bundle keys templated from CMake variables:
  - `CFBundleName`, `CFBundleIdentifier`, `CFBundleExecutable`, version fields, deployment target.
- Permission usage-description keys:
  - `NSBluetoothAlwaysUsageDescription`
  - `NSCalendarsUsageDescription`
  - `NSCameraUsageDescription`
  - `NSContactsUsageDescription`
  - `NSHealthShareUsageDescription`
  - `NSHealthUpdateUsageDescription`
  - `NSLocationUsageDescription`
  - `NSLocationWhenInUseUsageDescription`
  - `NSLocationAlwaysAndWhenInUseUsageDescription`
  - `NSMicrophoneUsageDescription`

**Dependencies**
- Consumed via `MACOSX_BUNDLE_INFO_PLIST` in CMake.
- Substitutions depend on bundle-related CMake properties (`MACOSX_BUNDLE_*`, `CMAKE_OSX_DEPLOYMENT_TARGET`).

**Integration role**
Provides required OS-level declarations so `QPermission` requests map to valid Apple permission prompts instead of immediate denial/missing-entitlement behavior.

**Risks**
- If any permission key is missing while corresponding API is requested, app behavior can fail or prompts may not appear.
- Placeholder text (“Testing …”) is fine for demo, insufficient for real app review/compliance.

**Study notes**
- Direct example of privacy-string coverage for multiple permission classes.
- Useful checklist when mapping Qt permission types to Apple plist requirements.

---

## FILE: `sources/desktop/qtbase/tests/manual/examples/corelib/permissions/main.cpp`

**Purpose**
Manual UI harness that lets a tester click per-permission buttons and observe `Undetermined` / `Denied` / `Granted` flows through Qt’s permission API.

**Important symbols / configuration**
- Compile-time gate:
  - `#if !QT_CONFIG(permissions) #error ...` ensures feature availability.
- Core API usage:
  - `QPermission` (type-erased wrapper)
  - concrete permission objects: `QCameraPermission`, `QMicrophonePermission`, `QBluetoothPermission`, `QContactsPermission`, `QCalendarPermission`, `QLocationPermission`.
  - `qApp->checkPermission(permission)`
  - `qApp->requestPermission(permission, this, lambda)`.
- `PermissionWidget`:
  - Generates one button per permission type.
  - Stores permission in button dynamic property (`QVariant::fromValue(permission)`).
  - On click: checks status and either requests, warns, or proceeds.
- Asynchronous retry pattern:
  - After request callback, emits `button->clicked()` to re-run the state machine.

**Dependencies**
- Qt Widgets UI stack (`QApplication`, `QWidget`, `QPushButton`, `QVBoxLayout`, `QMessageBox`).
- Qt Core meta/object + permissions (`qpermissions.h`, moc via `#include "main.moc"`).

**Integration role**
Acts as manual verification surface for platform permission integration (manifest/plist + runtime API) in QtBase example tests.

**Risks**
- Relies on `sender()` cast to `QPushButton*`; safe in current wiring but fragile if signal source changes.
- Button label derivation from type-name slicing is brittle to internal naming changes.
- Auto-retrigger via emitted click is convenient for demo but can obscure flow during debugging.

**Study notes**
- Clean minimal example of Qt 6 permission lifecycle handling.
- Demonstrates type-erased permission storage and uniform handling across multiple permission kinds.

