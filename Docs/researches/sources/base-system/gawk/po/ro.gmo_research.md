# Research: sources/base-system/gawk/po/ro.gmo

Source group: `group-002160-552a0fe14246`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/gawk/po/ro.gmo`

**Purpose**
- Compiled GNU gettext catalog (binary MO/GMO) for Romanian (`ro`) localization of gawk runtime messages.
- Ships translated UI/error/help strings used at execution time (CLI options, debugger output, parser/runtime diagnostics, extension errors).

**Important symbols/configuration**
- Binary catalog with GNU MO magic/header and string tables (msgid/msgstr pairs).
- Embedded metadata mirrors PO header: `Project-Id-Version: gawk 5.3.66`, `Language: ro`, UTF-8 charset, and Romanian plural rule (`nplurals=3`).
- Contains many `%` format placeholders and command literals (`--posix`, `@include`, debugger commands), which must stay structurally consistent with source msgids.

**Dependencies**
- Generated from `ro.po` via gettext tooling (`msgfmt`).
- Consumed by gawk through gettext/libintl at runtime, based on locale environment (`LANG/LC_*`).

**Integration role**
- Runtime artifact used by installed gawk locale files; not typically hand-edited.
- Acts as the deployable translation payload, while `.po` is the editable source of truth.

**Risks**
- Placeholder mismatch or quoting drift can cause malformed runtime messages.
- Binary can become stale if not regenerated after PO edits.
- If catalog/header encoding/plural metadata is wrong, message selection/formatting can break silently.

**Study notes**
- Treat as build output: review with `msgunfmt`/`msgfmt --check` rather than direct editing.
- Validate parity against `ro.po` whenever msgids change upstream.

---

## FILE: `sources/base-system/gawk/po/ro.po`

**Purpose**
- Human-maintained Romanian translation source for gawk message domain.
- Maps msgids from many gawk modules (`awkgram.y`, `builtin.c`, `io.c`, `debug.c`, extensions, regex support) to `msgstr`.

**Important symbols/configuration**
- Header fields define translation behavior and provenance:
  - `Project-Id-Version: gawk 5.3.66`
  - `Language: ro`
  - `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=3; plural=(n==1 ? 0 : (n==0 || (n%100 > 0 && n%100 < 20)) ? 1 : 2);`
- Includes translator commentary and revision history (useful for terminology decisions and rationale).
- Keeps many `c-format` entries; format tokens/order are critical.

**Dependencies**
- Input from gettext extraction (`xgettext`/POT from gawk sources).
- Output to `ro.gmo` via `msgfmt`.
- Runtime consumption through gettext/libintl in gawk.

**Integration role**
- Canonical editable localization file in the source tree.
- Central i18n integration point linking source code diagnostics/help text to Romanian output.

**Risks**
- `PO-Revision-Date` predates `POT-Creation-Date` in header; may indicate metadata drift or potential untranslated delta risk.
- Format-specifier mismatches (`%s`, `%d`, `%.*s`, escaped sequences) can cause runtime formatting bugs.
- Terminology inconsistencies are possible due to long-lived, multi-year edits and manual commentary.
- Obsolete (`#~`) entries can accumulate and obscure active coverage during maintenance.

**Study notes**
- Run `msgfmt --check --check-format` as mandatory validation.
- Diff against current POT to identify untranslated/fuzzy/new strings.
- Preserve literal tokens and command names exactly; only natural-language parts should change.

