# Research: sources/desktop/glib/po/ca.po

Source group: `group-009923-0933111a323f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/ca.po`

**Purpose**
Catalan (`ca`) gettext catalog for GLib/GIO/GIRepository user-facing strings: CLI help, diagnostics, runtime errors, protocol/parser messages, and date/time localization tokens. It maps upstream `msgid` text to `msgstr` for localized output.

**Important symbols/configuration**
- PO metadata header is significant:
  - `Language: ca`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2026-03-03`
  - `PO-Revision-Date: 2026-03-09`
  - `X-Project-Style: gnome`
- Extensive `#: path:line` references tie entries to source producers (`gio/*`, `glib/*`, `girepository/*`).
- Uses pluralized entries (`msgid_plural` + `msgstr[0/1]`) and contextual entries (`msgctxt`) for month/day/date formatting and size units.
- Contains many `%s`/`%d`/`%u` format placeholders and quoted tokens (`“%s”`, option names, protocol literals), which must remain structurally correct.

**Dependencies**
- Gettext toolchain (`xgettext/msgmerge/msgfmt`) and GNOME translation workflow.
- Upstream GLib/GIO sources that emit these strings.
- Runtime locale environment (Catalan locale selection) for loading compiled catalog (`.mo`), inferred from standard gettext behavior.

**Integration role**
This file is the localization layer between GLib internals and Catalan users. When applications or tools (e.g., `gio`, `gsettings`, `gdbus`, schema/resource compilers) run under `ca`, translated strings from this catalog become the visible UX for errors/help/status output.

**Risks**
- Placeholder mismatch risk (`%` specifiers, plural indexes) can cause broken formatting or runtime warnings.
- Semantic drift as upstream `msgid`s change frequently across many subsystems.
- Terminology consistency issues across domains (D-Bus, sockets, TLS, filesystem, regex, CLI verbs).
- Locale-sensitive formatting strings (`GDateTime`, units) can regress user-facing correctness if altered casually.

**Study notes**
- High-value QA targets: entries with `c-format`, plural forms, and `msgctxt`.
- Cross-check command-help strings for consistency (`Usage`, `COMMAND`, argument placeholders).
- Given broad subsystem coverage, treat this file as a release-critical i18n artifact: small mistakes have wide runtime impact.

