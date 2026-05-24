# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-java/gradle/wrapper/gradle-wrapper.properties

Source group: `group-024084-c364682139d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-java/gradle/wrapper/gradle-wrapper.jar`

- **Purpose**
  - Bundled Gradle Wrapper bootstrap binary used by `gradlew` to locate/download/unpack a Gradle distribution and launch the actual build.
- **Important symbols / configuration surface**
  - Wrapper entry and flow classes: `org.gradle.wrapper.GradleWrapperMain`, `WrapperExecutor`, `WrapperConfiguration`, `Install`, `Download`, `PathAssembler`, `GradleUserHomeLookup`, `ExclusiveFileAccessManager`, `SystemPropertiesHandler`.
  - CLI parsing classes bundled under `org.gradle.cli.*` (`CommandLineParser`, `ParsedCommandLine`, converters).
  - Embedded metadata:
    - `META-INF/MANIFEST.MF` shows `Implementation-Version: 4.6`.
    - `build-receipt.properties` contains `versionNumber=4.6`.
- **Dependencies**
  - Requires a JVM to run.
  - Uses filesystem read/write and lock behavior for Gradle cache/distribution install.
  - Uses network access for distribution download (URL comes from `gradle-wrapper.properties`).
  - Includes proxy-related auth support (`Download$ProxyAuthenticator`), so proxy/env/system properties can affect behavior.
- **Integration role**
  - Core bootstrap component for the `gst-java` WebRTC sendrecv example build chain; without it, repository-local wrapper execution is not self-contained.
- **Risks**
  - **Version skew:** wrapper JAR metadata is Gradle Wrapper `4.6` while properties request distribution `gradle-5.2.1-bin.zip`; this often works but is an upgrade-risk point and should be validated.
  - Binary artifact in source tree is hard to audit in review/diff workflows.
  - Supply-chain/reliability risk if remote distribution endpoint is unavailable or intercepted (distribution integrity/pinning policies matter).
- **Study notes**
  - Treat as generated infrastructure artifact; prefer regenerating with a known Gradle version when modernizing.
  - If investigating behavior issues, inspect `gradlew`, this JAR metadata, and `gradle-wrapper.properties` together before deeper build debugging.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-java/gradle/wrapper/gradle-wrapper.properties`

- **Purpose**
  - Declares where wrapper stores Gradle and which Gradle distribution ZIP to download.
- **Important symbols / configuration**
  - `distributionBase=GRADLE_USER_HOME`
  - `distributionPath=wrapper/dists`
  - `distributionUrl=https://services.gradle.org/distributions/gradle-5.2.1-bin.zip`
  - `zipStoreBase=GRADLE_USER_HOME`
  - `zipStorePath=wrapper/dists`
- **Dependencies**
  - Depends on Gradle services endpoint availability and TLS trust.
  - Depends on writable `GRADLE_USER_HOME` for cache/install paths.
- **Integration role**
  - Runtime configuration consumed by wrapper JAR; drives exact Gradle runtime selected for the `gst-java` example.
- **Risks**
  - Pins an old Gradle (`5.2.1`), which may have compatibility/security/tooling drift on modern JDKs/environments.
  - No checksum pin visible here; integrity guarantees rely on wrapper/JDK TLS path unless additional verification is configured elsewhere.
- **Study notes**
  - Main upgrade lever is `distributionUrl`; keep this in sync with regenerated wrapper JAR to reduce skew and bootstrap edge cases.

