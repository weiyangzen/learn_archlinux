# Research: sources/desktop/glib/po/zh_HK.po

Source group: `group-009998-38392e77f063`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/zh_HK.po`

**Purpose**
- Traditional Chinese (Hong Kong) gettext catalog for GLib/GIO user-facing strings (errors, CLI help, diagnostics, date/time labels).
- Localizes messages emitted by many GLib/GIO components (`gdbus`, `gsettings`, streams/filesystem, sockets, regex, markup, spawn, etc.).

**Important symbols/configuration**
- PO header metadata defines catalog behavior:
  - `Language: zh_HK`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;` (Chinese uses single plural form)
  - Version/timestamps indicate an older snapshot (`glib 2.31.21`, revision date 2014-08-21).
- `#, c-format` entries contain format placeholders (`%s`, `%d`, `%lu`) that must stay structurally compatible with source strings.
- `msgctxt` is used to disambiguate same English tokens in different contexts (for example month names and date/time formats).

**Dependencies**
- Gettext toolchain and runtime locale loading (`msgfmt`, `.mo` consumption).
- Tight coupling to upstream GLib/GIO source message IDs and locations (numerous refs into `gio/*.c` and `glib/*.c`).
- Depends on GLib conventions for printf formatting, GVariant signatures, D-Bus terminology, and CLI usage text.

**Integration role**
- Serves as the zh_HK translation layer for core desktop/runtime tooling and libraries, so it affects both end-user apps and developer/admin CLI workflows.
- Impacts clarity of operational errors and help output in Arch/Linux desktop environments using zh_HK locale.

**Risks**
- **Staleness risk:** catalog appears tied to older GLib era; newer msgids may be missing or changed upstream.
- **Semantic inversion risk:** some translations appear to reverse meaning (example pattern: English “must begin/end with ...” translated as “cannot begin/end with ...”), which can mislead users during troubleshooting.
- **Terminology consistency risk:** mixed wording for technical terms (schema/key/path, signal/member, proxy/authentication) may reduce usability.
- **Format-string risk:** any placeholder mismatch in translated `c-format` entries can cause runtime formatting issues.

**Study notes**
- Validate with `msgfmt --check --check-format` and compare against current upstream `zh_HK.po`.
- Run diff against `zh_TW` to catch accidental polarity/constraint inversions.
- Prioritize QA on safety-critical and instruction-like strings (path rules, auth failures, schema constraints, destructive file operations).
- Keep glossary consistency for D-Bus/GSettings/IO terminology before broad updates.

