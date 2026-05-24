# Research: sources/desktop/mutter/po/pt_BR.po

Source group: `group-011610-2e505d9dc39f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/pt_BR.po`

- **Purpose:** Brazilian Portuguese localization catalog for Mutter UI, keybinding labels, GSettings descriptions, Wayland/Xwayland options, MDK UI strings, runtime/CLI diagnostics.
- **Important symbols/config:** Standard gettext header metadata; `Plural-Forms: nplurals=2; plural=(n > 1);`; GNOME Damned Lies metadata (`X-DL-*`), `msgctxt` usage for ambiguous monitor-label formats, many `c-format` entries requiring placeholder fidelity.
- **Dependencies:** Consumes source `msgid`s extracted from `data/*.xml`, `data/*.gschema.xml.in`, `mdk/*.c|*.ui`, and `src/**/*.c`; built/validated via gettext toolchain (`msgfmt`, merge/update flow from POT).
- **Integration role:** Provides localized strings used by compositor settings UIs, keyboard shortcut schemas, MDK tooling, and low-level X11/Wayland error/status messaging.
- **Risks:** Very large legacy `#~` obsolete block increases maintenance noise and review overhead; any placeholder/context drift (`%s`, `%d`, `msgctxt`) can cause runtime formatting issues; translation precision is important for security-sensitive Xwayland policy descriptions.
- **Study notes:** Check consistency of workspace/monitor terminology, verify plural behavior for zero/one in pt_BR UX, and prioritize review of active (non-`#~`) entries tied to current schema/CLI options.

## `sources/desktop/mutter/po/ro.po`

- **Purpose:** Romanian localization catalog for the same Mutter functional surfaces (navigation, windows/system actions, schemas, MDK, backend/runtime messages).
- **Important symbols/config:** `Plural-Forms: nplurals=3; plural=(n==1 ? 0 : (n==0 || (n%100 > 0 && n%100 < 20)) ? 1 : 2);`; current translator metadata (2026); includes contextual and `c-format` strings.
- **Dependencies:** Bound to POT-extracted identifiers from Mutter XML/schema/C/UI sources; relies on gettext merge/compile path and upstream string stability.
- **Integration role:** Localized wording for end-user controls plus technical descriptions (experimental features, Xwayland grabs/scaling), influencing both usability and admin comprehension.
- **Risks:** Long explanatory strings in security/Wayland sections are translation-sensitive; minor semantic shifts can mislead policy interpretation; formatting placeholders must remain exact.
- **Study notes:** Review terminology consistency (`fereastră`, `spațiu de lucru`, `compozitor`) and verify that imperative phrasing remains aligned across shortcut/action families.

## `sources/desktop/mutter/po/ru.po`

- **Purpose:** Russian localization catalog for Mutter runtime/UI/schemas with additional historical carryover from older Metacity-era strings.
- **Important symbols/config:** `Plural-Forms` for Russian 3-form grammar; `msgctxt` and `c-format` entries present; header shows recent 2026 refresh and Poedit-based workflow.
- **Dependencies:** Same gettext extraction sources (`data/`, `mdk/`, `src/`); translation correctness depends on synchronized POT updates and format checks.
- **Integration role:** Drives Russian text across compositor controls, workspace/window operations, Wayland/Xwayland settings, and diagnostic errors.
- **Risks:** Contains substantial `#~` obsolete segment, which can obscure active maintenance; mistranslation risk is highest in technical policy strings and command-line option descriptions; placeholder mismatch remains a hard failure vector.
- **Study notes:** Validate modern active strings separately from obsolete backlog, and audit technical terms (Wayland/Xwayland, “grab”, compositor modes) for consistency with GNOME Russian conventions.

