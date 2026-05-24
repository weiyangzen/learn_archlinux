# Research: sources/base-system/cryptsetup/po/zh_CN.po

Source group: `group-001287-6cd23461d521`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/po/vi.po`

- **Purpose**: Vietnamese gettext catalog for `cryptsetup` user-facing messages (CLI + lib errors/prompts).
- **Important symbols/config**:
  - Standard PO header fields (`Project-Id-Version: 1.7.4`, `POT-Creation-Date: 2017-03-02`, `PO-Revision-Date: 2017-03-05`, `Language: vi`, `Plural-Forms: nplurals=1; plural=0;`).
  - `msgid`/`msgstr` pairs with source refs (`#: lib/...`, `src/...`), `c-format` markers, and many obsolete entries via `#~`.
- **Dependencies**:
  - GNU gettext PO workflow (`msgfmt`, `xgettext`, merge/update tooling).
  - Tight coupling to cryptsetup source strings and placeholder formats (`%s`, `%d`, `%<PRIu64>`, escaped newlines).
- **Integration role**:
  - Loaded at runtime for `vi` locale to localize diagnostics, interactive prompts, warnings, and help text.
  - Covers core paths: device-mapper init, RNG/FIPS, LUKS1, loopaes, tcrypt, verity, reencryption, CLI option errors.
- **Risks**:
  - **Very old catalog** (2017, cryptsetup 1.7.x era): likely missing newer features/messages (e.g., newer LUKS2/OPAL/token flows).
  - Some translations appear linguistically awkward/inconsistent; security-critical warnings/prompts may be harder to interpret.
  - `c-format`/placeholder integrity must be preserved; any mismatch can break runtime formatting.
- **Study notes**:
  - Treat as legacy baseline; compare against newer POT to quantify missing/fuzzy/obsolete entries.
  - Prioritize review of destructive-operation prompts and recovery warnings for clarity and accuracy.

## `sources/base-system/cryptsetup/po/zh_CN.po`

- **Purpose**: Simplified Chinese gettext catalog for modern `cryptsetup` (includes newer subsystems and commands).
- **Important symbols/config**:
  - Header indicates newer lineage (`Project-Id-Version: 2.7.3-rc0`, `POT-Creation-Date: 2024-06-06`, `PO-Revision-Date: 2024-09-21`, `Plural-Forms: nplurals=1; plural=0;`).
  - Extensive `msgid` coverage across `lib/`, `src/`, `tokens/ssh/`; includes `c-format`, `fuzzy`, and obsolete `#~` entries.
- **Dependencies**:
  - GNU gettext toolchain and strict placeholder compatibility.
  - Depends on up-to-date cryptsetup message keys, including LUKS2 metadata/reencryption, OPAL, dm-integrity, BITLK, FVAULT2, token plugins.
- **Integration role**:
  - Primary localization surface for Chinese users across core cryptsetup, `veritysetup`, `integritysetup`, and SSH token plugin UX.
  - Captures modern operational states (online/offline reencryption, keyring/token operations, advanced validation errors).
- **Risks**:
  - Presence of `fuzzy` entries and some empty `msgstr` indicates incomplete translation in parts.
  - At least one clearly erroneous translation artifact (“这是微软拼音中文模式的结果...”) suggests QA gaps.
  - Security/destructive prompts must be exact; mistranslation can increase operational risk.
  - New-format strings (progress/status, long warnings) are easy to desync with placeholders/line breaks.
- **Study notes**:
  - This file is substantially more current than `vi.po`; use it as a feature-coverage reference.
  - High-value follow-up: lint for format-specifier parity, enumerate fuzzy/untranslated entries, and review critical warning paths first.

