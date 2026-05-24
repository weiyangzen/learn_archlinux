# Research: sources/desktop/qtbase/src/android/java/res/values-el/strings.xml

Source group: `group-014100-a643f90500e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/android/java/res/values-el/strings.xml`

**Purpose**
- Provides Greek (`values-el`) Android string resources for QtBase’s Android Java layer.
- Contains localized text for a fatal error message shown when the app cannot continue.

**Important symbols / configuration**
- `resources` root with `xmlns:tools="http://schemas.android.com/tools"` namespace.
- String key: `fatal_error_msg`.
- Attribute: `tools:ignore="UnusedResources"` suppresses Android Lint warning for potentially unreferenced resource.
- Value (Greek): critical error notification to end users.

**Dependencies**
- Android resource system (`R.string.fatal_error_msg`) and locale qualifier resolution (`values-el`).
- `tools` namespace depends on Android build tooling/lint behavior (design-time only).

**Integration role**
- Participates in runtime locale selection for Greek users on Android builds of Qt apps.
- Must match base/default resource key naming so fallback/localization mapping works correctly.

**Risks**
- If `fatal_error_msg` key diverges from default resources, runtime lookup may fail or fallback unexpectedly.
- Translation quality/tone risk: this is a high-severity user-facing message.
- `tools:ignore="UnusedResources"` can hide legitimate dead-resource issues if overused.

**Study notes**
- Compare with default `values/strings.xml` for key parity and source English text.
- Check other locale folders for consistency of `fatal_error_msg`.
- Verify where this string is referenced in Qt Android Java code/path to understand actual trigger conditions.

