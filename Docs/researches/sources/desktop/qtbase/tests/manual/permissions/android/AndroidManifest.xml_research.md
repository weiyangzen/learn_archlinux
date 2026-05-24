# Research: sources/desktop/qtbase/tests/manual/permissions/android/AndroidManifest.xml

Source group: `group-017221-7416b2b52778`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/permissions/android/AndroidManifest.xml`

### Purpose
Android manifest template for a **Qt manual permissions test app**. It declares a broad set of dangerous permissions so testers can validate runtime permission request/handling behavior in Qt on Android.

### Important symbols / configuration
- `package="org.qtproject.example.tst_manual_permissions"`: app ID namespace for this test package.
- `android:versionCode` / `android:versionName`: placeholder tokens (`%%INSERT_*%%`) filled during build/deploy.
- Declared permissions:
  - Camera/audio: `CAMERA`, `RECORD_AUDIO`
  - Location: `ACCESS_BACKGROUND_LOCATION`, `ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION`
  - Bluetooth: `BLUETOOTH`
  - Contacts/calendar: read/write pairs for both
- Injection hooks:
  - `<!-- %%INSERT_PERMISSIONS -->`
  - `<!-- %%INSERT_FEATURES -->`
  These indicate tool-driven manifest augmentation.
- `application`:
  - Qt Android app class: `org.qtproject.qt.android.bindings.QtApplication`
  - `requestLegacyExternalStorage="true"` for legacy storage behavior
  - backup enabled (`allowBackup`, `fullBackupOnly`)
- `activity`:
  - Qt entry activity: `org.qtproject.qt.android.bindings.QtActivity`
  - broad `configChanges` list to avoid frequent activity recreation
  - launcher intent filter + `meta-data android.app.lib_name` placeholder for Qt native lib.

### Dependencies
- Android framework manifest schema and permission model.
- Qt Android bindings (`QtApplication`, `QtActivity`).
- Qt deployment/build tooling that replaces `%%INSERT_*%%` and possibly inserts extra permissions/features.

### Integration role
Acts as the Android packaging contract for a manual Qt test under `tests/manual/permissions`, bridging Qt native library startup with Android runtime permission declarations and launcher registration.

### Risks / caveats
- `ACCESS_BACKGROUND_LOCATION` has strict platform/policy requirements; may trigger review or runtime denial flows.
- `BLUETOOTH` is legacy for newer Android versions (modern stacks often require additional `BLUETOOTH_*` permissions).
- `requestLegacyExternalStorage` is legacy and constrained/deprecated on recent Android releases.
- Broad dangerous permission surface can confuse test interpretation if scenarios are not isolated.
- Backup enabled may be undesirable for sensitive permission-state testing.

### Study notes
- Compare this template with generated final manifest after deploy to see what `%%INSERT_*%%` expands to.
- Validate runtime behavior by Android API level, since permission semantics differ (especially location/background and Bluetooth).
- Cross-check Qt’s permission APIs/tests against this manifest to ensure each declared permission maps to an exercised test path.

