# Research: sources/desktop/plasma-desktop/runners/plasma-desktop/plasma-runner-plasma-desktop.json

Source group: `group-012393-ec3da45cfbc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/runners/plasma-desktop/CMakeLists.txt`
- **Purpose**: Builds and registers the `krunner_plasma-desktop` KRunner plugin.
- **Important symbols/config**
  - `TRANSLATION_DOMAIN="plasma_runner_plasma-desktop"` binds i18n lookup domain.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE kf6/krunner)` installs into KF6 KRunner plugin namespace.
  - Plugin target name: `krunner_plasma-desktop`.
- **Dependencies**
  - `Qt::DBus`
  - `KF6::KIOCore`, `KF6::KIOGui` (launcher/job infra)
  - `KF6::I18n` (localized strings)
  - `KF6::Runner` (runner base API)
- **Integration role**: Connects source to KDE plugin system so KRunner can discover/load this runner at runtime.
- **Risks**
  - Missing/incorrect link libs can fail plugin load at runtime.
  - Namespace mismatch would make runner undiscoverable.
- **Study notes**: Confirms this runner is intentionally lightweight and action-oriented (no heavy subsystems beyond Runner + launcher/i18n/dbus).

---

### `sources/desktop/plasma-desktop/runners/plasma-desktop/Messages.sh`
- **Purpose**: Extracts translatable UI/code strings into POT catalog.
- **Important symbols/config**
  - `$EXTRACTRC *.ui >> rc.cpp` gathers strings from `.ui`.
  - `$XGETTEXT *.cpp -o $podir/plasma_runner_plasma-desktop.pot` extracts C++ strings.
  - `rm -f rc.cpp` cleans temp file.
- **Dependencies**
  - KDE translation tooling env vars (`EXTRACTRC`, `XGETTEXT`, `podir`).
- **Integration role**: Feeds KDE localization pipeline for this runner’s domain.
- **Risks**
  - If env vars/toolchain are absent, extraction silently breaks in some CI/local setups.
  - No `set -e`; partial failures may be less obvious.
- **Study notes**: Standard KDE i18n extraction script pattern.

---

### `sources/desktop/plasma-desktop/runners/plasma-desktop/plasma-desktop-runner.cpp`
- **Purpose**: Implements KRunner matching and execution for opening Plasma/KWin interactive consoles.
- **Important symbols/config**
  - `K_PLUGIN_CLASS_WITH_JSON(PlasmaDesktopRunner, "plasma-runner-plasma-desktop.json")`: plugin registration + metadata binding.
  - Keywords:
    - `m_desktopConsoleKeyword = i18nc(..., "desktop console")`
    - `m_kwinConsoleKeyword = i18nc(..., "wm console")`
  - `addSyntax(...)` entries include plain and `:q:` variants for documented query patterns.
  - `match(...)` adds high-priority `QueryMatch` with icon/text/relevance `1.0`.
  - `run(...)` launches `plasma-interactiveconsole` with `--plasma` or `--kwin` via `KIO::CommandLauncherJob`.
- **Dependencies**
  - KRunner API (`AbstractRunner`, `RunnerContext`, `QueryMatch`)
  - KIO launcher job
  - Qt DBus headers included (not actively used in shown logic)
  - KDE i18n APIs
- **Integration role**: Runtime command surface in KRunner for developer/admin console entry points.
- **Risks**
  - Both branches set same match id `"plasma-desktop-console"`; could reduce distinctness/telemetry clarity.
  - Prefix `startsWith` matching may trigger on longer unintended strings.
  - No explicit error handling if `plasma-interactiveconsole` is missing/fails.
  - Includes both `#include "plasma-desktop-runner.moc"` and `#include "moc_plasma-desktop-runner.cpp"`; build-system-dependent duplication risk if automoc behavior changes.
  - `s_plasmaService` constant appears unused in this excerpt (possible leftover/refactor artifact).
- **Study notes**: Behavior is intentionally simple: keyword detection -> single action -> external process launch.

---

### `sources/desktop/plasma-desktop/runners/plasma-desktop/plasma-desktop-runner.h`
- **Purpose**: Declares runner class interface and keyword state.
- **Important symbols/config**
  - `class PlasmaDesktopRunner : public AbstractRunner`
  - Overrides: `match(...)`, `run(...)`
  - Members: immutable keyword strings `m_desktopConsoleKeyword`, `m_kwinConsoleKeyword`.
  - `Q_OBJECT` for Qt meta-object/plugin behavior.
- **Dependencies**
  - `<KRunner/AbstractRunner>`
  - `KPluginMetaData` in ctor signature.
- **Integration role**: Contract between KRunner host and this plugin implementation.
- **Risks**
  - `using namespace KRunner;` in header broadens namespace pollution for includers.
- **Study notes**: Header is minimal and stable; most behavior complexity sits in `.cpp`.

---

### `sources/desktop/plasma-desktop/runners/plasma-desktop/plasma-runner-plasma-desktop.json`
- **Purpose**: KPlugin metadata for discovery, presentation, licensing, and localization.
- **Important symbols/config**
  - Root `KPlugin` object with:
    - `Name`, `Description`, `Icon`, `License`, `EnabledByDefault`
    - `Authors` list
    - Extensive translated `Name[...]` / `Description[...]` fields.
- **Dependencies**
  - Consumed by KDE plugin loader and UI surfaces that list runners.
  - Referenced by `K_PLUGIN_CLASS_WITH_JSON(...)` in C++.
- **Integration role**: Non-code identity/config layer enabling runtime plugin registration and user-facing metadata.
- **Risks**
  - Metadata drift (name/description mismatches with actual behavior) can confuse users.
  - Very large translation block increases merge-conflict likelihood during upstream l10n sync.
- **Study notes**: Confirms plugin is user-visible and globally localized; functional behavior remains code-driven in runner implementation.

