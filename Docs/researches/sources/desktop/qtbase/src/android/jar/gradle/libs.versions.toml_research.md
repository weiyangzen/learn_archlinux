# Research: sources/desktop/qtbase/src/android/jar/gradle/libs.versions.toml

Source group: `group-014092-7348949c791a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/android/jar/gradle/libs.versions.toml`

**Purpose**
- Defines a minimal Gradle Version Catalog for this Android/Gradle subproject.
- Centralizes Android Gradle Plugin (AGP) versioning and plugin aliasing.

**Important symbols / configuration**
- `[versions]`
  - `agp = "9.0.0"`: single source of truth for AGP version.
- `[plugins]`
  - `android-library = { id = "com.android.library", version.ref = "agp" }`
  - Exposes a plugin alias (`android-library`) tied to `agp`.

**Dependencies**
- Depends on Gradle Version Catalog support (`libs.versions.toml` conventions).
- Uses Android plugin id `com.android.library`.
- Implicit compatibility dependencies: AGP version must match supported Gradle + JDK toolchain.

**Integration role**
- Lets module build scripts apply Android library plugin via catalog alias rather than hardcoding version/id repeatedly.
- Reduces drift by keeping AGP version in one place for this subtree.

**Risks**
- `agp = "9.0.0"` is a hard pin; upgrades/downgrades require coordinated toolchain checks.
- If other subprojects use different AGP pins, cross-project build consistency risk increases.
- Catalog is very minimal; no explicit guardrails for related Android/Kotlin plugin version alignment.

**Study notes**
- Check where alias is consumed (likely `plugins { alias(libs.plugins.android.library) }`).
- Verify this catalog is local to this Android jar gradle area vs shared repo-wide catalog.
- For future updates, validate AGP/Gradle/JDK compatibility as a set, not independently.

