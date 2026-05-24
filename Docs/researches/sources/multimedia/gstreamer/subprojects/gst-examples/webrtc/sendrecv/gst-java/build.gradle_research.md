# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-java/build.gradle

Source group: `group-024083-18af1fd0989e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-java/Dockerfile`

- **Purpose**: Multi-stage container build for the Java WebRTC send/receive example; first compiles a fat JAR with Gradle, then runs it in a runtime image with GStreamer + WebRTC-related plugins.
- **Important symbols/config**:
  - Build stage: `FROM gradle:5.1.1-jdk11`, `RUN gradle build`.
  - Runtime stage: `FROM openjdk:10`.
  - Installs broad GStreamer stack including `gstreamer1.0-nice` (critical for ICE/libnice).
  - Entrypoint runs `java -jar /gst-java.jar --peer-id=1 --server=ws://signalling:8443` after `sleep 10`.
  - Explicit OpenSSL downgrade to `openssl_1.1.0j-1~deb9u1_amd64.deb` due to historical compatibility note.
- **Dependencies**: Debian/apt packages for GStreamer runtime, external curl URL for legacy OpenSSL `.deb`, artifact from Gradle build output `build/libs/work.jar`.
- **Integration role**: Runtime container for the Java participant in the sendrecv WebRTC example; assumes an external signaling service reachable as host `signalling` on port `8443`.
- **Risks**:
  - **Security/maintenance**: very old base images (`openjdk:10`, Gradle 5.1.1) and forced legacy OpenSSL package.
  - **Reproducibility**: remote `.deb` URL may disappear; apt package set may drift.
  - **Operational fragility**: fixed 10-second wait and hard-coded peer/server arguments.
- **Study notes**:
  - Verify whether the OpenSSL rollback is still needed with current GStreamer/Debian.
  - Check if runtime can move to modern LTS JDK and pinned package versions.
  - Confirm artifact name `work.jar` is stable (depends on Gradle project naming).

---

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-java/build.gradle`

- **Purpose**: Defines Java build, dependency resolution, and packaging into an executable “fat jar”.
- **Important symbols/config**:
  - `sourceCompatibility` / `targetCompatibility` set to Java 8.
  - Repositories: `mavenCentral()`.
  - Main class in manifest: `WebrtcSendRecv`.
  - Fat-jar logic: unzips all `configurations.compile` artifacts into output JAR.
- **Dependencies**:
  - GStreamer bindings: `jna:5.2.0`, `gst1-java-core:0.9.4`.
  - Signaling/client stack: `async-http-client:2.7.0`, `jackson-databind:2.9.8`.
  - Logging: `slf4j-simple:1.8.0-beta2`.
- **Integration role**: Produces self-contained executable consumed by Docker runtime stage as `/gst-java.jar`.
- **Risks**:
  - Uses deprecated Gradle `compile` configuration (migration risk on newer Gradle).
  - Older dependency versions (notably Jackson 2.9.x) may carry known CVEs.
  - Fat-jar merge can cause resource/class conflicts without relocation rules.
  - Java 8 bytecode target + newer build/runtime JDK mix may hide compatibility edges.
- **Study notes**:
  - Identify where `WebrtcSendRecv` is defined and how CLI args map to signaling/pipeline setup.
  - Evaluate migration to `implementation`/`runtimeOnly` and modern Gradle plugin conventions.

---

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-java/gradlew`

- **Purpose**: Unix Gradle Wrapper launcher script; bootstraps `gradle-wrapper.jar` with local Java runtime.
- **Important symbols/config**:
  - Resolves `APP_HOME`, sets `CLASSPATH=$APP_HOME/gradle/wrapper/gradle-wrapper.jar`.
  - Detects OS (`cygwin`, `darwin`, `msys`, `nonstop`) and adapts path/arg handling.
  - Validates `JAVA_HOME` or falls back to `java` on `PATH`.
  - Invokes `org.gradle.wrapper.GradleWrapperMain`.
- **Dependencies**: Requires wrapper JAR/properties files in `gradle/wrapper` and a usable JVM.
- **Integration role**: Standardized project build entrypoint across Unix-like environments, independent of system Gradle installation.
- **Risks**:
  - Wrapper version (implied by wrapper files, not shown here) may be outdated.
  - Complex shell quoting/path conversion logic can break on unusual environments.
- **Study notes**:
  - Treat as generated infrastructure; usually version-controlled but not manually edited.
  - For supply-chain review, inspect corresponding `gradle-wrapper.properties` distribution URL/checksum (not provided in this chunk).

---

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/sendrecv/gst-java/gradlew.bat`

- **Purpose**: Windows counterpart of Gradle Wrapper startup script.
- **Important symbols/config**:
  - Resolves `%APP_HOME%`, sets wrapper classpath to `gradle\wrapper\gradle-wrapper.jar`.
  - Validates `JAVA_HOME` / `java.exe`.
  - Executes `org.gradle.wrapper.GradleWrapperMain` with passed args.
- **Dependencies**: Windows `cmd`, Java runtime, wrapper JAR in expected path.
- **Integration role**: Enables reproducible builds on Windows without requiring globally installed Gradle.
- **Risks**:
  - Same wrapper-version/supply-chain concerns as Unix script.
  - Batch argument handling is less robust than POSIX shell for edge-case quoting.
- **Study notes**:
  - Also generated script; changes should typically come from wrapper regeneration, not manual edits.
  - Cross-platform CI should prefer invoking wrapper (`gradlew`/`gradlew.bat`) to avoid Gradle version skew.

