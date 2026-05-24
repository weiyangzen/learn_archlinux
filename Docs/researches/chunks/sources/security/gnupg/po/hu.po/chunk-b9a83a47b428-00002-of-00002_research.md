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
