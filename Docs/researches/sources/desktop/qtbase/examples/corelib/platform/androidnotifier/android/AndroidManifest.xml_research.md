# Research: sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/AndroidManifest.xml

Source group: `group-013457-d27d3900e258`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/AndroidManifest.xml`

**Purpose**
- Android app manifest for the Qt `androidnotifier` example; defines package identity, app entry activity, runtime capabilities, and Qt-native library bootstrap metadata.

**Important symbols / configuration**
- `package="org.qtproject.example.androidnotifier"`: Java/Android app ID namespace.
- `android:versionCode="1"`, `android:versionName="1.0"`: static sample versioning.
- `<!-- %%INSERT_PERMISSIONS -->`, `<!-- %%INSERT_FEATURES -->`: template hooks for Qt/packaging tooling to inject additional manifest entries.
- `<uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>`: explicit notification permission (Android 13+ runtime permission).
- `<application android:name="org.qtproject.qt.android.bindings.QtApplication">`: uses Qt Android application wrapper.
- `<activity android:name="org.qtproject.qt.android.bindings.QtActivity" ... android:exported="true">`: Qt host activity exposed as launcher.
- `<meta-data android:name="android.app.lib_name" android:value="-- %%INSERT_APP_LIB_NAME%% --"/>`: placeholder for native Qt app library name inserted during build/deploy.
- `android:configChanges=...`: broad config-change handling delegated to Qt activity to avoid frequent recreation.
- `android:requestLegacyExternalStorage="true"`: legacy storage behavior flag (compat/deprecation-sensitive).
- `android:allowBackup="true"`, `android:fullBackupOnly="false"`: enables backup pathways.

**Dependencies**
- Android framework manifest schema and permission model.
- Qt Android bindings classes:
  - `org.qtproject.qt.android.bindings.QtApplication`
  - `org.qtproject.qt.android.bindings.QtActivity`
- Qt Android deployment pipeline that replaces `%%INSERT_*%%` placeholders and wires native lib metadata.
- Drawable resource `@drawable/icon`.

**Integration role**
- Bridge layer between Android runtime and Qt example binary.
- Declares launcher activity so the example is installable/runnable like a standard Android app.
- Ensures notification capability is declared for the notifier example’s platform behavior.

**Risks / compatibility concerns**
- `POST_NOTIFICATIONS` still requires runtime request flow in app code on API 33+; manifest alone is insufficient.
- `requestLegacyExternalStorage` is deprecated/limited on newer Android versions and may stop having effect.
- `exported="true"` is required for launcher but increases exposure if future intent filters are broadened.
- Backup enabled by default may be undesirable if sample evolves to store sensitive data.
- Very broad `configChanges` can hide lifecycle issues if app logic assumes recreation semantics.

**Study notes**
- Verify where `%%INSERT_APP_LIB_NAME%%` is populated in Qt build/deploy scripts to trace startup chain.
- Cross-check sample Java/C++ code for runtime notification permission handling.
- Compare with other Qt Android example manifests to identify current best-practice deltas (storage, backup, exported, SDK targeting).

