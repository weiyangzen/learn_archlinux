# Research: sources/desktop/qtbase/tests/auto/other/android/package_source_dir/custom_android_manifest/AndroidManifest.xml

Source group: `group-016423-d7a3121097bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/other/android/package_source_dir/custom_android_manifest/AndroidManifest.xml`

### Purpose
Custom Android manifest used by a Qt `qtbase` auto-test fixture (`package_source_dir/custom_android_manifest`) to verify packaging/build behavior when a user-supplied manifest is present.

### Important symbols and configuration
- `package="org.qtproject.example.tst_package_source_dir_custom_android_manifest"`
- Versioning: `android:versionCode="1"`, `android:versionName="1.0"`
- Permissions:
  - `android.permission.INTERNET`
  - `android.permission.WRITE_EXTERNAL_STORAGE`
- App class binding:
  - `application android:name="org.qtproject.qt.android.bindings.QtApplication"`
  - Main activity `org.qtproject.qt.android.bindings.QtActivity`
- Activity launch wiring:
  - `MAIN` + `LAUNCHER` intent filter
  - `android:exported="true"` (required for launcher activity on modern Android)
  - Broad `configChanges` set (Qt-style in-process handling of many config changes)
- Qt runtime metadata:
  - `android.app.lib_name = tst_package_source_dir_custom_android_manifest`
  - `android.app.arguments = ""`
- File sharing provider:
  - `androidx.core.content.FileProvider`
  - authority `${applicationId}.qtprovider`
  - `@xml/qtprovider_paths` meta-data reference
- Legacy storage flags:
  - `android:requestLegacyExternalStorage="true"`
  - `WRITE_EXTERNAL_STORAGE` permission usage

### Dependencies
- Qt Android bindings:
  - `org.qtproject.qt.android.bindings.QtApplication`
  - `org.qtproject.qt.android.bindings.QtActivity`
- AndroidX Core (`androidx.core.content.FileProvider`)
- Android resource dependency: `@xml/qtprovider_paths`
- Build-time placeholder resolution: `${applicationId}`

### Integration role
Acts as a canonical custom manifest input for this test case, ensuring Qt Android packaging accepts and preserves explicit app/activity/provider declarations and Qt-specific metadata required to load the native Qt library.

### Risks / compatibility concerns
- `WRITE_EXTERNAL_STORAGE` and `requestLegacyExternalStorage` are legacy-scoped-storage related and may be restricted/ignored on newer API levels.
- Very broad `configChanges` can mask full activity recreation paths.
- Manifest assumes presence of `@xml/qtprovider_paths`; missing resource would break install/runtime provider setup.
- Hardcoded package/lib-name coupling means mismatch with built native lib name would break startup.

### Study notes
- Key runtime bridge in Qt-on-Android manifests is `android.app.lib_name`; verify this against produced `.so` naming in related test assets.
- `FileProvider` authority pattern `${applicationId}.qtprovider` is a common collision-avoidance mechanism worth tracing in other Qt Android test manifests for consistency.


