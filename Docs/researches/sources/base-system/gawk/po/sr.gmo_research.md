# Research: sources/base-system/gawk/po/sr.gmo

Source group: `group-002161-f000fa741a5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/gawk/po/rw.po`

**Purpose**
- Kinyarwanda (`rw`) gettext catalog for `gawk` user-facing diagnostics/help text.
- Maps `msgid` (English source strings from gawk C/Yacc sources) to `msgstr` translations.

**Important symbols/configuration**
- Header shows older lineage: `Project-Id-Version: gawk 3.1.4`, `POT-Creation-Date: 2011-03-18`, `PO-Revision-Date: 2005-04-04`.
- Locale metadata: `Language: rw`, `Content-Type: UTF-8`.
- Heavy use of `#, fuzzy` flags and many empty `msgstr ""` entries.
- Contains obsolete entries prefixed by `#~` (historical/deleted source strings).

**Dependencies**
- GNU gettext toolchain (`msgfmt`, `msgmerge`) and gawk POT template.
- Runtime dependency on libc/gettext locale resolution to load this catalog when locale is `rw`.

**Integration role**
- Part of gawk i18n packaging under `po/`; compiled into binary `.gmo/.mo` during build/install.
- Provides localized warnings/errors/help for parser, evaluator, I/O, regex, extensions, and CLI options.

**Risks**
- Staleness: header dates/versions suggest this catalog lags modern gawk strings.
- Quality/coverage risk: many fuzzy/partial translations and untranslated messages can cause mixed-language UX.
- Drift risk: if POT changed, placeholders/format specifiers may become mismatched unless validated.

**Study notes**
- Validate with `msgfmt --check --statistics rw.po`.
- Rebase with `msgmerge` against current `gawk.pot`; prioritize unfuzzy + placeholder-safe updates.
- Review obsolete `#~` entries only as translation memory, not active output.

---

## FILE: `sources/base-system/gawk/po/sr.gmo`

**Purpose**
- Compiled GNU message object (`.gmo`) for Serbian (`sr`) translations of gawk.
- Binary runtime artifact consumed directly by gettext; not intended for manual editing.

**Important symbols/configuration**
- Embedded metadata indicates modern source: `Project-Id-Version: gawk-5.3.66`, `PO-Revision-Date: 2026-02-26`.
- Includes locale/plural config: `Plural-Forms: nplurals=3; ...` (critical for Serbian plural handling).
- String table includes broad coverage: CLI help, debugger commands, sandbox/persistent-memory, CSV, MPFR/GMP, namespace/extension diagnostics.

**Dependencies**
- Generated from `sr.po` via gettext (`msgfmt`).
- Loaded by gettext/libintl when Serbian locale is active.

**Integration role**
- Install-time/runtime localization payload for Serbian messages.
- Reflects newer gawk feature surface than the old `rw.po` file.

**Risks**
- As a binary blob, hard to diff/review; corruption or accidental manual edits are difficult to detect by inspection.
- Source-of-truth risk: if `sr.po` is not tracked/updated alongside this file, reproducibility suffers.
- Possible translation QA issues must be fixed in `sr.po`, then recompiled (not patched in `.gmo`).

**Study notes**
- Treat `.gmo` as build output; edit `sr.po` and regenerate.
- Run `msgunfmt sr.gmo` (or compare against `sr.po`) for auditability.
- Add/keep CI checks for `msgfmt --check` and deterministic regeneration to catch drift.

