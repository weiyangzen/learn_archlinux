# Research: sources/desktop/plasma-workspace/kcms/feedback/feedbacksettings.kcfgc

Source group: `group-012561-3949b0b85001`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/kcms/feedback/CMakeLists.txt`
- **Purpose**: Build and register the `kcm_feedback` KCM (Qt/QML config module), generate config bindings, logging category, and install KConfig schema.
- **Important symbols/config**:
  - `add_definitions(-DTRANSLATION_DOMAIN="kcm_feedback")` sets i18n domain.
  - `kcmutils_add_qml_kcm(...)` defines plugin target from `feedback.cpp/.h`.
  - `kcmutils_generate_module_data(...)` generates `FeedbackData` wrapper around `FeedbackSettings`.
  - `kconfig_add_kcfg_files(...)` generates `FeedbackSettings` from `.kcfgc/.kcfg`.
  - `ecm_qt_declare_logging_category(...)` creates `KCM_FEEDBACK_DEBUG`.
- **Dependencies**: `KF6::I18n`, `KF6::KCMUtils`, `KF6::KCMUtilsQuick`, `KF6::UserFeedbackCore`.
- **Integration role**: Central build glue tying code, generated settings classes, logging, and install-time schema visibility.
- **Risks**: Build/runtime mismatch if generated files or `kcm_feedback.json` metadata drift; missing/incorrect KCFG install path can break settings discovery.
- **Study notes**: Trace generated outputs (`feedbackdata.h`, `FeedbackSettings`) when debugging property behavior in QML.

### FILE: `sources/desktop/plasma-workspace/kcms/feedback/Messages.sh`
- **Purpose**: Extract translatable strings into `kcm_feedback.pot`.
- **Important symbols/config**: Uses `$XGETTEXT` over `*.cpp` and `*.qml` found under current dir.
- **Dependencies**: KDE translation tooling environment (`$XGETTEXT`, `$podir`).
- **Integration role**: i18n pipeline hook for translators.
- **Risks**: `find` expression is minimal; if new translatable file types are added they will be skipped.
- **Study notes**: Confirm whether project-wide extraction conventions require extra flags/context comments.

### FILE: `sources/desktop/plasma-workspace/kcms/feedback/feedback.cpp`
- **Purpose**: Implements KCM backend logic for telemetry feedback level UI and data-source introspection.
- **Important symbols/config**:
  - `K_PLUGIN_FACTORY_WITH_JSON(... "kcm_feedback.json" ...)` registers `Feedback` and `FeedbackData`.
  - `s_programs` maps app binary -> icon/component (`plasmashell`, `plasma-discover`).
  - Constructor launches each program with `--feedback` via `QProcess`.
  - `programFinished(int)` parses `Mode: description` lines, maps mode via `KUserFeedback::Provider::TelemetryMode`, aggregates into `m_feedbackSources`, sorts by mode then description.
  - `feedbackEnabled()` checks `KUserFeedback::Provider::isEnabled()`.
  - `audits()` exposes existing per-component audit directories.
- **Dependencies**: Qt Core (`QProcess`, `QJson*`, `QMetaEnum`, `QStandardPaths`), KDE frameworks, `KUserFeedback`.
- **Integration role**: Runtime bridge between global user feedback setting UI and multiple telemetry-producing components.
- **Risks**:
  - On non-zero child exit, function returns before `p->deleteLater()` (comment says finished slot deletes it), so cleanup is deferred to parent destruction.
  - Parsing is format-fragile (`": "` separator, enum key text coupling).
  - Coverage limited to hardcoded `s_programs`; new feedback-enabled apps require code updates.
  - If a child process hangs, no timeout/kill logic is visible.
- **Study notes**: Verify expected `--feedback` output contract from producer apps; check whether global enable state should be component-specific.

### FILE: `sources/desktop/plasma-workspace/kcms/feedback/feedback.h`
- **Purpose**: Declares `Feedback` KCM class and QML-exposed properties.
- **Important symbols/config**:
  - Inherits `KQuickManagedConfigModule`.
  - QML properties: `feedbackSources`, `audits`, `feedbackEnabled`, `feedbackSettings`.
  - Internal state: `m_uses` aggregation map, `m_feedbackSources`, `m_data`.
- **Dependencies**: KDE KCM base classes, Qt JSON types.
- **Integration role**: Defines QML contract and signals for UI binding.
- **Risks**: `programFinished` is a plain method (not marked slot), though connect works via function pointer; API surface is small but relies on generated `FeedbackData` lifetime assumptions.
- **Study notes**: Match property semantics against QML usage to confirm when updates are expected (`feedbackSourcesChanged` only).

### FILE: `sources/desktop/plasma-workspace/kcms/feedback/feedbacksettings.kcfg`
- **Purpose**: Defines persisted config schema for feedback level.
- **Important symbols/config**:
  - Backing config file: `PlasmaUserFeedback`.
  - Group `Global`, entry `feedbackLevel` key `FeedbackLevel`, type `Int`.
  - Default is `KUserFeedback::Provider::NoTelemetry` (code-based default).
- **Dependencies**: KConfigXT schema system; enum symbol requires include from `.kcfgc`.
- **Integration role**: Source of truth for persisted setting generated into C++ accessors.
- **Risks**: `Int` storage for enum can silently accept out-of-range values if external edits occur.
- **Study notes**: Check migration behavior if enum values change upstream.

### FILE: `sources/desktop/plasma-workspace/kcms/feedback/feedbacksettings.kcfgc`
- **Purpose**: Controls KConfigXT code generation for `FeedbackSettings`.
- **Important symbols/config**:
  - `ClassName=FeedbackSettings`
  - `IncludeFiles="KUserFeedback/Provider"` enables enum default compile.
  - `Mutators=true`, `DefaultValueGetters=true`, `GenerateProperties=true`, `ParentInConstructor=true`.
- **Dependencies**: KConfig compiler generation pipeline.
- **Integration role**: Shapes API style used by `FeedbackData`/QML.
- **Risks**: Generator option changes can break QML bindings or module-data assumptions.
- **Study notes**: Generated properties likely drive QML auto-binding in KCM; inspect generated header when debugging writeback behavior.

### FILE: `sources/desktop/plasma-workspace/kcms/feedback/kcm_feedback.json`
- **Purpose**: KPlugin metadata for System Settings integration, discoverability, and localization.
- **Important symbols/config**:
  - KPlugin identity fields (`Name`, `Description`, `Icon`, `BugReportUrl`).
  - `FormFactors`: tablet/handset/desktop.
  - `X-DocPath`, extensive localized `X-KDE-Keywords`.
  - Category placement: `X-KDE-System-Settings-Parent-Category=security-privacy`.
  - Ordering hint: `X-KDE-Weight=50`.
- **Dependencies**: KDE plugin loader and System Settings metadata consumers.
- **Integration role**: Determines how the KCM appears, is searched, categorized, and documented.
- **Risks**: Metadata drift (wrong doc path/category/keywords) affects UX discoverability more than runtime logic.
- **Study notes**: If UI is “missing,” validate this JSON is installed and matches plugin factory name/desktop integration expectations.

