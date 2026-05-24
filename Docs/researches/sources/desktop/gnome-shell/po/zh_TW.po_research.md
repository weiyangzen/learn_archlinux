# Research: sources/desktop/gnome-shell/po/zh_TW.po

Source group: `group-010300-606046606b32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/zh_TW.po`

### Purpose
- Traditional Chinese (`zh_TW`) gettext catalog for GNOME Shell UI text.
- Localizes shell core, login/session flows, quick settings, networking, screenshots/screencast, accessibility, power dialogs, and extension app/tool subprojects.
- Acts as a cross-component localization surface, not just one module.

### Important symbols and configuration
- PO header metadata is present and current for this snapshot:
  - `Project-Id-Version: gnome-shell 3.3.90`
  - `POT-Creation-Date: 2026-01-20`
  - `PO-Revision-Date: 2026-01-26`
  - `Language: zh_TW`, `charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - plural entries (`msgid_plural` + `msgstr[0]`)
  - contexts (`msgctxt`) for disambiguation
  - extracted source references (`#:`) across JS/C/XML/UI files
  - translator comments and obsolete history entries (`#~`).
- Includes format-sensitive strings (`%s`, `%d`, `%H:%M`, `%OB`, etc.) and `javascript-format`/`c-format` markers.

### Dependencies
- GNU gettext toolchain and PO compilation workflow.
- Upstream GNOME Shell source string keys from:
  - `js/` UI/runtime code
  - `src/` C sources
  - `data/*.xml`, `*.desktop`, `*.gschema.xml.in`
  - `subprojects/extensions-app` and `subprojects/extensions-tool`.
- Runtime locale selection in GNOME Shell/GLib stack.

### Integration role
- Serves as the locale binding between canonical English source strings and displayed zh_TW UI text.
- Couples to many GNOME Shell subsystems through source references, so source string churn upstream directly impacts this file.
- Also localizes CLI text for `extensions-tool`, affecting both GUI and command-line UX consistency.

### Risks
- High blast radius: any placeholder/format mismatch can break UI text rendering or produce runtime warnings.
- Semantic mistranslation risk exists; notable example in this snapshot:
  - `msgid "Your connection seems to be secure"` is translated as `您的連線似乎不安全` (opposite meaning).
- Terminology consistency risk across shell vs extensions subprojects (e.g., “Dash”, “Extensions”, “Settings” variants).
- Obsolete (`#~`) entries increase maintenance noise and can hide drift if not periodically pruned/reviewed.

### Study notes
- Prioritize QA on security/authentication/network prompts and destructive actions (power off, force stop, lock/unlock), where wording accuracy matters most.
- Validate all `%` placeholders and time/date format strings against source flags (`no-c-format`, `javascript-format`, `c-format`).
- Track schema and keybinding-related strings (`org.gnome.shell.gschema.xml.in`) since they are tightly linked to settings UX and docs/help text.
- Keep an eye on cross-project sync comments (e.g., “Keep in sync with subprojects/extensions-app”) to prevent divergence.

