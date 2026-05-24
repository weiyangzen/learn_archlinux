# Research: sources/desktop/qtbase/cmake/android/qt-android-init.gradle

Source group: `group-013355-7eb4cb4ffec7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/cmake/android/qt-android-init.gradle`

### Purpose
Gradle init script used by Qt/CMake Android library builds to inject build-time overrides and utility tasks via `-P` properties. It normalizes build output locations, Java compile settings, optional JAR includes, and adds tasks for JAR extraction and dependency resolution.

### Important symbols and configuration
- `buildDir`: If provided, overrides `layout.buildDirectory`.
- `javacSource` / `javacTarget`: Applied under `com.android.library` plugin via `compileOptions` (`JavaVersion.toVersion(...)`).
- `includeJars`: Comma-separated paths, added as `compileOnly files(...)` dependencies in `afterEvaluate`.
- `buildVariant`: Expected `Debug` or `Release`; used to derive:
  - `dependsOn "assemble${variant}"`
  - AAR path: `outputs/aar/${rootProject.name}-${variantLower}.aar`
- `jarOutputDir`: Optional output location for extracted JAR.
- Task `${rootProject.name}Jar` (`Copy`):
  - Unzips AAR, extracts `classes.jar`, renames to `${rootProject.name}.jar`.
- Task `resolveDependencies`:
  - In non-offline mode depends on `assemble${variant}`.
  - Resolves only resolvable configurations whose names start with `variantLower` and exclude `test`.

### Dependencies
- Assumes Android Gradle Plugin library plugin (`com.android.library`) and `android {}` DSL availability.
- Uses Gradle task/model APIs: `pluginManager.withPlugin`, `tasks.withType(JavaCompile)`, `layout.buildDirectory`, configuration resolution.
- Relies on AAR artifact naming convention from AGP/Qt project naming.

### Integration role
Acts as a CMake-to-Gradle bridge for Qt Android builds:
- Receives toolchain-driven properties (`-P...`).
- Enforces deterministic compile and lint/doclint behavior.
- Produces a plain JAR artifact from AAR for downstream Qt packaging/consumption.
- Supports dependency pre-resolution (likely for CI/verification and artifact preparation).

### Risks / edge cases
- `buildVariant` appears required for `assemble${variant}`; missing/invalid values will break task wiring.
- AAR filename convention may drift with AGP changes or custom artifact naming.
- `-Xlint:all` + `-Xdoclint:all,-missing` may surface warnings/noise or break stricter pipelines if warnings are treated as errors elsewhere.
- `includeJars` tokenization is naive (comma split); paths containing commas are unsupported.
- `afterEvaluate` dependency injection can be fragile with configuration-cache/eager model changes.
- `resolveDependencies` intentionally skips offline mode and test configs; may miss some needed artifacts in special setups.

### Study notes
- This script is scoped to `allprojects`, so behavior applies broadly in multi-project builds.
- The `resolveDependencies` filter logic is variant-name based, not attribute-based; worth checking against modern AGP variant APIs if reliability issues appear.
- Commented FIXME indicates known technical debt around resolving tool dependencies (`aapt2`, `lint-gradle`) without full assemble.

