# Research: sources/desktop/qtbase/src/3rdparty/gradle/gradle/wrapper/gradle-wrapper.properties

Source group: `group-013956-cb0bd84a4e1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/src/3rdparty/gradle/gradle/wrapper/gradle-wrapper.jar](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/gradle/gradle/wrapper/gradle-wrapper.jar)
- **Purpose**: Vendored Gradle Wrapper runtime JAR used by `gradlew` to resolve/install a Gradle distribution and then bootstrap Gradle execution.
- **Important symbols/config**:
  - `Main-Class: org.gradle.wrapper.GradleWrapperMain` (from manifest).
  - Core wrapper classes present: `WrapperExecutor`, `WrapperConfiguration`, `Download`, `Install`, `PathAssembler`, `PropertiesFileHandler`, `GradleUserHomeLookup`.
  - CLI parser stack embedded (`org.gradle.cli.*`) for wrapper args (`--gradle-user-home`, `--quiet`, `-D...` handling visible in class strings).
  - Safety-related classes/features visible: `PathTraversalChecker`, ZIP entry safe-path checks, optional SHA-256 verification path (`distributionSha256Sum` support), file locking via `ExclusiveFileAccessManager`.
- **Dependencies**:
  - Java runtime APIs (`java.net`, `java.util.zip`, `java.nio`, `java.security`, file locking/channels).
  - Network access for distribution download.
  - Local wrapper properties and Gradle user-home properties.
- **Integration role**:
  - Reads sibling `gradle-wrapper.properties`, computes cache/install paths, downloads ZIP if needed, unpacks to wrapper cache, then launches Gradle distribution classes.
  - Serves as the bootstrap bridge between repository scripts and external Gradle binaries.
- **Risks**:
  - Binary third-party artifact: low code transparency in-repo, harder to audit than source.
  - Supply-chain exposure if remote distribution source is compromised.
  - Integrity checks are code-supported but depend on properties (not guaranteed unless checksum configured).
  - Network/proxy/auth paths can fail in locked-down/offline environments.
- **Study notes**:
  - Archive contains 33 entries (~76 KB), focused wrapper-only surface (no full Gradle runtime).
  - Manifest has `SPDX-License-Identifier: Apache-2.0` and `Enable-Native-Access: ALL-UNNAMED`.
  - Class files appear minified/optimized (R8 metadata strings present), so deeper behavior review needs bytecode decompilation tooling.

## [sources/desktop/qtbase/src/3rdparty/gradle/gradle/wrapper/gradle-wrapper.properties](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/gradle/gradle/wrapper/gradle-wrapper.properties)
- **Purpose**: Runtime configuration consumed by `WrapperExecutor` to choose download source, cache locations, and network behavior.
- **Important symbols/config**:
  - `distributionUrl=https://services.gradle.org/distributions/gradle-9.3.1-bin.zip` pins target Gradle distribution/version.
  - `distributionBase=GRADLE_USER_HOME`, `distributionPath=wrapper/dists` control unpack/cache base path.
  - `zipStoreBase=GRADLE_USER_HOME`, `zipStorePath=wrapper/dists` control ZIP storage cache path.
  - `networkTimeout=10000` sets download connect/read timeout (ms).
  - `validateDistributionUrl=true` enables URL validation path in wrapper config handling.
- **Dependencies**:
  - External host `services.gradle.org` unless artifact already cached.
  - `GRADLE_USER_HOME` resolution (default typically under user home if not overridden).
- **Integration role**:
  - This file is the contract between `gradlew` bootstrap JAR and environment-specific download/caching behavior.
  - Directly determines whether builds are reproducible across machines and how first-run bootstrap behaves.
- **Risks**:
  - No `distributionSha256Sum` present, so checksum pinning is not explicitly configured here.
  - Hard external URL can be brittle under corporate proxy/firewall/offline CI.
  - `10000ms` timeout may be too short for slow or high-latency networks.
- **Study notes**:
  - Configuration is internally consistent (`distribution*` and `zipStore*` both under `GRADLE_USER_HOME/wrapper/dists`).
  - `-bin` distribution omits Gradle sources/docs; smaller download, less local reference material.

