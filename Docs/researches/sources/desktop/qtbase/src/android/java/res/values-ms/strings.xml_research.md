# Research: sources/desktop/qtbase/src/android/java/res/values-ms/strings.xml

Source group: `group-014108-aed45235e635`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/android/java/res/values-ms/strings.xml`

**Purpose**
- Malay (`ms`) Android string resource file for QtBase’s Android Java layer.
- Provides a localized fatal-load-error message shown when the app cannot continue startup/loading.

**Important symbols / configuration**
- `<resources xmlns:tools="http://schemas.android.com/tools">`: standard Android resource container plus `tools` namespace for lint directives.
- `<string name="fatal_error_msg" tools:ignore="UnusedResources">...`
  - Resource key: `fatal_error_msg`.
  - Lint suppression: `tools:ignore="UnusedResources"` indicates this string may be referenced indirectly (e.g., from platform/Qt code paths not visible to static analysis).

**Dependencies**
- Android resource system (`R.string.fatal_error_msg`) and resource-qualifier selection (`values-ms`).
- Consumer code in Qt Android Java/bootstrap paths that fetches and displays this key.

**Integration role**
- Part of Qt’s multilingual Android packaging; selected automatically on Malay locale devices.
- Ensures fatal startup/load errors are user-facing in Malay rather than default language.

**Risks**
- If `fatal_error_msg` key differs from other locales/base resources, runtime lookup could fail or fall back unexpectedly.
- Translation quality/context risk: wording may be correct linguistically but could drift from canonical error semantics over time.
- Lint suppression can hide genuinely unused/dead resources if not periodically reviewed.

**Study notes**
- Compare with default `values/strings.xml` and other locale variants to confirm key parity and message intent consistency.
- Trace Java usage of `fatal_error_msg` in Qt Android launcher/loading code to verify exact trigger conditions and UX path.

