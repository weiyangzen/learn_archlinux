# Research: sources/desktop/plasma-workspace/applets/systemtray/autotests/systemtraymodeltest.cpp

Source group: `group-012479-8f64d9799a86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/systemtray/autotests/CMakeLists.txt`

**Purpose**
- Registers the `systemtraymodeltest.cpp` autotest target via `ecm_add_tests`.

**Important symbols/configuration**
- `ecm_add_tests(systemtraymodeltest.cpp ...)`
- Links against `systemtray_static` and `Qt::Test`.

**Dependencies**
- KDE ECM test macro (`ecm_add_tests`).
- Internal static target `systemtray_static`.
- Qt test framework (`Qt::Test`).

**Integration role**
- Build-system entrypoint that ensures the model test is compiled and executed in the autotest suite.

**Risks**
- If `systemtray_static` link interface changes, test may fail to build.
- Missing/incorrect Qt test linkage would break runtime test discovery/execution.

**Study notes**
- Very thin file; most behavioral coverage lives in `systemtraymodeltest.cpp`.


### `sources/desktop/plasma-workspace/applets/systemtray/autotests/systemtraymodeltest.cpp`

**Purpose**
- Validates `PlasmoidModel` behavior for system tray applets: model consistency, role data correctness, i18n-sensitive display strings, applet add/remove transitions, and invalid-index handling.

**Important symbols/configuration**
- `SystemTrayModelTest` with slots:
  - `init()` resets locale/env (`LANGUAGE`, `LC_ALL`, `LC_MESSAGES`, `LANG`) for deterministic test conditions.
  - `testPlasmoidModel()` full behavioral scenario.
- `MockedPlasmoidRegistry : PlasmoidRegistry`
  - Overrides `systemTrayApplets()` to return injected `m_systemTrayApplets`.
- Test IDs:
  - `DEVICENOTIFIER_ID = "org.kde.plasma.devicenotifier.test"`
  - `MEDIACONROLLER_ID = "org.kde.plasma.mediacontroller.test"` (name typo in constant, value appears intentional).
- Uses fixture files:
  - `data/systraysettingsrc`
  - `../main.xml`
  - metadata JSON under `data/devicenotifier/` and `data/mediacontroller/`.

**Dependencies**
- Qt: `QTest`, `QAbstractItemModelTester`, `QLocale`, env var helpers, model APIs.
- KDE/Plasma: `Plasma::Applet`, `KPluginMetaData`, `KConfigLoader`.
- Internal classes: `PlasmoidRegistry`, `PlasmoidModel`, `SystemTraySettings`, `BaseModel` roles.

**Integration role**
- Acts as a contract test for system tray model semantics used by UI/data layers:
  - Row count and role count expectations.
  - Role value mapping (`DisplayRole`, `DecorationRole`, `ItemType`, `ItemId`, `CanRender`, `Category`, status roles, `HasApplet`).
  - Locale-dependent translated display name.
  - State updates when applets are added/removed.

**Risks**
- Locale-sensitive assertion (`pl_PL` translation string) can be brittle if translation catalogs or locale setup differ.
- Assumes deterministic row ordering of inserted applets (index 0/1 checks).
- `addApplet`/`removeApplet` pass newly created `Plasma::Applet` objects; behavior relies on model matching semantics not shown here.
- No explicit ownership cleanup for some heap allocations (`settings`, `plasmoidRegistry`, temporary applets) in test body; likely acceptable for process-lifetime test, but can mask lifetime issues.

**Study notes**
- `QAbstractItemModelTester(...Fatal)` is key: catches model invariant violations beyond explicit `QCOMPARE`s.
- Good reference for expected role contract of `PlasmoidModel`, especially default statuses and effective-status transitions.
- If extending model roles or sorting logic, this test is likely the first update point.

