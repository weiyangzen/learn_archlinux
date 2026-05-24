# Research: sources/desktop/glib/po/fur.po

Source group: `group-009939-865afda4c9db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/fur.po`

- **Purpose**: Friulian (`fur`) gettext catalog for GLib/GIO. It localizes runtime errors, CLI help text, and diagnostics from core libraries (`glib/*`) and tools (`gio`, `gsettings`, `gresource`, etc.).
- **Key configuration in header**:
  - `Project-Id-Version: glib master`
  - `POT-Creation-Date: 2022-10-16`, `PO-Revision-Date: 2022-10-25`
  - `Language: fur`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Translator metadata and tooling (`Poedit`, `HaiPO`).
- **Important symbols/patterns**:
  - `msgid`/`msgstr` pairs, with source refs like `#: gio/gdbusaddress.c:...` mapping strings to code locations.
  - `#, c-format` entries require placeholder-safe translation (`%s`, `%d`, etc.).
  - `msgid_plural` + `msgstr[0/1]` for plural handling.
  - `msgctxt` used for disambiguation (for example date/time/month name contexts).
  - `#, fuzzy` marks uncertain/outdated translations needing review.
  - `#~` obsolete entries kept for history, not active at runtime.
- **Dependencies**:
  - GNU gettext pipeline (`xgettext`/`msgmerge`/`msgfmt`) and GLib i18n loading at runtime.
  - Upstream GLib/GIO source string stability; line refs indicate extraction origin.
- **Integration role**:
  - Directly affects end-user UX for localized errors and command help across GNOME/GLib-based apps and system tools.
  - Acts as locale data, not executable logic, but strongly influences supportability and diagnostics clarity.
- **Risks**:
  - Multiple `fuzzy` and some empty/unfinished `msgstr` entries can cause mixed-language output.
  - `c-format` mismatch risk can break formatting or produce runtime warnings.
  - Catalog appears tied to a 2022 POT; newer upstream strings may be missing or outdated.
  - Inconsistent terminology across huge surface area (D-Bus, TLS, filesystem, networking) can reduce translation quality.
- **Study notes**:
  - Prioritize auditing `#, fuzzy` and empty translations first.
  - Validate format safety and plural correctness (`msgfmt --check-format` style checks).
  - Review high-frequency domains first: `gdbus*`, `gfile*`, `gsettings-tool`, `gio-tool*`, and URI/network error paths.

