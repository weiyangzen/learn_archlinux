# Research: sources/desktop/flatpak/po/nl.po

Source group: `group-009689-d3f29a57de12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/po/nl.po`

**Purpose**
- Dutch (`nl`) gettext catalog for Flatpak.
- Localizes CLI, transaction, portal, system-helper/polkit, and common library messages from English `msgid` to Dutch `msgstr`.

**Important symbols/configuration**
- Standard PO header fields are present (`Project-Id-Version`, `POT-Creation-Date`, `Language: nl`, etc.).
- `Plural-Forms: nplurals=2; plural=(n != 1);` matches Dutch pluralization rules.
- Entries are mapped to source locations via `#:` comments (many `app/*`, `common/*`, `portal/*`, `system-helper/*`).
- Uses `#, fuzzy` markers for translations needing review.
- Some entries have empty `msgstr` (untranslated; will fall back to source language at runtime).

**Dependencies**
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt` class of tooling).
- Flatpak build/release localization pipeline consuming PO files.
- Source string stability in referenced C and policy files; placeholder integrity (`%s`, `%d`, `%u`, etc.) must match.

**Integration role**
- User-facing text surface for nearly all Flatpak CLI flows: install/update/remove/search/run/build/remote/config/repair/permissions.
- Also covers policy/auth prompts and portal update prompts, affecting security-sensitive UX.
- Acts as one locale artifact among many under `po/`, likely compiled into MO files for runtime i18n lookup.

**Risks**
- Staleness signals: `POT-Creation-Date` is 2026-04-29, but header `PO-Revision-Date`/`Last-Translator` are older; suggests metadata drift.
- Multiple `fuzzy` entries include clearly mismatched translations (example pattern: msgid semantics changed but old msgstr retained), creating misleading UI text.
- Several untranslated new strings (notably OCI/image/FD/conditional-option related), causing mixed Dutch/English UX.
- Placeholder/format-string risk in fuzzy or outdated entries; must ensure `%` tokens remain structurally compatible.
- Terminology inconsistency/typos in some strings can reduce clarity in operational or error contexts.

**Study notes**
- Prioritize review of all `#, fuzzy` and empty `msgstr` entries first; they are highest-impact quality gaps.
- Run `msgfmt --check` and placeholder-focused QA to catch format incompatibilities.
- Reconcile header metadata (`PO-Revision-Date`, `Last-Translator`) with actual latest edits.
- Do targeted pass on newly introduced OCI/JSON/FD/parental-controls strings, which appear most likely to have lagging Dutch coverage.

