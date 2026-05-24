# Research: sources/desktop/qtbase/tests/manual/examples/corelib/permissions/android/AndroidManifest.xml

Source group: `group-017096-3b8b2576d484`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/examples/corelib/permissions/android/AndroidManifest.xml`

### Purpose
Android app manifest for a Qt manual test example focused on runtime permissions. It declares the app package/activity wiring for Qt on Android and predeclares multiple dangerous permissions so the example can request/test them at runtime.

### Important Symbols / Configuration
- `package="org.qtproject.example.permissions"`: app identifier for this test example.
- Version placeholders:
  - `android:versionCode="-- %%INSERT_VERSION_CODE%% --"`
  - `android:versionName="-- %%INSERT_VERSION_NAME%% --"`
- Permission set includes camera, location (fine/coarse/background), microphone, Bluetooth, contacts, and calendar.
- Bluetooth compatibility split:
  - `BLUETOOTH` with `android:maxSdkVersion="30"` (legacy permission path)
  - `BLUETOOTH_CONNECT`, `BLUETOOTH_ADVERTISE`, `BLUETOOTH_SCAN` (Android 12+ model)
- Injection hooks for build tooling:
  - `<!-- %%INSERT_PERMISSIONS -->`
  - `<!-- %%INSERT_FEATURES -->`
- Qt Android binding classes:
  - `application android:name="org.qtproject.qt.android.bindings.QtApplication"`
  - `activity android:name="org.qtproject.qt.android.bindings.QtActivity"`
- Native library binding metadata:
  - `<meta-data android:name="android.app.lib_name" android:value="-- %%INSERT_APP_LIB_NAME%% --" />`
- Activity launchability:
  - `android:exported="true"` with `MAIN/LAUNCHER` intent filter.

### Dependencies
- Android framework manifest schema and permission model (including API-level differences for Bluetooth/location/storage behavior).
- Qt Android runtime bindings (`QtApplication`, `QtActivity`) and Qt deployment-time placeholder substitution.
- Build/deployment system that replaces `%%INSERT_*%%` tokens and optional inserted permission/feature blocks.

### Integration Role
Serves as the Android entrypoint/config layer for the Qt permissions manual example under `corelib/permissions`. It bridges Qt native app startup to Android package metadata and ensures all tested permission categories are declared so runtime permission flows can be exercised.

### Risks / Caveats
- `ACCESS_BACKGROUND_LOCATION` is high-friction on modern Android; policy/review and UX flows are strict.
- Very broad permission surface can trigger store/policy scrutiny and user distrust (acceptable for manual test, not production baseline).
- `requestLegacyExternalStorage="true"` is legacy behavior and increasingly ineffective/deprecated on newer Android versions.
- `android:exported="true"` is required with launcher filter, but increases exposure if additional intent filters/components are later added carelessly.
- Manifest placeholders must be correctly substituted; unresolved tokens will break packaging/install.

### Study Notes
- Good reference for cross-version permission declaration patterns, especially Bluetooth pre/post API 31 split.
- Demonstrates minimal Qt-on-Android wiring for a native Qt app (`QtActivity` + `android.app.lib_name`).
- Useful to compare with newer scoped-storage and permission best practices when adapting this test template to production apps.

