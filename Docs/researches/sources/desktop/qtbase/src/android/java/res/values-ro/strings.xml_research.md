# Research: sources/desktop/qtbase/src/android/java/res/values-ro/strings.xml

Source group: `group-014113-f362358d5363`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/android/java/res/values-ro/strings.xml`

### Purpose
Romanian (`values-ro`) Android resource file providing localized UI text for Qt’s Android Java layer. It currently defines a single fatal-error message shown when the app cannot continue.

### Important symbols / configuration
- `resources` root with `xmlns:tools` namespace.
- `string`:
  - `name="fatal_error_msg"`
  - `tools:ignore="UnusedResources"` suppresses Android Lint warnings if direct static usage is not detected.
  - Value (Romanian): app encountered a fatal error and cannot continue.

### Dependencies
- Android resource system (`R.string.fatal_error_msg`) in the Qt Android wrapper/app runtime.
- Other locale variants likely exist in sibling `values-*` directories and should stay key-consistent.

### Integration role
This file is part of QtBase’s Android localization set. At runtime, devices using Romanian locale resolve this key from here; fallback behavior goes to default resources if missing.

### Risks
- Key drift (`fatal_error_msg` renamed/removed elsewhere) causes lookup/fallback issues.
- Translation quality/terminology inconsistency across locales can create UX mismatch.
- `tools:ignore="UnusedResources"` may hide genuinely obsolete strings if cleanup is needed.

### Study notes
- Minimal, single-string locale file suggests centralized fatal-error handling in Android bootstrap/runtime code.
- When auditing i18n coverage, verify this key exists in default and major locale packs with equivalent semantic meaning.

