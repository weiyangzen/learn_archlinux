# Research: sources/desktop/mutter/po/pt.po

Source group: `group-011609-3b19fcbb644f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/pt.po`

- **Purpose**
  - Portuguese (`pt`) gettext catalog for Mutter UI/CLI/schema strings.
  - Localizes user-visible text across window management, workspaces, Wayland/Xwayland settings, monitor handling, and Mutter Development Kit (MDK) UI.

- **Important symbols/configuration**
  - PO header metadata defines translation behavior and provenance:
    - `Language: pt`, `Plural-Forms: nplurals=2; plural=(n != 1);`
    - `POT-Creation-Date: 2026-02-28`, `PO-Revision-Date: 2026-03-03`
    - `X-DamnedLies-Scope: partial` (not a fully completed locale set).
  - Core PO constructs used heavily:
    - `msgid`/`msgstr` pairs
    - source refs `#:` to XML schema/UI/C sources
    - `msgctxt` for disambiguation
    - `#, c-format` entries requiring strict format placeholder preservation.
  - Many `#~` obsolete entries retained (legacy Metacity-era strings).

- **Dependencies**
  - Depends on gettext tooling/runtime behavior (PO parsing, locale selection).
  - Tied to source string templates from:
    - keybinding XML files (`data/50-mutter-*.xml`)
    - GSettings schema templates (`org.gnome.mutter*.gschema.xml.in`)
    - C/UI files under `src/` and `mdk/`.

- **Integration role**
  - Build-time: compiled from PO into binary message catalogs.
  - Runtime: Mutter resolves translated strings for Portuguese locale in settings UIs, dialogs, notifications, CLI help/error text, and MDK menus/forms.

- **Risks**
  - `c-format` mismatch risk (`%s`, `%d`, ordering) can break runtime formatting.
  - Terminology consistency risk (`ecrã`/`visor`, “monitor”, “workspace”) across modules.
  - Accelerator/shortcut label risk where underscores and mnemonic expectations must align.
  - Partial translation scope may leave untranslated/fallback English strings.
  - Large obsolete block can increase maintenance noise and reviewer confusion.

- **Study notes**
  - Validate with `msgfmt --check` to catch format and syntax issues.
  - Prioritize review of safety/ops-facing strings (Xwayland grabs, endianness, experimental features) for precision.
  - Track changes by source refs: schema/help text edits in upstream will quickly drift this file.
  - Treat `#~` entries as historical context only unless explicitly reactivated upstream.

