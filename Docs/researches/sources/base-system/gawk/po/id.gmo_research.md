# Research: sources/base-system/gawk/po/id.gmo

Source group: `group-002151-2d1289785e79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gawk/po/he.po`

**Purpose**
- Hebrew gettext catalog for GNU Awk diagnostics, warnings, debugger UI text, CLI help, and extension/runtime errors.

**Important symbols / configuration**
- PO header metadata is present and current enough to track provenance:
  - `Project-Id-Version: gawk 5.2.60`
  - `POT-Creation-Date: 2026-02-22`
  - `PO-Revision-Date: 2026-01-08`
  - `Language: he`
  - `Plural-Forms: nplurals=4; ...`
- Uses gettext conventions heavily:
  - `#, c-format` indicates printf-style placeholder safety requirements.
  - `#, fuzzy` marks translations needing review.
  - Source refs (`#: awkgram.y:...`, `builtin.c:...`) show wide coverage across parser/runtime/debugger.

**Dependencies**
- GNU gettext workflow (`xgettext`/`msgmerge`/`msgfmt`) and gawk’s `gettext`/`libintl` runtime localization path.
- Upstream source message keys from many C/Yacc files.

**Integration role**
- Provides Hebrew runtime/localized output for gawk (errors/help/debugger strings), likely compiled into `.mo` during build/install.

**Risks**
- Some entries are `fuzzy` or untranslated (`msgstr ""`), which can cause mixed-language UX.
- Placeholder mismatches in `c-format` strings can break runtime formatting if not validated.
- RTL/LTR punctuation and quoting issues are possible in terminal output due to Hebrew directionality and embedded code tokens.

**Study notes**
- Run format and catalog checks (`msgfmt --check --check-format`) before release.
- Prioritize `fuzzy` entries and empty `msgstr` values.
- Spot-check debugger/help strings because they are long and command-sensitive.

---

## `sources/base-system/gawk/po/id.gmo`

**Purpose**
- Compiled GNU MO binary for Indonesian localization of gawk (runtime-consumable translation artifact, not source-editable PO text).

**Important symbols / configuration**
- Binary contains catalog tables and embedded metadata/strings; visible metadata includes:
  - `Project-Id-Version: gawk 5.3.66`
  - `PO-Revision-Date: 2026-02-13`
  - `Language: id`
  - `Content-Type: ... charset=ISO-8859-1`
- Contains both msgids and Indonesian msgstr text used by `libintl` lookup.

**Dependencies**
- Generated from an `id.po` source via `msgfmt`.
- Loaded by gettext at runtime from locale message directories.

**Integration role**
- Deployed localization asset for Indonesian users; maps gawk message keys to translated strings during execution.

**Risks**
- Binary file is not practical for code review diffs; changes are opaque/noisy.
- Version skew risk: this artifact advertises `gawk 5.3.66`, while the Hebrew PO in this work item is `5.2.60`.
- Charset declaration (`ISO-8859-1`) can become a compatibility footgun if toolchain assumes UTF-8 end-to-end.

**Study notes**
- Prefer reviewing/updating `id.po`, then regenerating `.gmo`.
- Validate integrity with `msgunfmt`/`msgfmt --check` rather than manual binary inspection.
- Confirm locale install path and runtime loading (`LANG=id_*`) in integration tests.

