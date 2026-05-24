# Research: sources/desktop/glib/po/kab.po

Source group: `group-009952-e6510543d789`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/kab.po`

- **Purpose**
  - Kabyle (`Language: kab`) gettext catalog for GLib/GIO user-facing strings (errors, CLI help, diagnostics, date/time labels, size units).
  - Localizes runtime/library messages and command output across many GLib components (`gio/*`, `glib/*`, `girepository/*`).

- **Important symbols/configuration**
  - PO header metadata:
    - `Project-Id-Version: glib-2-80`
    - `Plural-Forms: nplurals=2; plural=n>1;` (critical for plural message selection)
    - `X-DL-State: Translating` indicates in-progress translation state.
  - Core PO fields used heavily:
    - `msgid` / `msgstr`
    - `msgctxt` for disambiguation (e.g., `GDateTime`, month/weekday contexts)
    - `msgid_plural` with indexed `msgstr[0]`, `msgstr[1]`
    - `#, c-format` markers for format-string safety (`%s`, `%d`, `%u`, etc.).

- **Dependencies**
  - Standard gettext toolchain and GLib i18n integration (`xgettext/msgmerge/msgfmt` workflow).
  - Source references (`#: gio/...`, `glib/...`) bind entries to upstream code locations for translator context.
  - Editing tool noted: `Poedit 3.4.2`.

- **Integration role**
  - Consumed at runtime through GLib’s translation domain for Kabyle locale.
  - Affects CLI tools (`gio`, `gsettings`, `gdbus`, `gresource`, `glib-compile-*`) and library error messages, impacting UX and support diagnostics for Kabyle users.

- **Risks**
  - Many entries still have empty `msgstr` (untranslated), so fallback to English will be mixed with Kabyle.
  - Any mismatch in `c-format` placeholders or plural indexes can cause runtime formatting issues.
  - Quote/escape consistency (including smart quotes and UTF-8 punctuation) must remain valid PO syntax.
  - Terminology consistency risk across very broad technical domains (D-Bus, sockets, filesystems, TLS, regex).

- **Study notes**
  - Prioritize untranslated high-frequency/error-path strings first (I/O, networking, D-Bus, CLI usage errors).
  - Validate with `msgfmt --check-format` to catch placeholder/plural mistakes early.
  - Review pluralized and contextualized date/time/unit entries carefully; they are linguistically sensitive and widely visible.
  - Keep an eye on source churn: this catalog maps to `glib-2-80`, so upstream msgid changes can quickly create stale or orphaned translations.

