# Research: sources/desktop/glib/po/be.po

Source group: `group-009917-8db37f88752e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/be.po`

- **Purpose**: Belarusian (`be`) gettext catalog for GLib/GIO user-facing strings, covering CLI help, diagnostics, runtime errors, and locale-sensitive date/time/unit text.
- **Important symbols/configuration**:
  - Header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team fields.
  - Encoding and format: `charset=UTF-8`, `Content-Transfer-Encoding: 8bit`.
  - Plural logic: `Plural-Forms: nplurals=3; ...` (critical for correct Belarusian plural selection).
  - Extensive `#: path:line` source references into `gio/*` and `glib/*`.
  - Many entries still have empty `msgstr ""` (untranslated).
  - Includes active entries plus obsolete `#~` historical strings.
- **Dependencies**:
  - GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and GLib i18n build flow.
  - Upstream source string stability in referenced C files.
  - Translator tooling (e.g., Poedit, noted by `X-Generator`).
- **Integration role**:
  - Loaded via locale selection (`LANG/LC_MESSAGES`) to localize GLib/GIO messages across apps and CLI tools (`gio`, `gsettings`, `gresource`, `gdbus`, etc.).
  - Serves as a shared UX surface because many desktop/Linux apps indirectly display these GLib/GIO messages.
- **Risks**:
  - Empty translations cause fallback to English, yielding mixed-language UX.
  - Placeholder safety risk (`%s`, `%d`, `%u`, plural forms) if translations diverge from format specifiers.
  - Terminology consistency risk across large domains (D-Bus, networking, filesystems, TLS, schema tooling).
  - Long/complex diagnostic strings are prone to truncation/grammar errors in Belarusian.
- **Study notes**:
  - Prioritize untranslated high-frequency/error-path strings first (I/O, network, D-Bus, file ops).
  - Validate with `msgfmt --check` and plural-form test cases.
  - Spot-check command help blocks for readability and argument-token consistency (`COMMAND`, `PATH`, `SCHEMA[:PATH]`).
  - Compare with adjacent Slavic locales for consistency where Belarusian grammar choices are ambiguous.

