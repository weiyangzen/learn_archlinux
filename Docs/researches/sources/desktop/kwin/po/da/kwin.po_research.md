# Research: sources/desktop/kwin/po/da/kwin.po

Source group: `group-010979-3e920d375d5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/da/kwin.po`

- **Purpose**
  - Danish (`da`) GNU gettext PO catalog for KWin UI/CLI/runtime strings.
  - Localizes messages from core compositor paths (Wayland/X11 backends, debug console, rules, plugins, window actions, dialogs, KCM UI).

- **Important symbols/configuration**
  - Header fields define catalog behavior and provenance: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: da`, `Plural-Forms: nplurals=2; plural=n != 1;`, `X-Generator: Lokalize`.
  - Uses standard PO constructs: `msgid`/`msgstr`, `msgctxt` for disambiguation, source refs (`#:`), plural entries (`msgid_plural` + indexed `msgstr[n]`), and translator flags such as `#, fuzzy`.
  - Contains many format placeholders (`%1`, `%2`, etc.) and shortcut markers (`&`) that must stay structurally aligned with source strings.

- **Dependencies**
  - Depends on KWin source string extraction (`xgettext`/ECM i18n flow) and KDE localization tooling (e.g., Lokalize, msgmerge/msgfmt pipelines).
  - Runtime consumption is via KDE/Qt i18n loading of compiled MO data for Danish locale.
  - Tightly coupled to referenced source modules (`debug_console.cpp`, `main_wayland.cpp`, plugin QML/UI/KCFG files, etc.).

- **Integration role**
  - Provides end-user Danish text across:
    - Session/control surfaces (window menu/actions, kill dialogs, logout prompts).
    - Input/debug instrumentation (pointer/gesture/tablet event labels).
    - Effects/plugins configuration UIs and action names.
    - Rules engine/KCFG labels and Wayland output-management errors.
  - Serves as a cross-cutting localization layer over nearly all KWin subsystems.

- **Risks**
  - Multiple entries are empty or `fuzzy`, indicating partial/stale translations and potential English fallback in Danish UI.
  - Placeholder or accelerator drift risk (`%n` args, `&` mnemonics) can cause broken formatting or shortcut conflicts.
  - Terminology consistency issues visible in mixed translations (e.g., “output”, “compositing”, capitalization variants) may reduce UX coherence.
  - Large historical obsolete block (`#~`) increases maintenance noise and review overhead.

- **Study notes**
  - Prioritize auditing `fuzzy` and empty `msgstr` entries tied to recent features (EIS remote control prompts, hold gestures, output labels, screenshot/privacy actions).
  - Validate with PO QA checks (`msgfmt --check`, placeholder/accelerator consistency).
  - Compare against current POT to identify newly introduced/changed strings since `POT-Creation-Date: 2026-05-22`.

