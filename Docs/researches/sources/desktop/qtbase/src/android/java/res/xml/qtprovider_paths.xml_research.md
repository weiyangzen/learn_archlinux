# Research: sources/desktop/qtbase/src/android/java/res/xml/qtprovider_paths.xml

Source group: `group-014118-a5b4a3f5a94c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/android/java/res/xml/qtprovider_paths.xml`

**Purpose**
- Defines Android `FileProvider` path mappings used by Qt’s Android Java layer to expose app files via `content://` URIs instead of raw filesystem paths.

**Important symbols / configuration**
- Root element: `<paths xmlns:android="http://schemas.android.com/apk/res/android">`
- Mappings (all with `path="/"`, i.e., full subtree under each base dir):
  - `<files-path name="files_path" ...>` for internal app files (`getFilesDirectory()` in Qt comment).
  - `<external-path name="external_path" ...>` for shared external storage root.
  - `<external-files-path name="external_files_path" ...>` for app-specific external files dir.
  - `<external-cache-path name="external_cache_path" ...>` for app-specific external cache dir.

**Dependencies**
- AndroidX/Android `FileProvider` mechanism and manifest `<provider>` setup that references this XML.
- Runtime Android storage model/permissions (scoped storage behavior varies by API level).

**Integration role**
- Acts as the authority-side allowlist for file URI generation/sharing in Qt Android apps.
- Enables Java/native Qt code to hand files to other apps (installers, viewers, share intents) through provider-backed URIs.

**Risks**
- Broad `path="/"` entries maximize reach under each base directory; can overexpose files if calling code grants URI permissions too broadly.
- `external-path` is especially sensitive on modern Android due to scoped storage and legacy-access edge cases.
- Misalignment between this XML and manifest/provider authority would break file sharing.

**Study notes**
- Verify corresponding `AndroidManifest.xml` provider authority and `grantUriPermissions` usage.
- Trace where Qt constructs `content://` URIs to confirm least-privilege sharing patterns.
- For security review, inspect which intents receive read/write URI grants and whether temporary grants are revoked appropriately.

