# Research: sources/desktop/plasma-desktop/runners/kwin/plasma-runner-kwin.json

Source group: `group-012392-c7361da9e955`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/runners/kwin/CMakeLists.txt`
- Purpose: Builds and installs a KRunner plugin named `krunner_kwin` for KWin-related actions.
- Important symbols/configuration: `TRANSLATION_DOMAIN="plasma_runner_kwin"` binds i18n lookup domain; `kcoreaddons_add_plugin(... INSTALL_NAMESPACE kf6/krunner)` registers it in the KRunner plugin namespace.
- Dependencies: Links `Qt::DBus`, `KF6::KIOCore`, `KF6::I18n`, `KF6::Runner`.
- Integration role: This is the entry point that makes the runner discoverable by Plasma/KRunner at build/install time.
- Risks/study notes: `KF6::KIOCore` is linked but not evident in shown source usage; worth confirming if it is a transitive/legacy dependency.

## FILE: `sources/desktop/plasma-desktop/runners/kwin/Messages.sh`
- Purpose: Extracts translatable strings for this runner into `plasma_runner_kwin.pot`.
- Important symbols/configuration: Uses KDE l10n tooling env vars/tools: `$EXTRACTRC`, `$XGETTEXT`, `$podir`.
- Dependencies: Shell + KDE translation extraction tools.
- Integration role: Part of localization pipeline; keeps plugin UI text and runtime strings translatable.
- Risks/study notes: Runs `EXTRACTRC *.ui` even though this component may have no `.ui` files; generally harmless but indicates shared template-style script.

## FILE: `sources/desktop/plasma-desktop/runners/kwin/kwin-runner.cpp`
- Purpose: Implements a KRunner plugin that offers “Open KWin debug console” and triggers KWin via D-Bus.
- Important symbols/configuration:  
  `K_PLUGIN_CLASS_WITH_JSON(KWinRunner, "plasma-runner-kwin.json")`;  
  `s_kwinService = "org.kde.KWin"`;  
  keywords `kwin/debug/console`;  
  D-Bus method call to `/KWin`, interface `org.kde.KWin`, method `showDebugConsole`.
- Dependencies: Qt D-Bus (`QDBusConnection`, `QDBusServiceWatcher`, `QDBusMessage`), KRunner API (`AbstractRunner`, `RunnerContext`, `QueryMatch`, `RunnerSyntax`), KDE i18n (`i18n`).
- Integration role: Watches KWin service availability on the session bus and dynamically enables/disables matches; contributes one actionable runner result with high relevance.
- Risks/study notes:  
  Availability is runtime-gated by service ownership; no action if KWin is absent.  
  Uses substring keyword matching, so broad queries containing any token can surface this match.  
  `RunnerSyntax(s_keywords, ...)` is constructed without an obvious `setSyntaxes`/`addSyntax` call in this snippet; verify API expectations to ensure syntax/help metadata is actually registered.  
  Includes both `"kwin-runner.moc"` and `"moc_kwin-runner.cpp"`; check build system behavior to avoid duplicate moc inclusion issues.

## FILE: `sources/desktop/plasma-desktop/runners/kwin/kwin-runner.h`
- Purpose: Declares `KWinRunner`, a concrete `KRunner::AbstractRunner`.
- Important symbols/configuration: Overrides `match(...)` and `run(...)`; private slot-like handler `checkAvailability(...)`; internal state `bool m_enabled = false`.
- Dependencies: `#include <KRunner/AbstractRunner>` and Qt object system via `Q_OBJECT`.
- Integration role: Defines the runner contract KRunner uses for query matching and action execution.
- Risks/study notes: `using namespace KRunner;` in a header leaks namespace into includers; common in older KDE code but increases collision risk.

## FILE: `sources/desktop/plasma-desktop/runners/kwin/plasma-runner-kwin.json`
- Purpose: Plugin metadata manifest for discovery, presentation, licensing, and localization.
- Important symbols/configuration:  
  `EnabledByDefault: true`, `Icon: "kwin"`, `License: "LGPLv2"`, `Name: "KWin"`, `Description: "Interact with the Plasma Compositor"`, plus extensive translated `Name`/`Description` and author metadata.
- Dependencies: Consumed by KDE plugin infrastructure via `K_PLUGIN_CLASS_WITH_JSON`.
- Integration role: Supplies user-facing metadata in KRunner/Plasma plugin management and enables multilingual display.
- Risks/study notes: Metadata says broad compositor interaction, while code path shown appears limited to opening debug console; keep description/code scope aligned during future feature changes.

