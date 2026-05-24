# Research: sources/security/gnupg/po/hu.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnupg/po/hu.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnupg/po/hu.po/chunk-b9a83a47b428-00001-of-00002_research.md` |
| 2 | 262144-314725 | `Docs/researches/chunks/sources/security/gnupg/po/hu.po/chunk-b9a83a47b428-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b9a83a47b428-00001-of-00002`

## CHUNK: `sources/security/gnupg/po/hu.po` (bytes 0–262144)

### Purpose
This is the Hungarian GNU gettext catalog for GnuPG. It maps English runtime strings (`msgid`) to Hungarian translations (`msgstr`) used across CLI tools, agent daemons, smartcard flows, key management dialogs, and security warnings.

### Important symbols / configuration
- PO metadata header defines catalog identity and locale (`Language: hu`, UTF-8, translator/team, revision date).
- `#, fuzzy` marks uncertain/outdated translations needing review.
- `#, c-format` and `msgid_plural`/`msgstr[n]` indicate format-checked and pluralized messages.
- Pinentry-specific control prefixes appear, e.g. `|pinentry-label|`, `|pinentry-tt|`, `|audit-log-result|`; these are protocol/UI markers, not user text.
- Special escaping/protocol tokens are heavily used and must be preserved exactly: `%s`, `%d`, `%u`, `%zu`, `%0A`, `%%`, `@GPG@`/`@GNUPG@` macros.
- Accelerator/hotkey strings (`yY`, `nN`, `qQ`, `NnCcEeOoQq`, etc.) are locale-sensitive behavior, not just display text.

### Dependencies
- Consumed by GNU gettext tooling (`msgfmt`, runtime locale loaders).
- Bound to GnuPG component string IDs from `gpg`, `gpg-agent`, `scdaemon`, `dirmngr`, `gpgsm`, `gpgconf`, and pinentry interactions.
- Correctness depends on format-string compatibility with upstream source messages.

### Integration role
This file is a user-facing security and UX layer for Hungarian users. It affects:
- Authentication/passphrase prompts.
- Key generation/edit/revocation workflows.
- Compliance/policy warnings and trust model messaging.
- Network/OCSP/CRL/keyserver diagnostics.
A translation error can change user decisions in high-impact crypto operations.

### Risks observed in this chunk
- Many entries are untranslated (`msgstr ""`) and many are `fuzzy`, so runtime fallback to English is likely.
- Large number of security-critical prompts/warnings increases risk of mistranslation impact.
- Format-token mismatch risk is high due dense `%` usage and `c-format` strings.
- Hotkey/accelerator mismatches can break interactive flows.
- Chunk ends mid-entry, so validation must include chunk 2 before concluding catalog integrity.

### Study notes
- Validate with strict checks: `msgfmt --check --check-format`.
- Prioritize review of `fuzzy` and empty entries tied to passphrase, deletion, trust, and revocation prompts.
- Verify all `%` placeholders and plural forms against source.
- Audit pinentry label/tooltips for length constraints and accelerator behavior.

### Chunk 2: `chunk-b9a83a47b428-00002-of-00002`

### `sources/security/gnupg/po/hu.po` (chunk `...00002-of-00002`)

**Purpose**
- Hungarian localization catalog for GnuPG-family tools, focused here on historical/legacy UI text: key management prompts, trust model explanations, keyserver/network errors, crypto algorithm warnings, and CLI help.
- This chunk is dominated by **obsolete entries** (`#~`) and many **fuzzy** flags, indicating translation history and uncertain mappings rather than current authoritative strings.

**Important symbols/configuration**
- `msgid` / `msgstr`: source string vs Hungarian translation.
- `#~`: obsolete translation units (kept for history; generally not emitted in normal builds).
- `#, fuzzy`: translator-marked uncertain mappings.
- Heavy use of printf-style placeholders: `%s`, `%d`, `%u`, `%lu`, `%08lX`; these must stay structurally aligned between source and translation.
- Embedded option/command tokens in text: `--pgp2`, `--edit-key`, `--search-keys`, `gpg-agent`, `scdaemon`, `gpgsm`, `gpgconf`.

**Dependencies**
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and GnuPG i18n loading.
- Runtime string consumers span multiple binaries/components referenced in messages: `gpg`, `gpg-agent`, `dirmngr`, `scdaemon`, keyserver/HKP paths, trustdb/keyring/card flows.

**Integration role**
- Provides operator-facing Hungarian text for security-critical flows: passphrase handling, signature trust decisions, key revocation/deletion warnings, algorithm/compatibility constraints, entropy/RNG warnings, and keyserver diagnostics.
- Even obsolete entries are useful during maintenance to recover prior terminology and consistency when reintroducing or rewording messages.

**Risks**
- Fuzzy/obsolete density can hide drift from upstream semantics; accidental revival of stale strings is possible during merges.
- Placeholder mismatch risk is high in this file class; incorrect `%` specifier order/type can cause runtime format issues.
- Legacy guidance appears (e.g., older keysize/PGP2-era constraints); if reactivated without review, messaging may conflict with modern crypto policy.
- Long explanatory trust text is translation-sensitive; subtle mistranslation can change user security decisions.

**Study notes**
- If validating this locale, prioritize checks for: placeholder parity, option token integrity, and whether any active non-`#~` strings still carry `fuzzy`.
- Treat this chunk primarily as **historical translation backlog** rather than active message surface unless build tooling is configured unusually (e.g., fuzzy inclusion).
