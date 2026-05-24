# Research: sources/desktop/powerdevil/autotests/migrateconfig/test2_migrated_powermanagementprofilesrc

Source group: `group-013215-264d10b38013`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/powerdevil/autotests/migrateconfig/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/CMakeLists.txt)
- **Purpose:** Builds a `migrateconfig` test helper and defines parameterized migration tests that compare produced config files against golden fixtures.
- **Important symbols/config:** `add_migrateconfig_test(...)`, options `MOBILE/VM/CANNOT_SUSPEND/ASSERT_NO_POWERDEVILRC_AFTER_MIGRATION`, args for source/expected files, `diff -u` checks embedded into test command.
- **Dependencies:** CMake, `ecm_mark_as_test`, Bash, `diff`, and `powerdevilcore` linkage.
- **Integration role:** Encodes migration scenarios (default, activities, idempotency, profile remap edge cases) and wires fixture files into CI-testable commands.
- **Risks:** `ARG_MOBILE/ARG_VM/ARG_CANNOT_SUSPEND` append from `helper_args` (undefined) instead of `migrateconfig_args`; those flags likely get dropped. Bash-string command composition is also quoting-fragile.
- **Study notes:** Test2a explicitly checks no double-migration; test4 targets unusual suspend type mapping behavior.

### [sources/desktop/powerdevil/autotests/migrateconfig/migrateconfig.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/migrateconfig.cpp)
- **Purpose:** CLI helper to stage legacy config files into test XDG config paths, invoke `PowerDevil::migrateConfig`, then export migrated outputs for golden diffing.
- **Important symbols/config:** CLI options `--src-*`, `--dest-*`, `--mobile`, `--vm`, `--cannot-suspend`, `--assert-no-powerdevilrc-after-migration`; `QStandardPaths::setTestModeEnabled(true)`; `QTimer::singleShot(0, ...)` for async flow.
- **Dependencies:** Qt Core (`QCoreApplication`, `QCommandLineParser`, `QFile`, `QStandardPaths`, `QTimer`) and PowerDevil core migration API.
- **Integration role:** Provides deterministic harness boundary between fixture inputs and migration engine output, independent of daemon runtime.
- **Risks:** No explicit validation for missing source files beyond copy failure; rename-based output assumes same filesystem semantics; behavior depends on migration side effects in test-mode XDG paths.
- **Study notes:** Cleanup-before-run prevents cross-test contamination; nonzero exits are used for fixture pipeline fail-fast.

### [sources/desktop/powerdevil/autotests/migrateconfig/test1_initial_powermanagementprofilesrc](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/test1_initial_powermanagementprofilesrc)
- **Purpose:** Baseline Plasma 5 profile config fixture with standard AC/Battery/LowBattery blocks.
- **Important symbols/config:** `DPMSControl`, `DimDisplay`, `HandleButtonEvents`, `SuspendSession`, LowBattery `BrightnessControl`.
- **Dependencies:** Consumed by migration helper as `powermanagementprofilesrc` input.
- **Integration role:** Validates default-profile migration path where only migration marker should be added.
- **Risks:** Time units are mixed by key conventions (seconds vs ms-style values), so mapper correctness is critical.
- **Study notes:** No `Activities` data and no existing migration flags, making it a clean “first migration” sample.

### [sources/desktop/powerdevil/autotests/migrateconfig/test1_migrated_powermanagementprofilesrc](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/test1_migrated_powermanagementprofilesrc)
- **Purpose:** Expected output for test1 after migration.
- **Important symbols/config:** Added `[Migration]` with `MigratedProfilesToPlasma6=powerdevilrc`; otherwise preserves original content.
- **Dependencies:** Used as golden file in `diff -u`.
- **Integration role:** Confirms marker insertion and non-destructive profile preservation.
- **Risks:** Marker exact value/string becomes compatibility contract; any format drift fails tests.
- **Study notes:** Paired with `ASSERT_NO_POWERDEVILRC_AFTER_MIGRATION` scenario to ensure no global file is produced.

### [sources/desktop/powerdevil/autotests/migrateconfig/test2_initial_powerdevilrc](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/test2_initial_powerdevilrc)
- **Purpose:** Minimal legacy global config fixture.
- **Important symbols/config:** `[BatteryManagement] BatteryCriticalAction=1`.
- **Dependencies:** Input as `powerdevilrc` in activity migration scenario.
- **Integration role:** Ensures preexisting global settings survive while migrated activity data may be appended.
- **Risks:** Very sparse fixture may not expose merge-order conflicts in richer real-world files.
- **Study notes:** Acts as baseline for “global file already exists” path.

### [sources/desktop/powerdevil/autotests/migrateconfig/test2_initial_powermanagementprofilesrc](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/test2_initial_powermanagementprofilesrc)
- **Purpose:** Legacy profile config with activity-specific behavior definitions.
- **Important symbols/config:** `[Activities][UUID] mode=*`, `[SpecialBehavior] noScreenManagement/noSuspend`, plus normal AC/Battery/LowBattery sections.
- **Dependencies:** Migration logic must interpret activity blocks and decide what to move into global config.
- **Integration role:** Primary fixture for cross-file migration from profilesrc activity behavior to `powerdevilrc`.
- **Risks:** UUID-scoped sections are structurally complex; partial/incorrect extraction can leave inconsistent dual sources.
- **Study notes:** Includes both “no-op” and active special behaviors to test filtering logic.

