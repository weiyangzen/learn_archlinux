# Research: sources/desktop/plasma-workspace/runners/locations/plasma-runner-locations.json

Source group: `group-013122-b7ab3a81d09f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/runners/locations/CMakeLists.txt`

- **Purpose**: Builds and installs the `locations` KRunner plugin for Plasma; wires test subdir conditionally.
- **Important symbols/config**:
  - `add_definitions(-DTRANSLATION_DOMAIN="plasma_runner_locations")` binds i18n domain.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/krunner")` registers plugin install location for KRunner discovery.
  - `BUILD_TESTING` gate for `autotests`.
- **Dependencies**:
  - `KF6::KIOCore`, `KF6::KIOWidgets`, `KF6::I18n`, `KF6::Runner`, `KF6::Notifications`.
- **Integration role**: This is the build-system entrypoint connecting source files to KDE Frameworks runtime/plugin loading.
- **Risks**:
  - Missing/changed install namespace would break runner discovery.
  - Translation domain mismatch would silently degrade localization.
- **Study notes**: Verify plugin JSON and CMake target name alignment (`locations`) when tracing load failures.

## `sources/desktop/plasma-workspace/runners/locations/Messages.sh`

- **Purpose**: Extracts translatable strings from `*.cpp` into `plasma_runner_locations.pot`.
- **Important symbols/config**:
  - `$XGETTEXT *.cpp -o $podir/plasma_runner_locations.pot`.
- **Dependencies**:
  - KDE translation tooling env (`XGETTEXT`, `podir`) provided by build/l10n pipeline.
- **Integration role**: Feeds localization catalog generation used with the translation domain defined in CMake.
- **Risks**:
  - Only scans `*.cpp`; strings outside cpp files are ignored.
- **Study notes**: Confirm extraction is triggered in project’s i18n workflow; this script is minimal and convention-driven.

## `sources/desktop/plasma-workspace/runners/locations/locationrunner.cpp`

- **Purpose**: Implements matching/execution logic for file paths and URLs in KRunner.
- **Important symbols/config**:
  - `K_PLUGIN_CLASS_WITH_JSON(LocationsRunner, "plasma-runner-locations.json")` exports plugin metadata.
  - `addSyntax(":q:", ...)` documents runner query behavior.
  - `match(...)`:
    - Early-exits if query looks like executable command (`KShell::splitArgs`, `QFileInfo::isExecutable`) to avoid collision with command runner (BUG 433053 comment).
    - Expands/filter URI via `KUriFilter` (`kshorturifilter`) including env vars (BUG 358221 comment).
    - Local existing file/dir => high relevance “Open …”.
    - Non-local URL with scheme => protocol-aware match:
      - helper/unknown protocols use preferred service or protocol exec info.
      - known browsable protocols use “Go to …”.
      - special text for `mailto:`.
      - normalizes some `https` IDs by appending `/` for dedupe consistency.
  - `run(...)` opens target with `KIO::OpenUrlJob`, UI delegate for error handling, `setRunExecutables(false)` for safety.
- **Dependencies**:
  - Qt: `QUrl`, `QFileInfo`, `QIcon`, etc.
  - KDE: KRunner API, KIO jobs/protocol metadata, KApplicationTrader, KUriFilter, i18n, notification UI delegate.
- **Integration role**: Acts as one KRunner provider focused on “locations” intents; delegates actual opening to KIO/application associations.
- **Risks**:
  - Heuristic boundary with other runners (commands/web search) may still produce ambiguous UX.
  - URL/protocol handling depends on system protocol/service registration quality.
  - Security-sensitive area: mitigated by `setRunExecutables(false)`, but protocol helpers still execute associated apps.
- **Study notes**:
  - Good file to inspect for runner ranking and dedup behavior (`relevance`, `categoryRelevance`, `match.setId`).
  - Comments reference historical bug-driven behavior; useful for regression context.

## `sources/desktop/plasma-workspace/runners/locations/locationrunner.h`

- **Purpose**: Declares `LocationsRunner` as a `KRunner::AbstractRunner` subclass.
- **Important symbols/config**:
  - Overrides: `match(...)`, `run(...)`.
  - `Q_OBJECT` enables Qt meta-object features/signals/slots plumbing.
- **Dependencies**:
  - `<krunner/abstractrunner.h>`, Qt meta-object system.
- **Integration role**: Interface contract consumed by plugin macro/loader and KRunner runtime.
- **Risks**:
  - Signature drift against framework API would break build or runtime dispatch.
- **Study notes**: Minimal header; behavior is entirely in cpp, so most analysis effort belongs there.

## `sources/desktop/plasma-workspace/runners/locations/plasma-runner-locations.json`

- **Purpose**: Plugin metadata and runner behavior flags for Plasma/KPlugin loading.
- **Important symbols/config**:
  - `KPlugin` block: name, description, icon, license, author metadata, extensive translations.
  - `EnabledByDefault: true`.
  - Runner flags:
    - `"X-Plasma-Runner-Unique-Results": true`
    - `"X-Plasma-Runner-Weak-Results": false`
- **Dependencies**:
  - KDE plugin metadata schema (`KPlugin`) and Plasma runner-specific keys.
- **Integration role**: Controls discoverability/presentation in KRunner and informs result handling policy.
- **Risks**:
  - Metadata/key mismatch can prevent load or alter ranking/duplicate behavior.
  - Very large translation surface increases maintenance burden for consistency.
- **Study notes**:
  - Cross-check this JSON with `K_PLUGIN_CLASS_WITH_JSON` filename and CMake install namespace when debugging plugin visibility.

