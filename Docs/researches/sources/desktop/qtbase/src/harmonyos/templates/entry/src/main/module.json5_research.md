# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/module.json5

Source group: `group-014421-91db407e1c0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/module.json5`

### Purpose
Template-level HarmonyOS module descriptor for the `entry` module. It defines the app entry ability (`QAbility`), startup behavior, routing/pages, supported device types, and intent/skill exposure (including file-sharing actions).

### Important symbols / configuration
- `module.name/type`: `entry` / `entry` marks this as the installable app entry module.
- `srcEntry`: `./ets/qabilitystage/QAbilityStage.ets` (module stage entry).
- `mainElement`: `QAbility` (primary ability exposed by the module).
- `pages`: `$profile:main_pages` (profile-driven page list indirection).
- Template placeholders:
  - `%%INSERT_MODULE_DESCRIPTION%%`
  - `%%INSERT_DEVICE_TYPES%%`
  - `%%INSERT_PERMISSIONS%%`
- Delivery/install flags:
  - `deliveryWithInstall: true`
  - `installationFree: false`
- Ability block (`name: QAbility`):
  - Code entry: `./ets/qability/QAbility.ets`
  - `launchType: specified`
  - UI/resource bindings via `$string`, `$media`, `$color`
  - `exported: true`, `isolationProcess: true`, `continuable: true`
- `skills`:
  - Entities/actions include home + `ohos.want.action.sendData`
  - URI filters for `file` scheme with UTDs:
    - `general.text`, `general.png`, `general.jpeg`
    - `maxFileSupported: 10` each
- Metadata:
  - `enable.remove.starting.window = true`

### Dependencies
- ETS sources:
  - `ets/qabilitystage/QAbilityStage.ets`
  - `ets/qability/QAbility.ets`
- Resource/profile namespaces:
  - `$profile:main_pages`
  - `$string:*`, `$media:*`, `$color:*`
- HarmonyOS intent/skill/UTD semantics (`entity.system.home`, `action.system.home`, sendData action).

### Integration role
Acts as the central manifest template for Qt’s HarmonyOS entry module generation. It wires runtime ability classes, resources, and intent contracts so generated apps can launch from home and accept file-share payloads.

### Risks / attention points
- `exported: true` plus send/share action broadens external invocation surface; validation of inbound file payloads is critical.
- Placeholder tokens must be concretely filled by generation tooling; unresolved placeholders would break packaging/compliance.
- `isolationProcess: true` may improve isolation but can increase process/memory overhead.
- `requestPermissions` is currently templated/empty; missing required permissions could cause runtime failures for related features.
- `launchType: specified` and home/sendData skill combination should be checked for expected task/instance behavior.

### Study notes
- This is JSON5 (comments/trailing commas/single quotes appear), so strict JSON parsers are not sufficient.
- Good follow-up files for behavior tracing are the referenced ETS entries and the profile file behind `main_pages`.

