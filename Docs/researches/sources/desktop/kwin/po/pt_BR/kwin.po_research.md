# Research: sources/desktop/kwin/po/pt_BR/kwin.po

Source group: `group-011118-ce5a39f7523d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/pt_BR/kwin.po`

- **Purpose**: Brazilian Portuguese (`pt_BR`) localization catalog for KWin UI/runtime strings, including core compositor messages, debug console labels, plugin/KCM text, command-line help, error paths, and window/action menu labels.
- **Important symbols/configuration**:
  - PO header metadata is current for this snapshot: `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2026-05-20`, `Language: pt_BR`, `Plural-Forms: nplurals=2; plural=(n > 1);`.
  - Uses `msgctxt` extensively to disambiguate identical English source strings by UI context (buttons, mouse actions, placeholders, etc.).
  - Source references (`#:`) map each string to C++/QML/UI/KCFG files (e.g., `main_wayland.cpp`, `debug_console.cpp`, `rulesettings.kcfg`), enabling traceability during i18n QA.
  - Contains active and obsolete (`#~`) entries; obsolete block shows historical strings/features retained for translator history.
- **Dependencies**:
  - KDE i18n stack/gettext tooling (PO parsing, merge/update from POT, runtime lookup).
  - KWin source string extraction pipeline (`kde-format`, `kde-kuit-format`, Qt `.ui`/QML text extraction).
  - Runtime depends on exact placeholder and markup compatibility (`%1`, `%2`, KUIT tags like `<para>`, `<application>`).
- **Integration role**:
  - This file is the locale binding layer between KWin code and pt_BR users across compositor runtime, settings modules, effects plugins, diagnostics, and accessibility/input prompts.
  - It also localizes operational and failure states (PipeWire, ICC, output management, Xwayland crashes), so it directly affects supportability and user troubleshooting.
- **Risks**:
  - **Placeholder/markup integrity risk**: mistranslated or altered `%n` tokens/KUIT tags can break rendering or message formatting.
  - **Terminology drift** across very large surface area (Wayland/X11/input/display concepts), especially with many contributors over time.
  - **Behavioral ambiguity** in some translations (imperative actions vs status labels) can affect UX clarity in critical dialogs.
  - **Staleness risk**: POT date is newer than PO revision date; likely near-synced but may still miss latest source changes.
- **Study notes**:
  - Prioritize QA on high-impact domains: kill/terminate dialogs, output management errors, shortcut/action strings, and security-sensitive prompts (remote input control).
  - Validate plural forms and keyboard/mouse terminology consistency (`Control/Ctrl`, “tela cheia”, “captura de tela”, etc.) against KDE pt_BR conventions.
  - Review obsolete/fuzzy history before pruning; it can reveal renamed features and migration patterns relevant to future string churn.

