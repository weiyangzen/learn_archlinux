# Research: sources/desktop/qtbase/mkspecs/features/wasm/default_pre.prf

Source group: `group-013799-d5c0f2bc7442`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/features/wasm/default_pre.prf`
- **Purpose**: Minimal wasm pre-feature entrypoint; composes two feature files.
- **Important symbols/config**: `load(emcc_ver)`, `load(default_pre)` only.
- **Dependencies**: Requires `emcc_ver.prf` (same feature set) and Qt’s generic `default_pre` feature.
- **Integration role**: Ensures Emscripten-version logic is loaded before/with standard pre-configuration in wasm builds.
- **Risks**: No guards or fallback; failure to locate either loaded feature will break qmake feature processing.
- **Study notes**: This file is orchestration-only; behavior is entirely delegated to loaded features.

### `sources/desktop/qtbase/mkspecs/features/wasm/emcc_ver.prf`
- **Purpose**: Centralizes Emscripten version policy and compatibility checks.
- **Important symbols/config**:
  - `qtEmccRecommendedVersion()` returns hardcoded recommended version `4.0.7`.
  - `qtSystemEmccVersion()` runs `emcc -v`, extracts token at position `9` from the matched line.
  - `qtConfTest_emccVersion()`:
    - warns when current toolchain differs from recommended (unless `QT_EMCC_VERSION` is predefined),
    - errors for app templates when Qt was built with different Emscripten (`QT_EMCC_VERSION` mismatch).
- **Dependencies**: Relies on external `emcc` executable and qmake functions `system/find/section/contains/equals`.
- **Integration role**: Called by `wasm.prf` at configure time to prevent runtime/ABI drift between Qt build and app build toolchains.
- **Risks**:
  - Version parsing is brittle (fixed field index from `emcc -v` output format).
  - Hardcoded recommended version can age quickly.
  - Behavior differs for apps vs libs (strict error for apps only).
- **Study notes**: Distinguish “recommended-version warning” from “Qt-build-version hard error”; they are separate gates.

### `sources/desktop/qtbase/mkspecs/features/wasm/wasm.prf`
- **Purpose**: Main qmake feature for Qt WebAssembly builds; sets emcc flags, wasm packaging artifacts, threading/memory defaults, and shell-file generation.
- **Important symbols/config**:
  - Runtime exports: `EXPORTED_RUNTIME_METHODS` baseline plus `QT_WASM_EXTRA_EXPORTED_METHODS`.
  - JS export symbol: `QT_WASM_EXPORT_NAME` or sanitized `${TARGET}_entry`.
  - Threading (`qtConfig(thread)`): adds `-pthread`, default `PTHREAD_POOL_SIZE=4`, override via `QT_WASM_PTHREAD_POOL_SIZE`.
  - Memory defaults:
    - `ALLOW_MEMORY_GROWTH`,
    - `INITIAL_MEMORY` default `50MB` (override `QT_WASM_INITIAL_MEMORY`),
    - `MAXIMUM_MEMORY` default `16GB` if `MEMORY64=1`, else `4GB` (override `QT_WASM_MAXIMUM_MEMORY`).
  - SIMD path (`qtConfig(sse2)`): adds `-msimd128 -msse -msse2`.
  - Shared/module mode:
    - app => `-s MAIN_MODULE=1`,
    - non-static lib => `-s SIDE_MODULE=1`.
  - Optional feature flags:
    - `qtConfig(wasm-jspi)` => `-sJSPI`,
    - `qtConfig(wasm-exceptions)` => `-fwasm-exceptions`.
  - App packaging:
    - forces target output to `.js`,
    - generates `${TARGET}.html` from `wasm_shell.html` with placeholders (`@APPNAME@`, `@APPEXPORTNAME@`, `@PRELOAD@`),
    - copies `qtloader.js` and `qtlogo.svg`,
    - adds `shellfiles` target.
  - Debug source maps: `-gsource-map` + `--source-map-base` default `http://localhost:8000/`, override `QT_WASM_SOURCE_MAP_BASE`.
  - Library standalone post-link (`!static lib`): extra `QMAKE_POST_LINK` to produce `.js`.
  - Always runs `qtConfTest_emccVersion()`.
- **Dependencies**:
  - Qt config vars/features (`QT_FOR_CONFIG += core-private`, `qtConfig(...)`, `QMAKE_*`).
  - Assets from plugin path (`wasm_shell.html`, `qtloader.js`, `qtlogo.svg`) from installed plugins or in-tree fallback.
  - External Emscripten toolchain and ports include dir (`$HOME/.emscripten_ports/openssl/include`).
- **Integration role**: This is the wasm build-policy layer linking qmake project metadata to Emscripten compile/link behavior and generated web host artifacts.
- **Risks**:
  - Fixed defaults may not fit all apps (pool size hangs noted in comment, memory ceilings, source-map-base hardcoded localhost).
  - OpenSSL include path assumes user-home ports layout.
  - Multiple conditional modes (thread/shared/simd/jspi/exceptions) can interact and produce hard-to-debug link/runtime behavior.
  - Build success depends on shell assets existing at expected plugin paths.
- **Study notes**:
  - Read in three phases: global flags, app-only artifact generation, lib-only post-link path.
  - `TARGET` mutation to `.js` is a key behavioral pivot for app templates.
  - Version check from `emcc_ver.prf` is enforced here, so this file is both configuration and policy gate.

