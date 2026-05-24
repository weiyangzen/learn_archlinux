# Research: sources/multimedia/v4l-utils/v4l-utils-po/v4l-utils.pot

Source group: `group-026341-54b5f0da3244`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/v4l-utils-po/pt_BR.po`

**Purpose:** Brazilian Portuguese localization catalog for `v4l-utils` CLI messages (`keytable`, `ir-ctl`, `dvb-*` tools).

**Important symbols/configuration:**  
- Standard GNU gettext `.po` structure: header + many `msgid`/`msgstr` pairs.
- Header shows `Language: pt_BR`, `PO-Revision-Date: 2017-05-06`, `POT-Creation-Date: 2026-05-19` (translation is older than template).
- Uses `#, fuzzy` markers heavily (needs review).
- Uses `#, c-format` on many entries; `%d/%s/%llx/%m` placeholders must stay exact.

**Dependencies:**  
- Generated/consumed by gettext tooling (`xgettext/msgmerge/msgfmt`) in build/release flow.
- Mapped to source strings from `utils/keytable/keytable.c`, `utils/ir-ctl/ir-ctl.c`, `utils/dvb/*.c`.

**Integration role:**  
- Provides localized help, errors, and diagnostics at runtime when locale is `pt_BR`.
- Falls back to English for empty `msgstr` entries.

**Risks:**  
- Staleness: many new strings from 2026 template likely untranslated.
- Fuzzy strings may be semantically outdated or wrong.
- Some entries are empty; UX becomes mixed-language.
- Any placeholder mismatch in `c-format` strings can break formatting or crash in strict checks.

**Study notes:**  
- Prioritize fuzzy/empty entries in high-visibility help text and error paths.
- Run `msgfmt --check --check-format pt_BR.po` during QA.
- Compare against current `.pot` to measure translation coverage drift.

---

## `sources/multimedia/v4l-utils/v4l-utils-po/uk.po`

**Purpose:** Ukrainian localization catalog for the same `v4l-utils` message domain.

**Important symbols/configuration:**  
- Header: `Language: uk`, `PO-Revision-Date: 2015-12-30`, `POT-Creation-Date: 2026-05-19`.
- Includes Ukrainian plural rule (`Plural-Forms: nplurals=3; ...`), important for any pluralized entries.
- Large portion of entries have empty `msgstr`, plus some fuzzy/legacy translated strings.

**Dependencies:**  
- Same gettext pipeline and same C source message IDs as other locales.
- Heavily coupled to message extraction line references in `utils/*`.

**Integration role:**  
- Intended to provide Ukrainian UI/CLI output.
- Current state suggests frequent fallback to English due to missing translations.

**Risks:**  
- Very low effective localization coverage for modern strings.
- Old translation metadata indicates likely drift from current code semantics.
- Fuzzy carryover translations can introduce incorrect technical meaning.

**Study notes:**  
- Treat this file as needing broad refresh, not just spot edits.
- Validate format specifiers with `msgfmt --check-format`.
- Triage by command help blocks first (`keytable`, `ir-ctl`, `dvbv5-zap`) for biggest user impact.

---

## `sources/multimedia/v4l-utils/v4l-utils-po/v4l-utils.pot`

**Purpose:** Master gettext template (`.pot`) containing canonical English source strings for all translatable `v4l-utils` CLI messages.

**Important symbols/configuration:**  
- Header defines template metadata (`Project-Id-Version`, `POT-Creation-Date: 2026-05-19`).
- Every translatable string appears as `msgid` with empty `msgstr`.
- Source references (`#: utils/...`) identify origin in code.
- `#, c-format` marks format-sensitive strings.

**Dependencies:**  
- Produced from C sources by extraction tools (typically `xgettext`).
- Upstream input for each locale `.po` via `msgmerge`.
- Indirectly tied to release cadence of `v4l-utils` source updates.

**Integration role:**  
- Source of truth for translators; drives what strings need localization.
- Synchronization anchor between code and locale catalogs.

**Risks:**  
- Any typo or wording ambiguity here propagates to all locales.
- Frequent source-string churn can invalidate existing translations quickly.
- Incorrect `c-format` tagging would undermine translation validation.

**Study notes:**  
- Use this file as baseline when auditing locale completeness.
- Diff `.pot` revisions between releases to scope translator workload.
- Keep translator comments/context close to complex hardware/protocol strings to reduce fuzzy churn.

