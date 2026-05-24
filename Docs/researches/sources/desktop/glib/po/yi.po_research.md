# Research: sources/desktop/glib/po/yi.po

Source group: `group-009996-d03cce4e2df2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/xh.po`

- **Purpose**
  - Xhosa gettext catalog for GLib/GIO user-facing strings (errors, CLI help, parsing/IO/network messages, date/time names/formats).
  - Maps `msgid` (English source text) to `msgstr` (Xhosa translation).

- **Important symbols/config**
  - PO header metadata: `Project-Id-Version: glib`, `Language: xh`, UTF-8 encoding.
  - Source linkage via `#:` comments into many GLib/GIO files (`gbookmarkfile.c`, `gfileutils.c`, `gdbus*.c`, `gsocket.c`, etc.).
  - Flags:
    - `#, c-format` means placeholder safety is required (`%s`, `%d`, `%lu`, etc.).
    - `#, fuzzy` marks uncertain/outdated translations.
  - Uses `msgctxt` for disambiguation (e.g., `GDateTime`, month/weekday contexts).
  - Has plural entries (`msgid_plural`) with currently empty `msgstr[0/1]`.

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, `msgmerge`) and GLib i18n runtime.
  - Depends on POT template/schema expected by GLib 2011-era strings.

- **Integration role**
  - Loaded when locale is Xhosa; affects diagnostics and UX text across GLib consumers (including GIO tools like `gsettings`, `gdbus-tool`).

- **Risks**
  - Large untranslated surface (`msgstr ""`), including many modern GIO/DBus/socket strings.
  - Many fuzzy entries may be semantically wrong.
  - Header lacks explicit `Plural-Forms`; plural behavior may fall back incorrectly.
  - Date/time localization is partial (`AM/PM` empty, several month names empty).
  - Format-string mismatch risk in fuzzy/edited entries if placeholders drift from `msgid`.

- **Study notes**
  - Prioritize completion of empty/fuzzy strings in high-frequency paths (file IO, network, DBus, CLI errors).
  - Run `msgfmt --check --statistics` and placeholder audits before shipping.
  - Compare against newer GLib POT to identify obsolete vs missing strings.

---

## FILE: `sources/desktop/glib/po/yi.po`

- **Purpose**
  - Yiddish gettext catalog for the same GLib/GIO message domain; localizes runtime errors, command help, and date/time text.

- **Important symbols/config**
  - Header shows very old translation baseline (`PO-Revision-Date: 2003-03-19`), `Language: yi`, UTF-8.
  - Extensive `#:` source references across GLib/GIO modules.
  - `c-format` markers and plural blocks present; many plural translations are empty.
  - `fuzzy` markers appear throughout.
  - `msgctxt` used for `GDateTime` and calendar naming.
  - Includes obsolete historical entries via `#~`.

- **Dependencies**
  - gettext parsing/compilation and GLib locale loading.
  - Coupled to source string evolution from POT (2011 creation date shown in header).

- **Integration role**
  - Provides Yiddish UI/error text for any app/library surface using GLib’s message catalogs (especially low-level error propagation and GLib utilities).

- **Risks**
  - Very incomplete coverage: many empty `msgstr`, especially newer GIO/DBus/network/tooling messages.
  - Translation staleness (2003 base) increases semantic drift against current source messages.
  - Missing explicit `Plural-Forms` header can cause incorrect plural selection.
  - Fuzzy translations may preserve outdated meaning.
  - RTL/script usability concerns should be validated in rendering contexts, though file encoding is UTF-8.

- **Study notes**
  - Validate with `msgfmt --check --statistics` and resolve fuzzy entries first.
  - Add/confirm `Plural-Forms` for Yiddish and verify pluralized byte/unit strings.
  - Focus review on format-string integrity and high-impact operational errors (filesystem, spawn, socket, DBus).

