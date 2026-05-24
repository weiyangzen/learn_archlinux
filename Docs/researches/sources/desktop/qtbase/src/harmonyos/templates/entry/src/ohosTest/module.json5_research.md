# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/ohosTest/module.json5

Source group: `group-014435-d97147495a35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/harmonyos/templates/entry/src/ohosTest/module.json5`

**Purpose**
- Declares a HarmonyOS `feature` test module (`entry_test`) for the template project.
- Defines module metadata and the single test ability (`TestAbility`) entry point.

**Important symbols / configuration**
- `module.name`: `entry_test`
- `module.type`: `feature`
- `mainElement`: `TestAbility`
- `deviceTypes`: `phone`, `tablet`
- Install behavior: `deliveryWithInstall: true`, `installationFree: false`
- `pages`: `$profile:test_pages` (external profile reference)
- Ability config:
  - `name`: `TestAbility`
  - `srcEntry`: `./ets/testability/TestAbility.ets`
  - UI/meta resources via `$string:*`, `$media:icon`, `$color:start_window_background`
  - `exported: true`
  - Skill action/entity: `action.system.home` + `entity.system.home`

**Dependencies**
- ETS source file: `./ets/testability/TestAbility.ets`
- Resource/profile bundles: string/media/color/profile identifiers referenced with `$...` syntax.
- HarmonyOS module/ability schema expectations for `module.json5`.

**Integration role**
- Acts as template manifest wiring test ability into the HarmonyOS app module in Qt’s HarmonyOS template tree.
- Connects runtime launch behavior (`mainElement`, skills) with resource/profile-driven metadata.

**Risks / attention points**
- `exported: true` increases surface area; verify this is required for test-only ability.
- Home action/entity skill is privileged/specific; mismatches can break launch behavior or fail policy checks.
- Resource/profile indirections (`$string`, `$media`, `$profile`) are fragile if corresponding assets are missing/renamed.
- Device targeting is limited to phone/tablet; other device classes are excluded by default.

**Study notes**
- Cross-check `TestAbility.ets` for actual lifecycle/behavior alignment with declared skills.
- Verify referenced resource keys and `test_pages` profile exist in the template.
- Confirm whether this manifest is packaged only for test builds or can leak into production variants.

