# Research: sources/desktop/qtbase/src/3rdparty/gradle/qt_attribution.json

Source group: `group-013955-9aec2de04bfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/gradle/CMakeLists.txt`
- **Purpose:** Defines how QtBase vendors and installs Gradle wrapper artifacts (`gradlew`, `gradlew.bat`, `gradle.properties`, `gradle/wrapper/*`) as part of Qt’s build/install flow.
- **Important symbols/config:**
  - `gradle_programs`, `gradle_files`, `gradle_wrapper`, `gradle_wrapper_files` classify shipped assets.
  - `Qt${QtBase_VERSION_MAJOR}GradleScripts` custom target exposes these as build sources.
  - `qt_path_join(destination ...)` computes install/copy destination under `.../src/3rdparty/gradle`.
  - `qt_copy_or_install(...)` handles both install-time and copy-time behavior for programs/files/directories.
  - `if(NOT QT_WILL_INSTALL)` uses `qt_internal_copy_at_build_time(...)` for non-install builds.
- **Dependencies:** Qt CMake macros/functions (`qt_path_join`, `qt_copy_or_install`, `qt_internal_copy_at_build_time`) and Qt build vars (`QT_INSTALL_DIR`, `INSTALL_DATADIR`, `QtBase_VERSION_MAJOR`, `QT_WILL_INSTALL`).
- **Integration role:** Bridges upstream Gradle wrapper files into Qt’s Android packaging toolchain so downstream builds have a known wrapper payload.
- **Risks:** Wrapper binaries/properties can drift from attribution metadata version; copy/install path changes could break Android packaging expectations.
- **Study notes:** Verify how this target is consumed by Qt Android deployment scripts and whether wrapper updates require synchronized `qt_attribution.json` changes.

## `sources/desktop/qtbase/src/3rdparty/gradle/LICENSE`
- **Purpose:** Carries legal terms for vendored Gradle wrapper content and transitive components.
- **Important symbols/config:** Primary license text is Apache-2.0 plus an “included components” matrix listing multiple licenses (EPL-1.0, BSD-3-Clause, MIT, CDDL, LGPL-2.1, EDL-1.0, EPL-2.0, MPL-2.0) and corresponding artifacts.
- **Dependencies:** Compliance pipeline and attribution tooling that expects `LICENSE` to satisfy third-party notice obligations.
- **Integration role:** Canonical legal notice file referenced by attribution metadata.
- **Risks:** Long multi-license aggregation is error-prone during wrapper upgrades; missing or stale dependency-license mappings create compliance exposure.
- **Study notes:** Compare this file against the exact Gradle wrapper version in `qt_attribution.json` during updates.

## `sources/desktop/qtbase/src/3rdparty/gradle/REUSE.toml`
- **Purpose:** REUSE compliance annotation for the vendored Gradle directory.
- **Important symbols/config:**
  - `version = 1`.
  - Annotation applies to `["**"]` with `precedence = "closest"`.
  - Declares `SPDX-FileCopyrightText = "Copyright (C) 2024 Gradle Inc."`.
  - Declares `SPDX-License-Identifier = "Apache-2.0"`.
- **Dependencies:** REUSE/SPDX scanning tools used in Qt compliance workflows.
- **Integration role:** Machine-readable fallback licensing metadata across all files in this subtree.
- **Risks:** Potential mismatch with `qt_attribution.json` copyright year (`2025`) and with mixed-license notices in `LICENSE`.
- **Study notes:** Clarify intended scope: wrapper file license vs aggregated transitive license notices.

## `sources/desktop/qtbase/src/3rdparty/gradle/gradle.properties`
- **Purpose:** Default Gradle runtime/build behavior for projects using this wrapper template.
- **Important symbols/config:**
  - `org.gradle.jvmargs=-Xmx3200m -XX:MaxMetaspaceSize=768m ...`.
  - `org.gradle.parallel=true`.
  - Caching/config-cache options present but commented out.
  - `android.useAndroidX=true`.
  - `@EXTRA_PROPERTIES@` placeholder indicates Qt-side templating/substitution hook.
