# Research: sources/base-system/cryptsetup/po/sr.po

Source group: `group-001284-70d415be432e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/po/sr.po`

### Purpose
Serbian (`sr`) gettext catalog for `cryptsetup` (CLI + lib messages).  
It localizes operational output, warnings, prompts, and errors spanning LUKS/LUKS2, dm-crypt, dm-verity, dm-integrity, OPAL, BITLK, FVAULT2, TCRYPT, token plugins, and reencryption flows.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: cryptsetup-2.8.2-rc0`
  - `POT-Creation-Date: 2025-12-12`
  - `PO-Revision-Date: 2026-01-14`
  - `Language: sr`, UTF-8
- Plural rules are explicitly set:
  - `Plural-Forms: nplurals=3; ...`
- Standard gettext structure:
  - `msgid` (source English), `msgstr` (Serbian translation)
  - source references `#:` map each string back to C files/lines
  - many `#, c-format` entries require strict placeholder preservation
- Contains obsolete history entries (`#~ msgid/msgstr`) for removed/changed upstream strings.

### Dependencies
- Gettext toolchain and runtime locale loading (`.po` -> `.mo` during build/install).
- Tight coupling to upstream message keys in cryptsetup source:
  - `lib/setup.c`, `lib/luks2/*`, `src/cryptsetup.c`, `src/veritysetup.c`, `src/integritysetup.c`, token plugin sources, etc.
- Depends on format-string compatibility with C printf-style specifiers (`%s`, `%d`, `%<PRIu64>`, escaped newlines).

### Integration role
This file is the Serbian UI surface for cryptsetup behavior. It directly affects:
- operator safety prompts (destructive confirmations),
- diagnostics used in incident/debug workflows,
- usability of advanced flows (reencryption recovery, token auth, OPAL handling).

Because many strings are security-critical prompts, translation accuracy changes operational risk.

### Risks
- Format-token drift risk in `c-format` messages (wrong/missing specifiers can break output or mislead operators).
- Technical semantic drift in specialized terms (integrity/verity/OPAL/reencryption), which can cause wrong user decisions.
- Visible quality anomalies in some entries (typos/mixed scripts/garbled fragments) suggest potential translation regressions.
- Obsolete (`#~`) blocks can hide outdated terminology and complicate maintenance review.
- Confirmation semantics must remain exact (e.g., explicit “type YES/yes” workflows).

### Study notes
- Prioritize QA on:
  1. `c-format` entries,
  2. destructive prompts and recovery instructions,
  3. reencryption/integrity/OPAL paths.
- Cross-check Serbian strings against current POT around recently changed subsystems (LUKS2 reencryption, token handling).
- Run gettext validation (`msgfmt --check-format`) and targeted runtime smoke tests under `LANG=sr_*`.


