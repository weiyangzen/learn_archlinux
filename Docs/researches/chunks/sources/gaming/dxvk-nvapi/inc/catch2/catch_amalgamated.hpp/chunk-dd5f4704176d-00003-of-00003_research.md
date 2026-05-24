## File: `sources/gaming/dxvk-nvapi/inc/catch2/catch_amalgamated.hpp` (chunk `...00003-of-00003`)

### Purpose
This chunk is the tail of Catch2’s amalgamated header and defines reporter-facing APIs/types plus reporter registration macros. It wires multiple output formats (JSON, JUnit, SonarQube, TAP, TeamCity, XML) into the test event system.

### Important symbols and configuration
- `defaultListTags`, `defaultListTests`, `printTestRunTotals`: shared helper functions for human-readable listing/summary output.
- Reporter classes (mostly declarations here):
  - `JsonReporter : StreamingReporterBase`
  - `JunitReporter : CumulativeReporterBase`
  - `SonarQubeReporter : CumulativeReporterBase`
  - `TAPReporter : StreamingReporterBase`
  - `TeamCityReporter : StreamingReporterBase`
  - `XmlReporter : StreamingReporterBase`
  - `MultiReporter : IEventListener` (fan-out dispatcher for listeners/reporters)
- Registration infrastructure:
  - `Detail::registerReporterImpl`, `Detail::registerListenerImpl`
  - `ReporterFactory<T>`, `ReporterRegistrar<T>`, `ListenerRegistrar<T>`
  - Macros: `CATCH_REGISTER_REPORTER`, `CATCH_REGISTER_LISTENER`
  - `CATCH_CONFIG_DISABLE` gates macro expansion to no-ops when Catch is disabled.
- Compile-time description detection:
  - `Detail::has_description<T>` with `void_t` to optionally call `T::getDescription()`.

### Dependencies
- Internal Catch2 abstractions: `StreamingReporterBase`, `CumulativeReporterBase`, `IEventListener`, `ReporterConfig`, event/stat structs (`TestRunInfo`, `AssertionStats`, etc.), `XmlWriter`, `JsonObjectWriter`, `JsonArrayWriter`, `Timer`, `StringRef`.
- STL usage in this chunk: `std::stack`, `std::vector`, `std::string`, type traits (`std::true_type`, `std::false_type`), move helpers via Catch wrappers.

### Integration role
- Serves as the reporter extension boundary: custom reporters/listeners can be registered through macros and then discovered by the Catch runtime.
- `MultiReporter` is an orchestration layer that preserves insertion ordering semantics (listeners before reporters) and propagates all test lifecycle callbacks.
- Built-in reporters expose format-specific outputs for CI/tooling ecosystems (e.g., TeamCity service messages, JUnit XML, SonarQube generic test XML).

### Risks / caveats
- Registration relies on static initialization through global registrar objects; this can be sensitive to link-time/unit initialization behavior.
- `MultiReporter` ordering and preference aggregation are correctness-critical; mis-ordered insertion could change callback behavior.
- This chunk is declaration-heavy; behavior details (error handling, output escaping, timing semantics) are not visible here and require implementation sections for full verification.

### Study notes
- If researching reporter behavior, follow implementations of:
  - `MultiReporter::updatePreferences` and callback forwarding
  - JSON/XML writer stack state transitions (`startObject/Array`, `endObject/Array`)
  - Registrar impl functions (`registerReporterImpl`, `registerListenerImpl`)
- For extension work, inspect macro usage sites (`CATCH_REGISTER_REPORTER` / `CATCH_REGISTER_LISTENER`) to confirm discovery in this amalgamated build mode.
