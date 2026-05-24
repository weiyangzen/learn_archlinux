# Research: sources/desktop/qtbase/tests/auto/corelib/platform/androidactivityalias/android/AndroidManifest.xml

Source group: `group-015324-5e617273d20e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/androidactivityalias/android/AndroidManifest.xml`

### Purpose
Test-manifest template for Qt Android auto-tests around `activity-alias` behavior, especially how alias metadata interacts with Qt activity/library loading in a separate process.

### Important symbols / configuration
- Package/template fields: `package="org.qtproject.example"`, plus substitution placeholders:
  - `%%INSERT_VERSION_CODE%%`, `%%INSERT_VERSION_NAME%%`
  - `%%INSERT_PERMISSIONS`, `%%INSERT_FEATURES`
  - `%%INSERT_APP_NAME%%`, `%%INSERT_APP_ICON%%`, `%%INSERT_APP_LIB_NAME%%`
- App class: `org.qtproject.qt.android.bindings.QtApplication` (Qt Android runtime entry).
- Main activity: `org.qtproject.qt.android.bindings.QtActivity` with `MAIN/LAUNCHER` filter and `android.app.lib_name` metadata.
- Test target activity: `.QtActivityTest` in process `:testprocess`, also carrying `android.app.lib_name`.
- Aliases under test:
  - `.Alias` -> `.QtActivityTest` (no metadata override)
  - `.AliasWithMetaData` -> `.QtActivityTest` (explicit `android.app.lib_name`)
  - `.AliasWithInvalidMetaData` -> `.QtActivityTest` (`android.app.lib_name="invalid_name"`)
- File sharing provider: `androidx.core.content.FileProvider` with `${applicationId}.qtprovider` authority and `@xml/qtprovider_paths`.

### Dependencies
- Qt Android bindings package (`org.qtproject.qt.android.bindings.*`).
- AndroidX `FileProvider`.
- Gradle/application ID substitution for `${applicationId}`.
- Resource dependency on `@xml/qtprovider_paths`.
- Build/deploy pipeline that replaces all `%%INSERT_*%%` placeholders.

### Integration role
- Serves as fixture input for QtBase Android platform tests (`androidactivityalias`), enabling coverage of:
  - alias launch routing to test activity,
  - metadata inheritance/override semantics,
  - failure-path behavior with invalid `android.app.lib_name`,
  - multi-process behavior (`:testprocess`) under Qt loader expectations.

### Risks / edge cases
- Placeholder replacement failures produce invalid manifest/package metadata.
- `android:exported="true"` on activities/aliases broadens launch surface (acceptable for tests, risky in production).
- Invalid alias metadata intentionally present; if not isolated to test assertions, can cause runtime load failures.
- `requestLegacyExternalStorage="true"` is legacy-scoped and may be ignored/flagged on newer Android targets.
- Authority collisions possible if `${applicationId}` not unique across installed test variants.

### Study notes
- Key test axis is `android.app.lib_name` resolution precedence between target activity and alias metadata.
- Compare runtime behavior across the three aliases to infer Qt loader fallback rules.
- Confirm expectations around separate process (`:testprocess`) and native lib loading path.

