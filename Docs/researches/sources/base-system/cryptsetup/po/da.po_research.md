# Research: sources/base-system/cryptsetup/po/da.po

Source group: `group-001271-9f3c326aea26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/cryptsetup/po/da.po`

**Purpose**
- Danish GNU gettext catalog for `cryptsetup` (header says `cryptsetup-2.3.1`), mapping English `msgid` strings to Danish `msgstr` for CLI/runtime errors, warnings, prompts, and help text.

**Important symbols / configuration**
- Standard PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/language-team, UTF-8 charset.
- Source references (`#:`) tie each translation to C sources across `lib/*` and `src/*` (e.g., `lib/setup.c`, `src/cryptsetup.c`, `src/veritysetup.c`, `src/integritysetup.c`).
- Uses gettext constructs:
  - Active entries: `msgid`/`msgstr`
  - `#, c-format` markers for printf-style placeholders
  - Obsolete historical entries prefixed by `#~`.

**Dependencies**
- Depends on gettext/i18n toolchain (`.po` compiled to `.mo` during build/install).
- Indirectly coupled to cryptsetup message keys in many modules (dm-crypt, LUKS1/2, reencrypt, verity, integrity, BITLK, TCRYPT paths).

**Integration role**
- User-facing localization layer for almost all operational surfaces:
  - Device activation/deactivation/formatting flows
  - PBKDF/keyslot/token management
  - Reencryption recovery and safety warnings
  - Help/usage text and interactive passphrase prompts.

**Risks**
- Placeholder integrity risk: at least one visible mismatch (`"Discard/TRIM is not supported."` translated with extra `%s`) can cause formatting/runtime issues depending on logging call style.
- Terminology consistency drift across a very large catalog (mixed borrowings like “token/symbol”, “wipe/rydde”, etc.) may reduce operator clarity in high-risk actions.
- Potential staleness: tied to 2020 POT snapshot; newer upstream strings/features may be untranslated or shifted.

**Study notes**
- Prioritize automated PO validation (`msgfmt --check-format`) to catch format-specifier mismatches.
- Review security-critical prompts/warnings first (wipe, reencryption, header restore, keyslot deletion) for exactness.
- Cross-check option/help translations for CLI flag fidelity (e.g., translated prose must not alter flag names/semantics).