### [sources/desktop/powerdevil/autotests/migrateconfig/test2_migrated_powerdevilrc](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/test2_migrated_powerdevilrc)
- **Purpose:** Expected global config after activity migration.
- **Important symbols/config:** New `[Activities][faa0…] InhibitScreenManagement=true, InhibitSuspend=true` plus preserved `[BatteryManagement]`.
- **Dependencies:** Golden for migrated `powerdevilrc`.
- **Integration role:** Verifies targeted promotion of effective activity inhibition settings.
- **Risks:** Only one activity UUID is promoted; migration rule assumptions must remain stable.
- **Study notes:** Demonstrates key renaming (`no*` -> `Inhibit*`) and destination-file transfer.

### [sources/desktop/powerdevil/autotests/migrateconfig/test2_migrated_powermanagementprofilesrc](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/test2_migrated_powermanagementprofilesrc)
- **Purpose:** Expected profile file after activity/profile migration run.
- **Important symbols/config:** Original activity/profile sections preserved; `[Migration]` includes both `MigratedActivitiesToPlasma6` and `MigratedProfilesToPlasma6`.
- **Dependencies:** Golden for `powermanagementprofilesrc`.
- **Integration role:** Confirms migration bookkeeping markers while retaining source content for compatibility/idempotency.
- **Risks:** Keeping old activity sections while also migrating may create dual-source ambiguity unless runtime honors markers.
- **Study notes:** Marker presence is likely used to prevent repeated transforms (validated by test2a).

### [sources/desktop/powerdevil/autotests/migrateconfig/test3_initial_powermanagementprofilesrc](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/test3_initial_powermanagementprofilesrc)
- **Purpose:** Rich non-default legacy profile fixture covering many action types.
- **Important symbols/config:** `KeyboardBrightnessControl`, `RunScript` with `scriptPhase`, `HandleButtonEvents`, `SuspendSession` with `suspendThenHibernate`, `PowerProfile`, display/brightness controls.
- **Dependencies:** Exercises broad mapping surface in migration engine.
- **Integration role:** Stress fixture for key translation, unit normalization, and semantic remapping to Plasma 6 schema.
- **Risks:** Dense mixed semantics increase chance of subtle wrong defaults/inversions during mapping.
- **Study notes:** Includes values that intentionally differ across AC/Battery/LowBattery, useful for profile-specific behavior checks.

### [sources/desktop/powerdevil/autotests/migrateconfig/test3_migrated_powerdevilrc](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/test3_migrated_powerdevilrc)
- **Purpose:** Expected Plasma 6-style global config derived from test3 input.
- **Important symbols/config:** New namespaces (`Display`, `Keyboard`, `SuspendAndShutdown`, `Performance`, `RunScript`) and converted keys like `*Sec`, `SleepMode`, `UseProfileSpecific*`.
- **Dependencies:** Golden output validating mapper behavior.
- **Integration role:** Canonical example of legacy-to-new-schema translation, including command phase remap (`ProfileLoadCommand`, `ProfileUnloadCommand`).
- **Risks:** Enum conversions (`suspendType`/`suspendThenHibernate` -> `SleepMode`/actions) are brittle if upstream meanings change.
- **Study notes:** Shows one-way projection into `powerdevilrc` while leaving source profilesrc mostly intact plus migration marker.

### [sources/desktop/powerdevil/autotests/migrateconfig/test3_migrated_powermanagementprofilesrc](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/test3_migrated_powermanagementprofilesrc)
- **Purpose:** Expected profile file after complex migration.
- **Important symbols/config:** Content unchanged from initial fixture except `[Migration] MigratedProfilesToPlasma6=powerdevilrc`.
- **Dependencies:** Golden file for post-migration profile artifact.
- **Integration role:** Confirms migration is additive/annotative on profilesrc even when many settings are translated into global config.
- **Risks:** Long-term coexistence of old and new representations can drift if migration marker handling regresses.
- **Study notes:** Pairs with migrated global file to validate split-output behavior.

### [sources/desktop/powerdevil/autotests/migrateconfig/test4_initial_powermanagementprofilesrc](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/test4_initial_powermanagementprofilesrc)
- **Purpose:** Targeted legacy fixture for suspend-type edge case.
- **Important symbols/config:** AC `SuspendSession.suspendType=32` (nonstandard vs common `1` in other profiles).
- **Dependencies:** Consumed by test4 migration scenario expecting narrow output.
- **Integration role:** Ensures unsupported/unknown suspend action is sanitized rather than translated into unsafe behavior.
- **Risks:** Magic numeric enums lack self-description; behavior depends on stable enum mapping table.
- **Study notes:** Other sections are mostly defaults to isolate the suspend-type variable.

### [sources/desktop/powerdevil/autotests/migrateconfig/test4_migrated_powerdevilrc](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/autotests/migrateconfig/test4_migrated_powerdevilrc)
- **Purpose:** Expected minimal global output for test4 edge case.
- **Important symbols/config:** `[AC][SuspendAndShutdown] AutoSuspendAction=0` only.
- **Dependencies:** Golden output for unknown/unsupported suspend mapping.
- **Integration role:** Verifies migration falls back to “do nothing” action for problematic suspend type.
- **Risks:** Extremely minimal expected file may hide accidental omission of unrelated mappings in future refactors.
- **Study notes:** Useful sentinel for defensive migration behavior under ambiguous legacy enums.

