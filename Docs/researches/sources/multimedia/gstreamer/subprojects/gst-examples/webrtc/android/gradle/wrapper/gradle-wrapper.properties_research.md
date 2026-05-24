# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/gradle/wrapper/gradle-wrapper.properties

Source group: `group-024052-5ab88c005329`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/gradle/wrapper/gradle-wrapper.jar`

**Purpose**
- Binary Gradle Wrapper runtime JAR used to bootstrap Gradle for this Android subproject without requiring a preinstalled Gradle.

**Important symbols / configuration surface (from class inventory)**
- Entry point and orchestration: `org.gradle.wrapper.GradleWrapperMain`, `WrapperExecutor`, `WrapperConfiguration`.
- Download/install pipeline: `Download`, `Install`, `PathAssembler`, `GradleUserHomeLookup`, `SystemPropertiesHandler`.
- Safety/locking helpers: `org.gradle.internal.file.PathTraversalChecker`, `...locking.ExclusiveFileAccessManager`.
- CLI parsing layer bundled inside wrapper: `org.gradle.cli.*` (`CommandLineParser`, `ParsedCommandLine`, etc.).
- Metadata present: `META-INF/MANIFEST.MF`, `META-INF/LICENSE`.

**Dependencies**
- Java runtime (standard library), filesystem, ZIP handling, HTTP(S) networking.
- External Gradle distribution endpoint configured via companion `gradle-wrapper.properties`.

**Integration role**
- Sits under Android project `gradle/wrapper/`; expected to be invoked by `gradlew` scripts.
- Reads wrapper properties, resolves/downloads Gradle distribution, verifies/installs, then launches Gradle.

**Risks**
- Opaque binary in repo: hard to audit by source-level review.
- Supply-chain risk if JAR content diverges from official Gradle wrapper for the declared version.
- Wrapper bootstrapping includes network download path; trust depends on URL validation + TLS + endpoint integrity.
- Local cache/lock behavior can cause CI or shared-runner contention issues if environment is unusual.

**Study notes**
- Verify provenance with checksum against official Gradle 8.11.1 wrapper artifacts.
- Keep wrapper JAR and `gradle-wrapper.properties` version-aligned during upgrades.
- If deeper audit is needed: unpack + inspect classes (`jar tf`, `javap`) and compare with upstream Gradle wrapper source/tag.

---

## `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/gradle/wrapper/gradle-wrapper.properties`

**Purpose**
- Declares how the wrapper locates, downloads, validates, and caches the Gradle distribution.

**Important configuration**
- `distributionUrl=https://services.gradle.org/distributions/gradle-8.11.1-bin.zip`
  - Pins Gradle to `8.11.1` and uses `-bin` package (runtime, no docs/sources bundle).
- `distributionBase=GRADLE_USER_HOME`
- `distributionPath=wrapper/dists`
- `zipStoreBase=GRADLE_USER_HOME`
- `zipStorePath=wrapper/dists`
  - Cache location anchored under Gradle user home.
- `networkTimeout=10000`
  - 10s timeout for network operations.
- `validateDistributionUrl=true`
  - Enables URL validation safeguard in wrapper flow.

**Dependencies**
- Requires outbound HTTPS access to `services.gradle.org` (or mirror/proxy if overridden externally).
- Depends on wrapper JAR logic to honor these properties.

**Integration role**
- Primary policy file consumed by `gradle-wrapper.jar` at bootstrap.
- Defines reproducible Gradle version for this Android WebRTC example build.

**Risks**
- `networkTimeout=10000` may be aggressive in slow/remote CI networks.
- Availability risk if `services.gradle.org` is blocked/unreachable in target environments.
- Version pin can become stale; security/compatibility updates require explicit bump.

**Study notes**
- For hermetic/offline builds, consider internal mirror plus checksum verification policy.
- Track Gradle version against Android plugin/toolchain compatibility before upgrades.

