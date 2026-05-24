# Research: sources/desktop/mutter/po/ne.po

Source group: `group-011605-6f8debdc72f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/ne.po`

**Purpose**
- Nepali (`ne`) gettext catalog for Mutter UI/CLI strings.
- Localizes window-management actions, workspace/monitor navigation, Wayland/X11 settings descriptions, runtime errors, and command-line option help text.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version`, `POT-Creation-Date: 2025-03-11`, `PO-Revision-Date: 2025-03-12`
  - `Language: ne`, `Plural-Forms: nplurals=2; plural=n !=1;`
  - `X-Generator: Poedit 3.5`
- Standard gettext keys:
  - `msgid` (source string), `msgstr` (Nepali translation), `msgctxt` (context disambiguation), `#, c-format` (format-string contract).
- Source references (`#:`) map strings to mutter XML keybinding definitions, GSettings schema docs, and C sources.
- Contains many obsolete entries prefixed with `#~` (historical Metacity/Mutter strings retained by PO tooling/history).

**Dependencies**
- Depends on gettext toolchain/runtime (`msgfmt`, locale loading) and Mutter’s marked translatable strings in:
  - `data/*.xml`, `data/*.gschema.xml.in`, and multiple `src/*` files.
- Format-safe behavior depends on preserving placeholders (`%s`, `%d`, etc.) where `c-format` is declared.

**Integration role**
- Compiled into `.mo` and loaded when user locale is Nepali.
- Affects:
  - Keyboard shortcut labels and help text.
  - Settings descriptions in GNOME/Mutter schemas.
  - Runtime notifications/errors shown by compositor/window manager components.
- Helps keep CLI/GUI/system messaging consistent for Nepali users across X11 and Wayland paths.

**Risks**
- Semantic drift/mismatch in some entries appears possible from visible text:
  - Some “monitor” actions translated like “workspace” actions.
  - Wayland `Switch to VT N` appears translated as switching to workspace `N`.
- Long schema-doc translations are high-risk for subtle meaning loss (security/behavioral flags such as Xwayland grabs, endianness, experimental features).
- Formatting risk if translators accidentally alter `c-format` placeholders.
- Obsolete `#~` block is large; not runtime-active, but can obscure maintenance review.

**Study notes**
- Prioritize QA on safety/behavior-sensitive strings (Xwayland security knobs, experimental feature descriptions, compositor startup flags).
- Run gettext validation in future review:
  - `msgfmt --check --check-format ne.po`
- Review high-impact terminology consistency:
  - workspace vs monitor vs VT
  - compositor/window manager/backend terms
- Treat `#~` entries as historical context, not current functional surface.

