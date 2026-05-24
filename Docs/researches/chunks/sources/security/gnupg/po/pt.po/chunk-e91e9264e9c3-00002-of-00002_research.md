### `sources/security/gnupg/po/pt.po` (CHUNK `chunk-e91e9264e9c3-00002-of-00002`)

**Purpose**
- Portuguese (`pt`) localization catalog for GnuPG user-facing CLI/help/runtime messages.
- This chunk focuses on `gpgconf`, `gpg-check-pattern`, smartcard/YubiKey/card-daemon interaction text, and some obsolete historical strings.

**Important symbols / configuration cues**
- `msgid` / `msgstr` pairs define source-English to Portuguese translations.
- Format-sensitive entries marked `#, c-format` contain placeholders like `%s`, `%d` that must remain structurally compatible.
- Macro-style tokens (e.g., `@GPGCONF@`, `@GNUPG@`) indicate build-time substitution and must be preserved exactly.
- Obsolete entries are prefixed with `#~`; they are retained for history but not active in current runtime catalogs.

**Dependencies**
- Consumed by gettext/libintl tooling during build/install of locale files (e.g., `.po` → `.mo` pipeline).
- Coupled to upstream command code that emits these exact `msgid` strings (`gpgconf`, card management commands, pattern checker, etc.).

**Integration role**
- Provides localized UX for command usage text, prompts, warnings, and operational status messages.
- Includes security-relevant interaction prompts (key replacement, User Interaction Flag warnings, PIN/KDF/card reset flows), so clarity directly affects operator actions.

**Risks / quality concerns**
- Placeholder integrity risk: `%s/%d` order/count mismatch would cause formatting/runtime issues.
- Token preservation risk: accidental translation of `@...@` macros, command literals, or stdin references could break meaning.
- Security UX risk: mistranslation of irreversible-warning text (factory reset, UIF) can lead to destructive user mistakes.
- Consistency risk: mix of localized and borrowed terms (`reset`, `daemon`, `User Interaction Flag`) may reduce clarity if style guide is inconsistent.

**Study notes**
- Verify all `c-format` entries with `msgfmt --check-format` in QA.
- Cross-check card/YubiKey warning prompts against English originals for semantic parity, especially irreversible actions.
- Review whether Portuguese variant style (pt-PT vs pt-BR wording) is intentional for this catalog, since wording appears pt-PT-leaning.
