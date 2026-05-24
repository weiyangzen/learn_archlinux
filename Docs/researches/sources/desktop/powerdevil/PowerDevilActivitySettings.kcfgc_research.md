# Research: sources/desktop/powerdevil/PowerDevilActivitySettings.kcfgc

Source group: `group-013207-d9c1dad7604a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/.git`
- **Purpose:** Git submodule/worktree pointer; maps this directory to its real Git metadata location.
- **Important config:** `gitdir: ../../../.git/modules/sources/desktop/powerdevil`.
- **Dependencies:** Parent repository’s `.git/modules` layout.
- **Integration role:** Ensures this source tree behaves as a nested Git module in the monorepo.
- **Risks:** Moving/copying this folder without preserving relative `.git/modules` path breaks Git operations.
- **Study notes:** Treat as repository plumbing, not project logic.

## `sources/desktop/powerdevil/.git-blame-ignore-refs`
- **Purpose:** Defines commits ignored by `git blame` (usually formatting/large mechanical changes).
- **Important symbols/config:** Single ignored commit hash `d48c6f3d...`.
- **Dependencies:** Git tooling support (`blame.ignoreRevsFile` usage in contributor setup).
- **Integration role:** Improves blame signal quality for historical analysis.
- **Risks:** If not configured locally, blame noise returns; if abused, can hide meaningful changes.
- **Study notes:** Check ignored commit content when provenance seems discontinuous.

## `sources/desktop/powerdevil/.gitignore`
- **Purpose:** Excludes editor swaps, build artifacts, generated files, and IDE metadata.
- **Important config:** Patterns for `build*/`, `cmake-build*`, `compile_commands.json`, `.clangd`, `.idea`, object files.
- **Dependencies:** CMake/KDE build conventions and common dev tools.
- **Integration role:** Keeps VCS clean across contributor environments.
- **Risks:** Broad globs may accidentally hide useful debug/generated outputs from review.
- **Study notes:** Validate new generated artifacts against ignore policy before adding more patterns.

## `sources/desktop/powerdevil/.gitlab-ci.yml`
- **Purpose:** Declares CI pipeline via shared KDE/sysadmin templates.
- **Important config:** Includes Linux Qt6, FreeBSD Qt6, Qt6-next, XML/YAML/QML lint templates.
- **Dependencies:** External `sysadmin/ci-utilities` project template stability.
- **Integration role:** Centralized CI behavior with minimal local YAML.
- **Risks:** Template changes upstream can alter behavior without local file edits.
- **Study notes:** For pipeline failures, inspect resolved template jobs first.

## `sources/desktop/powerdevil/.kde-ci.yml`
- **Purpose:** KDE CI dependency and policy manifest.
- **Important config:** KF6/Plasma dependency matrix, Selenium AT-SPI runtime dep on Linux, mandatory passing tests on `Linux/Qt6` and `FreeBSD`, `run-qmllint: true`.
- **Dependencies:** KDE Frameworks 6, Plasma modules, platform-specific test infra.
- **Integration role:** Drives build/test environment composition in KDE CI.
- **Risks:** Tight version coupling (`@latest-kf6`, `@same`) can surface cross-repo breakage quickly.
- **Study notes:** Good map of true upstream module surface for this project.

## `sources/desktop/powerdevil/.krazy`
- **Purpose:** Config hints for Krazy static checks.
- **Important config:** `EXTRA null`, `EXTRA kdebug`, `EXTRA defines`.
- **Dependencies:** Krazy toolchain behavior.
- **Integration role:** Extends/adjusts lint coverage for KDE legacy QA workflows.
- **Risks:** Sparse context here; meaning of flags requires Krazy docs or existing project conventions.
- **Study notes:** Treat as supplemental lint config, secondary to modern CI linters.

## `sources/desktop/powerdevil/CMakeLists.txt`
- **Purpose:** Top-level build orchestration for PowerDevil.
- **Important symbols/config:**  
  - Versions: `PROJECT_VERSION 6.7.80`, `QT_MIN_VERSION 6.10.0`, `KF6_MIN_VERSION 6.24.0`.  
  - C++20 enforced.  
  - Subdirs: `applets`, `daemon`, `kcm`, `kcm_mobile`, `runners`, `autotests`, optional `doc`.  
  - Optional features: `DDCUtil` (`-DWITH_DDCUTIL`).  
  - Required stacks include Qt6, KF6 modules, Plasma, Wayland/XCB, UDev, QCoro6.
