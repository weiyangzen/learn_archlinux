# Research: sources/desktop/qtbase/src/harmonyos/templates/AppScope/app.json5

Source group: `group-014416-348332f2fbbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/harmonyos/templates/AppScope/app.json5`

**Purpose**
- Template `app.json5` manifest for a HarmonyOS app scaffold used by Qt’s HarmonyOS template flow.
- Defines top-level app identity, versioning, branding, and configuration linkage.

**Important symbols / configuration**
- `app.bundleName`: `"com.ohos.ohosqttemplate"`; package identifier namespace.
- `app.configuration`: `"$profile:configuration"`; profile-driven config reference (resolved externally).
- `app.vendor`: `"example"`; publisher/vendor metadata.
- `app.versionCode`: `1000000`; numeric build/version code.
- `app.versionName`: `"1.0.0"`; human-readable semantic version.
- `app.icon`: `"$media:app_icon"`; media resource reference.
- `app.label`: `"$string:app_name"`; localized string resource reference.

**Dependencies**
- Resource/profile resolution system for `$profile:*`, `$media:*`, `$string:*`.
- Companion profile/resource files must provide `configuration`, `app_icon`, and `app_name`.

**Integration role**
- Acts as a baseline manifest in Qt’s HarmonyOS template tree (`AppScope`), likely copied/parameterized during project generation/build packaging for HarmonyOS targets.

**Risks**
- Hardcoded template `bundleName` can cause collisions if not replaced per project.
- Resource key drift (`app_icon`, `app_name`, `configuration`) will break manifest resolution.
- `versionCode` policy may not align with downstream release tooling if not auto-managed.

**Study notes**
- Confirm where template substitution occurs in Qt tooling (generator/build scripts).
- Trace expected source files for referenced profile/media/string keys to validate complete template set.
- Check HarmonyOS manifest/version constraints to ensure default values are compliant for production use.

