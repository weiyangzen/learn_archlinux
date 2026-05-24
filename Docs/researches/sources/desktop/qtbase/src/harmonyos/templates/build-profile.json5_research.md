# Research: sources/desktop/qtbase/src/harmonyos/templates/build-profile.json5

Source group: `group-014415-2772867a35ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/harmonyos/templates/CMakeLists.txt`

- **Purpose**: Defines how HarmonyOS template assets are tracked and installed/copied as part of QtBase build/install flows.
- **Important symbols/configuration**:
  - `template_files`: top-level template files (`build-profile.json5`, `hvigorfile.ts`, `oh-package.json5`, `README.md`).
  - `template_directories`: template folders (`AppScope`, `entry`, `hvigor`).
  - Custom target: `Qt${QtBase_VERSION_MAJOR}HarmonyOSTemplates` (source-tracking target for IDE/build visibility).
  - `destination`: computed via `qt_path_join(... "src/harmonyos/templates")` under Qt install data dir.
  - `qt_copy_or_install(...)`: dual-mode copy/install helper for files and directories.
  - `if(NOT QT_WILL_INSTALL) ... qt_internal_copy_at_build_time(...)`: ensures artifacts exist in build tree when not doing install.
- **Dependencies**:
  - Qt’s internal CMake API/macros: `qt_path_join`, `qt_copy_or_install`, `qt_internal_copy_at_build_time`.
  - Variables from broader Qt build context: `QtBase_VERSION_MAJOR`, `QT_INSTALL_DIR`, `INSTALL_DATADIR`, `QT_WILL_INSTALL`.
- **Integration role**: Bridges HarmonyOS template content into Qt distribution artifacts so downstream users/tools can scaffold/use a DevEco project template.
- **Risks**:
  - Missing/renamed files or directories will break packaging/copy steps.
  - Relies on Qt internal CMake helpers; behavior changes there affect template deployment.
- **Study notes**:
  - This file is packaging-oriented, not build-logic-heavy.
  - Key behavior split is install-time vs build-time staging.

---

## `sources/desktop/qtbase/src/harmonyos/templates/README.md`

- **Purpose**: User-facing guide for running a Qt app inside an OpenHarmony/DevEco project template.
- **Important symbols/configuration**:
  - Required edit: `entry/src/main/ets/qability/QAbility.ts` → `qtApplicationName` (example `libwidgettest.so`).
  - Required library drop location: `entry/libs/<architecture>/`.
  - Example architectures: `x86_64`, `arm64-v8a`.
  - Typical required shared objects: app `.so`, `libqohos.so`, Qt runtime libs (e.g., `libQt5Core.so`, `libQt5Gui.so`, `libQt5Widgets.so`).
- **Dependencies**:
  - DevEco Studio toolchain.
  - Prebuilt Qt-for-OpenHarmony outputs (`ohos-qt5` reference link).
  - User’s Qt application binary and its transitive shared-library set.
- **Integration role**: Operational handoff doc connecting packaged template to actual app deployment on emulator/device.
- **Risks**:
  - Qt5-specific wording/libs may drift if template evolves to Qt6 naming/layout.
  - Manual library copying is error-prone (missing transitive deps, wrong ABI folder).
  - External prerequisite link may age or become inaccessible.
- **Study notes**:
  - Read as deployment checklist; it explains runtime wiring expectations more than build mechanics.
  - `readelf` mention indicates dependency closure is user responsibility.

---

## `sources/desktop/qtbase/src/harmonyos/templates/build-profile.json5`

- **Purpose**: HarmonyOS build profile defining app product, SDK/runtime target, build modes, and module-target mapping.
- **Important symbols/configuration**:
  - `compatibleSdkVersion: "5.0.0(12)"`.
  - `runtimeOS: "HarmonyOS"`.
  - Build modes: `debug`, `release`.
  - One module: `entry` with `srcPath: "./entry"`.
  - Module target `default` applies to product `default`.
- **Dependencies**:
  - Consumed by HarmonyOS/DevEco build tooling (Hvigor ecosystem).
  - Assumes existence of `entry/` module directory.
- **Integration role**: Central project build metadata that binds template filesystem structure to HarmonyOS product/build variants.
- **Risks**:
  - SDK pin may become outdated versus installed DevEco SDK.
  - Empty `signingConfigs` can block device deployment until configured.
  - Single-module assumption may limit extensibility without edits.
- **Study notes**:
  - JSON5 trailing commas indicate parser expects JSON5-capable tooling.
  - Product/target names are tightly coupled (`default`).

---

## `sources/desktop/qtbase/src/harmonyos/templates/hvigorfile.ts`

- **Purpose**: Minimal Hvigor task configuration entrypoint.
- **Important symbols/configuration**:
  - Imports `appTasks` from `@ohos/hvigor-ohos-plugin`.
  - Exports config:
    - `system: appTasks` (built-in plugin pipeline).
    - `plugins: []` (no custom extensions enabled by default).
- **Dependencies**:
  - Node/TypeScript-based Hvigor runtime.
  - Package `@ohos/hvigor-ohos-plugin`.
- **Integration role**: Activates standard HarmonyOS app build task graph for this template.
- **Risks**:
  - Plugin version/API mismatch can break project task execution.
  - Empty custom plugin list means no project-specific build hooks by default.
- **Study notes**:
  - Intentional “thin” config; most behavior delegated to official plugin defaults.

---

## `sources/desktop/qtbase/src/harmonyos/templates/oh-package.json5`

- **Purpose**: HarmonyOS package manifest for project metadata and JS/TS dev dependencies.
- **Important symbols/configuration**:
  - `modelVersion: "5.0.0"`.
  - `name: "ohosqttemplate"`, `version: "1.0.0"`.
  - Dev deps: `@ohos/hypium` (test framework), `@ohos/hamock` (mocking).
  - `dependencies: {}` (no runtime JS deps declared).
- **Dependencies**:
  - HarmonyOS package management/tooling expecting `oh-package.json5`.
  - Availability of pinned devDependency versions.
- **Integration role**: Defines package identity and tooling dependencies needed for build/test workflows around the template app.
- **Risks**:
  - Placeholder/empty metadata fields (`license`, `author`, `description`, `main`) reduce production readiness.
  - Version pinning may age; incompatibility with newer toolchains possible.
- **Study notes**:
  - Focus is scaffold baseline, not finalized app metadata.
  - Works with `hvigorfile.ts` and `build-profile.json5` as the project config triad.