- **Dependencies:** Large KDE/Qt/Plasma ecosystem; both Wayland and X11 stacks.
- **Integration role:** Defines feature gates, packaging installs (notifyrc, logging categories, i18n), and test/doc inclusion.
- **Risks:**  
  - High dependency surface increases build fragility across distros.  
  - `Qt6GuiPrivate` lookup uses `${REQUIRED_QT_VERSION}` (origin not visible here), potential maintenance confusion.  
  - Optional DDCUtil behavior divergence at runtime.
- **Study notes:** This file is the best entry point for architecture boundaries and platform support assumptions.

## `sources/desktop/powerdevil/COPYING`
- **Purpose:** Repository license text (GNU GPL v2).
- **Important config:** Full GPLv2 terms and warranty disclaimer.
- **Dependencies:** Legal compliance requirements for distribution/modification.
- **Integration role:** Governs reuse and contribution licensing expectations.
- **Risks:** Any code/license mixing must remain GPLv2-compatible.
- **Study notes:** No runtime impact; legal baseline only.

## `sources/desktop/powerdevil/PowerDevilActivitySettings.kcfg`
- **Purpose:** KConfigXT schema for per-activity power inhibition settings.
- **Important symbols/config:**  
  - Config file: `powerdevilrc`.  
  - Parameterized group `$(ActivityId)` under `Activities`.  
  - Entries: `InhibitScreenManagement`, `InhibitSuspend` (both `Bool`, default `false`).
- **Dependencies:** KDE KConfigXT code generation and runtime config loading.
- **Integration role:** Encodes activity-scoped overrides consumed by daemon/UI logic.
- **Risks:** Group-key mismatch or stale activity IDs can orphan settings.
- **Study notes:** Parameterized group naming is key to understanding per-activity persistence.

## `sources/desktop/powerdevil/PowerDevilActivitySettings.kcfgc`
- **Purpose:** KConfigXT codegen control for activity settings wrapper class.
- **Important symbols/config:** `ClassName=ActivitySettings`, `NameSpace=PowerDevil`, `GenerateProperties=true`, `Mutators=true`, `ParentInConstructor=true`, exported via `POWERDEVILCORE_EXPORT`.
- **Dependencies:** `kconfig_compiler` and `powerdevilcore_export.h`.
- **Integration role:** Produces strongly typed C++ API for the `.kcfg` schema.
- **Risks:** Codegen option changes can break ABI/API expectations.
- **Study notes:** Pair this directly with its `.kcfg`; together they define config contract.

## `sources/desktop/powerdevil/PowerDevilGlobalSettings.kcfg`
- **Purpose:** Global (non-profile) power management configuration schema.
- **Important symbols/config:**  
  - Parameters: `CanSuspend`, `CanHibernate` influence computed defaults.  
  - Groups: `General`, `BatteryManagement`, `Inhibitions`.  
  - Dynamic default: `BatteryCriticalAction` via `PowerDevil::GlobalDefaults::defaultBatteryCriticalAction(...)`.
- **Dependencies:** `powerdevilenums.h`, `powerdevilsettingsdefaults.h`.
- **Integration role:** Central policy defaults for battery thresholds, inhibitor blocking, media pause behavior.
- **Risks:** Capability-dependent defaults can vary across hardware/session contexts; testing must cover both suspend-capable and incapable systems.
- **Study notes:** Critical default logic is code-backed, not static constants.

## `sources/desktop/powerdevil/PowerDevilGlobalSettings.kcfgc`
- **Purpose:** KConfigXT codegen config for global settings class.
- **Important symbols/config:** `ClassName=GlobalSettings`, property/mutator/default getter generation enabled.
- **Dependencies:** Same KConfigXT pipeline plus export header.
- **Integration role:** Type-safe C++ accessor layer for global schema.
- **Risks:** Generated API drift if schema or flags change.
- **Study notes:** Useful for locating exact getter/setter names in generated headers.

