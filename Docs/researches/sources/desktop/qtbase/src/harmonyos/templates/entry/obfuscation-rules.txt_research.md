# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/obfuscation-rules.txt

Source group: `group-014420-f02884c77615`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/harmonyos/templates/entry/build-profile.json5`

- **Purpose**: HarmonyOS module build profile template for the `entry` HAP, including native build wiring, release obfuscation settings, and build targets.
- **Important symbols/configuration**:
  - `apiType: 'stageMode'`: uses Stage model app structure.
  - `buildOption.externalNativeOptions`:
    - `path: ./src/main/cpp/CMakeLists.txt` connects native C++ build.
    - `abiFilters: ["x86_64", "arm64-v8a"]` limits produced native ABIs.
  - `buildOptionSet[release].arkOptions.obfuscation.ruleOptions`:
    - `enable: true`
    - `files: ["./obfuscation-rules.txt"]`
  - `targets`: `default`, `ohosTest`.
- **Dependencies**:
  - Native toolchain via CMake.
  - Ark/ArkGuard obfuscation pipeline.
  - Local `obfuscation-rules.txt`.
- **Integration role**: Central per-module build contract tying Qt/native artifacts into HarmonyOS packaging and distinguishing regular vs test targets.
- **Risks**:
  - ABI filtering may exclude devices if additional ABIs are needed.
  - Obfuscation enabled for release with placeholder rules can break reflection/name-dependent logic if rules are incomplete.
  - Trailing commas and JSON5 syntax are expected; migrating to strict JSON tooling would fail.
- **Study notes**:
  - Verify how `ohosTest` is consumed in this repo’s CI/test flow.
  - Check whether Qt HarmonyOS runtime expects additional ABIs or flags.
  - Map release obfuscation defaults against actual ETS/JS/native symbol usage.

---

### `sources/desktop/qtbase/src/harmonyos/templates/entry/hvigorfile.ts`

- **Purpose**: Minimal Hvigor build entrypoint for the module.
- **Important symbols/configuration**:
  - `import { hapTasks } from '@ohos/hvigor-ohos-plugin'`.
  - `system: hapTasks` selects built-in HarmonyOS HAP task graph.
  - `plugins: []` leaves extension hook empty.
- **Dependencies**:
  - `@ohos/hvigor-ohos-plugin`.
  - Hvigor runtime expecting this default export shape.
- **Integration role**: Activates standard HAP build behavior; serves as extension point if custom build plugins are later required.
- **Risks**:
  - No custom plugin safeguards/tasks (linting, extra validation, codegen) are enforced here.
  - Build behavior is tightly coupled to plugin defaults/version.
- **Study notes**:
  - Confirm plugin/version lock strategy elsewhere (`hvigor`/workspace config not shown).
  - If customization is needed, document plugin ordering and side effects.

---

### `sources/desktop/qtbase/src/harmonyos/templates/entry/obfuscation-rules.txt`

- **Purpose**: Template placeholder/documentation for ArkGuard obfuscation rules referenced by release build config.
- **Important symbols/configuration**:
  - Enumerates supported switches (`-disable-obfuscation`, `-compact`, `-remove-log`, etc.).
  - Lists keep directives (`-keep-property-name`, `-keep-global-name`).
  - Includes reference URL to Ark frontend/ArkGuard README.
- **Dependencies**:
  - Consumed by `build-profile.json5` release `ruleOptions.files`.
  - Requires ArkGuard-compatible syntax.
- **Integration role**: Policy file controlling minification/renaming behavior at release time.
- **Risks**:
  - Currently comments only; if left unchanged, effective protection/size optimization may be minimal or default-driven.
  - Missing keep rules can cause runtime failures when names are accessed dynamically.
- **Study notes**:
  - Derive concrete keep list from actual API/reflection/global usage.
  - Validate obfuscation output with integration tests before shipping.

---

### `sources/desktop/qtbase/src/harmonyos/templates/entry/oh-package.json5`

- **Purpose**: HarmonyOS package manifest template for module metadata and JS/TS dependency declarations.
- **Important symbols/configuration**:
  - `name: "entry"`, `version: "1.0.0"`, placeholder `description/license/author/main`.
  - `devDependencies`:
    - `@types/libentry.so` from `./src/main/cpp/types/libentry`
    - `@types/libqohos.so` from `./src/main/qt`
  - `dependencies: {}` empty.
- **Dependencies**:
  - Local file-based type packages for native `.so` interop typings.
- **Integration role**: Bridges native Qt/Harmony shared libraries into TypeScript tooling via local type definitions; establishes package identity for the template module.
- **Risks**:
  - File-path-based devDependencies are fragile if template layout changes.
  - Placeholder metadata may leak into generated projects if not replaced.
  - Empty runtime dependencies may hide implicit requirements handled elsewhere.
- **Study notes**:
  - Inspect how generated type stubs are produced/updated.
  - Confirm whether `main` is intentionally blank for this module type.
  - Track where real project metadata substitution occurs in templating flow.

