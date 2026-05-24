# Research: sources/desktop/qtbase/examples/network/CMakeLists.txt

Source group: `group-013516-5bee279cf720`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/network/CMakeLists.txt`

- **Purpose**: CMake-side example registration gate for Qt Network examples in `qtbase/examples/network`.
- **Important symbols/configuration**:
  - Global gate: `if(NOT TARGET Qt6::Network) return()`.
  - Platform/build gates: skips `dnslookup` on `INTEGRITY`, `ANDROID`, `WASM`.
  - UI dependency gate: most examples require `TARGET Qt6::Widgets`.
  - Feature gates:
    - `QT_FEATURE_processenvironment` → `network-chat`
    - `QT_FEATURE_ssl` → `securesocketclient`
    - `QT_FEATURE_dtls` → `secureudpserver`, `secureudpclient`
    - `QT_FEATURE_sctp` → `multistreamserver`, `multistreamclient`
  - Registration primitive: `qt_internal_add_example(<name>)`.
- **Dependencies**:
  - Required: `Qt6::Network`.
  - Conditional: `Qt6::Widgets`, feature flags (`ssl`, `dtls`, `sctp`, `processenvironment`), platform flags (`WASM`, `ANDROID`, `INTEGRITY`).
- **Integration role**: Drives which example subprojects are included in CMake builds, aligning example availability with configured Qt features/platform.
- **Risks**:
  - Build-system drift risk versus qmake file (`network.pro`) if example lists/conditions diverge.
  - Hidden feature coupling: examples silently excluded when feature flags are off, which can confuse test coverage expectations.
- **Study notes**:
  - Compare this file against `network.pro` when auditing parity.
  - Track `WASM` exceptions: some examples excluded, others (`http`, `rsslisting`) still included under Widgets.

## `sources/desktop/qtbase/examples/network/README`

- **Purpose**: High-level orientation text for the network examples set.
- **Important symbols/configuration**: none (plain documentation).
- **Dependencies**: Conceptual dependency on Qt network classes and main Qt docs (“Examples” section).
- **Integration role**: Entry-point documentation telling readers what the directory demonstrates and where full docs live.
- **Risks**:
  - Very generic; does not map examples to required features/platform constraints.
- **Study notes**:
  - Use as context only; rely on build files for authoritative inclusion logic.

## `sources/desktop/qtbase/examples/network/network.pro`

- **Purpose**: qmake-side subdirs project file controlling inclusion of network examples.
- **Important symbols/configuration**:
  - Module gate: `requires(qtHaveModule(network))`.
  - Project type: `TEMPLATE = subdirs`.
  - Config dependency: `QT_FOR_CONFIG += network-private`.
  - Platform gate: `!integrity: SUBDIRS += dnslookup`.
  - Widgets gate: `qtHaveModule(widgets) { ... }` around most examples.
  - Feature gates mirror CMake intent:
    - `qtConfig(processenvironment)` → `network-chat`
    - `qtConfig(ssl)` → `securesocketclient`
    - `qtConfig(dtls)` → `secureudpserver secureudpclient`
    - `qtConfig(sctp)` → `multistreamserver multistreamclient`
  - Shared example assets: `EXAMPLE_FILES = shared`.
- **Dependencies**:
  - qmake feature checks (`qtHaveModule`, `qtConfig`), Network and optionally Widgets modules.
- **Integration role**: Legacy/parallel build-system manifest for example subdirectories; important for environments still using qmake-based example builds.
- **Risks**:
  - Potential parity mismatch with CMake conditions (`ANDROID`/`WASM` are explicit in CMake but not visible here).
  - `network-private` config dependency may introduce tighter coupling than expected for examples.
- **Study notes**:
  - When validating cross-build reproducibility, diff `SUBDIRS` + condition logic against CMake.
  - Check whether `shared` assets are required by multiple examples during packaging/tests.