- **Dependencies:** Gradle daemon/JVM; Android builds expecting AndroidX; upstream tooling that replaces `@EXTRA_PROPERTIES@`.
- **Integration role:** Provides baseline performance/memory and Android compatibility defaults used when generating/running Android builds.
- **Risks:** High memory defaults may be unsuitable on constrained environments; unresolved `@EXTRA_PROPERTIES@` would leak template token into final config.
- **Study notes:** Trace where `@EXTRA_PROPERTIES@` is populated and whether it is mandatory or optional per build mode.

## `sources/desktop/qtbase/src/3rdparty/gradle/gradlew`
- **Purpose:** POSIX Gradle wrapper launcher script to run `gradle-wrapper.jar` with environment-aware setup.
- **Important symbols/config:**
  - Resolves `APP_HOME`, handles symlinks, detects OS (`cygwin/msys/darwin/nonstop`).
  - Validates Java via `JAVA_HOME` or PATH.
  - Attempts `ulimit` tuning for file descriptors on supported systems.
  - Uses `DEFAULT_JVM_OPTS='-Dfile.encoding=UTF-8 "-Xmx64m" "-Xms64m"'`.
  - Executes wrapper jar: `-jar "$APP_HOME/gradle/wrapper/gradle-wrapper.jar"`.
- **Dependencies:** POSIX shell features, `java`, `xargs`, `sed`, optional `cygpath` in Cygwin/MSYS.
- **Integration role:** Cross-platform entrypoint used by Qt-managed Android build invocations on Unix-like hosts.
- **Risks:** Shell portability edge cases (BusyBox/non-POSIX shells), env-var quoting/newline limitations noted in script comments, dependency on presence/integrity of wrapper jar.
- **Study notes:** This is generated upstream by Gradle; local edits should be avoided unless regeneration strategy is defined.

## `sources/desktop/qtbase/src/3rdparty/gradle/gradlew.bat`
- **Purpose:** Windows CMD counterpart of wrapper launcher.
- **Important symbols/config:**
  - Sets `APP_HOME`, `APP_BASE_NAME`, `DEFAULT_JVM_OPTS`.
  - Resolves Java from `JAVA_HOME` or `java.exe` on PATH.
  - Executes wrapper jar via `%JAVA_EXE% ... -jar "%APP_HOME%\gradle\wrapper\gradle-wrapper.jar" %*`.
  - Error-path returns non-zero `EXIT_CODE`.
- **Dependencies:** Windows CMD environment and Java runtime.
- **Integration role:** Windows host entrypoint for the same wrapper-based Gradle execution path.
- **Risks:** Relies on CMD quoting/variable expansion behavior; invalid `JAVA_HOME` or missing Java gives hard failure; wrapper jar path must remain stable.
- **Study notes:** Keep parity with `gradlew` when updating wrapper version to avoid host-specific drift.

## `sources/desktop/qtbase/src/3rdparty/gradle/qt_attribution.json`
- **Purpose:** Qt third-party attribution manifest entry for the bundled Gradle wrapper.
- **Important symbols/config:**
  - Identity: `"Id": "android-gradle-wrapper"`, `"Name": "Gradle wrapper"`.
  - Scope: `"QtParts": ["tools"]`, `"QDocModule": "qtcore"`.
  - Source/version: `"Version": "9.3.1"`, GitHub release URL, PURL/CPE templates.
  - Usage: `"QtUsage": "Needed to create Android packages"`.
  - License linkage: `"LicenseId": "Apache-2.0"`, `"LicenseFile": "LICENSE"`.
- **Dependencies:** Qt attribution/reporting tooling and legal/compliance generation.
- **Integration role:** Authoritative metadata connecting vendored files to provenance, versioning, and licensing in Qt docs/compliance output.
- **Risks:** Metadata/version must stay synchronized with actual wrapper scripts/jar; copyright year (`2025`) differs from `REUSE.toml` (`2024`).
- **Study notes:** During upgrades, validate consistency across `qt_attribution.json`, `LICENSE`, `REUSE.toml`, and actual wrapper binaries/properties.