## `sources/desktop/powerdevil/PowerDevilProfileSettings.kcfg`
- **Purpose:** Per-profile schema (AC/battery/low-battery style profiles) for detailed power behavior.
- **Important symbols/config:**  
  - Parameters: `ProfileId`, `IsMobile`, `IsVM`, `CanSuspend`.  
  - Namespaced groups under `$(ProfileId)`: `Keyboard`, `Display`, `SuspendAndShutdown`, `Performance`, `RunScript`.  
  - Many computed defaults via `PowerDevil::ProfileDefaults::*`; includes enum-backed `SleepMode`.
- **Dependencies:** Defaults/enum headers and KConfigXT.
- **Integration role:** Main policy surface controlling idle dim/off, lid/power-button actions, suspend policy, scripts, power profile selection.
- **Risks:**  
  - Parameter-sensitive defaults create many behavior permutations.  
  - Script hooks (`ProfileLoadCommand`, etc.) add operational/security complexity.  
  - Enum/int mapping (`UInt`) requires careful compatibility handling.
- **Study notes:** This is the highest-value config schema for runtime behavior analysis.

## `sources/desktop/powerdevil/PowerDevilProfileSettings.kcfgc`
- **Purpose:** KConfigXT codegen config for profile settings API.
- **Important symbols/config:** `ClassName=ProfileSettings`, generated properties/mutators/default getters, exported visibility.
- **Dependencies:** KConfigXT toolchain and core export header.
- **Integration role:** Provides strongly typed interface over per-profile config tree.
- **Risks:** Regeneration needed when `.kcfg` changes; stale generated files can mislead debugging.
- **Study notes:** Check generated class when tracing how defaults are materialized.

## `sources/desktop/powerdevil/README.md`
- **Purpose:** High-level architecture, scope boundaries, troubleshooting, and build/debug guidance.
- **Important symbols/config:**  
  - Service responsibilities and non-responsibilities.  
  - External integrations (UPower, power-profiles-daemon, ddcutil, systemd).  
  - Debug env vars: `QT_LOGGING_RULES=org.kde.powerdevil=true`, `POWERDEVIL_NO_DDCUTIL=1`.  
  - Systemd unit: `plasma-powerdevil.service`.
- **Dependencies:** Plasma session/systemd lifecycle, external power stack components.
- **Integration role:** Operational handbook for developers and bug reporters.
- **Risks:** Docs can lag implementation details; links and workflows may evolve.
- **Study notes:** Best orientation document before diving into daemon or KCM code.

## `sources/desktop/powerdevil/logo.png`
- **Purpose:** Binary image asset (project logo/branding).
- **Important symbols/config:** PNG raster data; no source-level symbols.
- **Dependencies:** Used by docs/UI/metadata where referenced.
- **Integration role:** Visual identity asset, not functional logic.
- **Risks:** Binary diffs are opaque; accidental replacement/compression changes are hard to review.
- **Study notes:** If modified, verify dimensions/format and downstream references.

## `sources/desktop/powerdevil/powerdevil.notifyrc`
- **Purpose:** KNotify event catalog for PowerDevil with localization, contexts, sounds, urgency, and actions.
- **Important symbols/config:**  
  - Global metadata (`Name`, `IconName`, `Comment`, `Version=2`).  
  - Contexts: `warningnot`, `stdnot`, `criticalnot`.  
  - Events include `lowbattery`, `criticalbattery`, `fullbattery`, `lowperipheralbattery`, `pluggedin`, `unplugged`.  
  - Per-event fields: `Sound`, `Action`, `IconName`, optional `Urgency=Critical`.
- **Dependencies:** KDE notification framework, sound theme assets (`battery-caution`, `battery-low`, etc.), translation catalogs.
- **Integration role:** Defines user-facing notification behavior for power state transitions.
- **Risks:**  
  - Event naming/IDs are integration contracts; renames can break preferences or code lookups.  
  - Very large translation blocks increase merge-conflict likelihood.
- **Study notes:** Core file for UX behavior tuning without changing daemon logic.

