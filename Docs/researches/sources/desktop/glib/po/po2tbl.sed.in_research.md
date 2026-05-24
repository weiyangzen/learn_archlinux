# Research: sources/desktop/glib/po/po2tbl.sed.in

Source group: `group-009972-10c4ca597392`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/glib/po/pl.po](/home/sansha/Github/learn_archlinux/sources/desktop/glib/po/pl.po)

- **Purpose:** Polish gettext catalog for GLib/GIO/GIRepository user-facing text (errors, CLI help, diagnostics, date/time locale strings, units).
- **Important symbols/config:**
  - PO header fields: `Project-Id-Version`, bug URL, creation/revision dates, translator/team metadata.
  - `Plural-Forms: nplurals=3; plural=(...)` defines Polish plural selection for `msgid_plural`/`msgstr[0..2]`.
  - Widespread `#, c-format` entries require printf-placeholder compatibility.
  - Uses `msgctxt` for context-sensitive translations (notably `GDateTime` and month/weekday variants).
- **Dependencies:** gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`), GLib i18n runtime/domain loading, and source `msgid` strings from many `gio/`, `glib/`, and `girepository/` C files.
- **Integration role:** Built into GLib localization artifacts; at runtime it supplies Polish strings for command tools (`gio`, `gdbus`, `gsettings`, `gresource`) and core library error reporting.
- **Risks:**
  - Placeholder mismatch (`%s/%d/%u`, plural forms) can break runtime formatting.
  - Drift when upstream `msgid` changes may produce stale or semantically off translations.
  - Terminology inconsistency across subsystems (D-Bus, sockets, filesystem, TLS) can hurt operator clarity.
  - Locale-sensitive date/month forms are easy to regress if contexts are merged incorrectly.
- **Study notes:** Validate with `msgfmt --check --check-format`; spot-check high-impact diagnostics (network/auth/filesystem errors) for precision and consistency; monitor plural/context entries during upstream syncs.

## [sources/desktop/glib/po/po2tbl.sed.in](/home/sansha/Github/learn_archlinux/sources/desktop/glib/po/po2tbl.sed.in)

- **Purpose:** Sed script template that converts Uniforum-style `.po` input into a generated C lookup table (`_msg_tbl`) for `catgets`-style message retrieval.
- **Important symbols/config:**
  - Startup block emits C prologue, optional `config.h`, `libgettext.h`, and `const struct _msg_ent _msg_tbl[]`.
  - `@PACKAGE NAME@` placeholder is configure-time substituted.
  - Core parser is `/^msgid/` with multiline continuation handling (`N`, labels `:a/:b/:c`), escaping, and row emission.
  - Hold space stores/updates message index; custom decimal increment routine hides trailing `9`s with `_`, increments, then restores.
  - EOF block emits closing `};` and `int _msg_tbl_length = ...;`.
- **Dependencies:** Portable sed semantics (including branch/test behavior), autoconf substitution, and C-side definitions from `libgettext.h` (`struct _msg_ent`).
- **Integration role:** Legacy build-time conversion path in gettext/GLib localization tooling, likely for environments using table-based catalogs rather than standard `.mo` loading.
- **Risks:**
  - Assumes well-formed PO layout; malformed multiline `msgid` may desync parsing.
  - Sed portability quirks are explicitly worked around; nonstandard sed behavior remains a maintenance risk.
  - Script only processes `msgid` for table emission in this flow; feature scope is narrow versus modern gettext formats.
- **Study notes:** If touched, test on multiple sed implementations and with multiline/edge-case PO fixtures; compare generated table length/content against known catalogs to catch silent parser drift.

