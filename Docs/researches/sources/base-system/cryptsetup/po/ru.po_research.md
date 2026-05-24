# Research: sources/base-system/cryptsetup/po/ru.po

Source group: `group-001282-61b84e8a4257`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/po/ru.po`

**Purpose**
- Russian gettext catalog for `cryptsetup`/`libcryptsetup` user-facing strings (errors, warnings, prompts, CLI help, progress lines, token/plugin text).
- Localizes operational and safety-critical messaging across LUKS/LUKS2, reencryption, dm-verity, dm-integrity, OPAL, BITLK, FVAULT2, TCRYPT, loop-AES, and SSH token flows.

**Important symbols/configuration**
- Standard PO structure: `msgid` (source English) → `msgstr` (Russian), with many `#, c-format` entries requiring exact format-placeholder compatibility.
- Header metadata defines translation behavior and provenance:
  - `Project-Id-Version: cryptsetup 2.7.3-rc0`
  - `POT-Creation-Date: 2024-06-06`
  - `PO-Revision-Date: 2025-04-05`
  - `Plural-Forms: nplurals=3; ...` (Russian plural logic)
- Contains many obsolete entries prefixed by `#~`, useful for historical drift analysis.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, runtime locale lookup) and cryptsetup’s PO/MO install flow.
- Tight coupling to upstream source strings referenced by comments (`#: lib/...`, `src/...`, `tokens/ssh/...`).
- Runtime dependency on locale environment (`LANG/LC_MESSAGES`) for selection.

**Integration role**
- Acts as the RU interface layer for almost all cryptsetup command paths, including interactive confirmations and destructive-operation warnings.
- Supports consistency between library errors and CLI output, improving diagnosability for Russian-speaking operators.

**Risks**
- Placeholder mismatch risk in `c-format` strings (`%s`, `%d`, `%<PRIu64>`, positional formats) can break rendering or misreport values.
- Terminology consistency risk in security-sensitive paths (e.g., mixed wording around reencryption/recovery/locking).
- Obsolete `#~` entries can hide stale phrasing and complicate maintenance.
- Minor quality issues visible in some translations (typos/casing/style), which can reduce clarity under incident pressure.

**Study notes**
- This file is also a subsystem map: the source references reveal high-churn/security-critical modules (`lib/setup.c`, `lib/luks2/luks2_reencrypt.c`, `lib/luks2/luks2_json_metadata.c`, `src/cryptsetup.c`).
- For future research, prioritize validating `c-format` entries and interactive warning prompts first; these have highest correctness and safety impact.

