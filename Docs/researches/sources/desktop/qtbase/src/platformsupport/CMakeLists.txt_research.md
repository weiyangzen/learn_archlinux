# Research: sources/desktop/qtbase/src/platformsupport/CMakeLists.txt

Source group: `group-014500-e2ee331dab6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/platformsupport/CMakeLists.txt`

**Purpose**
- Top-level build gate for Qt `platformsupport` submodules.
- Conditionally includes platform support components based on target platform (`WASM`) and enabled Qt feature flags.

**Important Symbols / Configuration**
- `if(NOT WASM)`: excludes some native-only support when building for WebAssembly.
- `QT_FEATURE_*` flags used as feature toggles:
  - Input-related: `evdev`, `vxworksevdev`, `integrityhid`, `libinput`, `tslib`, `xkbcommon`.
  - Display/KMS: `kms`.
- `add_subdirectory(...)` entries:
  - `devicediscovery`, `fbconvenience` (non-WASM only)
  - `input` (if any input stack is enabled)
  - `kmsconvenience` (if KMS feature is enabled)

**Dependencies**
- Depends on upstream configuration that defines `WASM` and `QT_FEATURE_*` cache/option variables.
- Depends on presence of corresponding subdirectories and their own `CMakeLists.txt`.

**Integration Role**
- Acts as a routing layer between Qt configure-time feature detection and actual compilation of platform support modules.
- Prevents unnecessary or incompatible platform code from entering the build graph.

**Risks / Gotchas**
- Conditional expression includes `OR (QT_FEATURE_libinput AND QT_FEATURE_xkbcommon)` even though `QT_FEATURE_libinput` alone already triggers `input`; this may be legacy/redundant logic that can confuse maintainers.
- Misconfigured feature flags can silently omit critical support modules (e.g., input backend not built).
- WASM guard means native convenience layers are intentionally unavailable there; cross-target assumptions can break if not accounted for.

**Study Notes**
- To understand actual behavior, trace where each `QT_FEATURE_*` is defined (Qt feature system / configure checks).
- Review submodule CMake files (`input`, `devicediscovery`, `fbconvenience`, `kmsconvenience`) to map each flag to concrete sources and external libs.
- Useful follow-up: generate and inspect CMake configure logs to confirm which branches are active for a given target/toolchain.

