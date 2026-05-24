# Research: sources/base-system/cryptsetup/po/uk.po

Source group: `group-001286-cfe230949a3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/po/uk.po`

- **Purpose**: Ukrainian gettext catalog for `cryptsetup` (CLI + library messages), covering runtime errors, warnings, prompts, help text, and security confirmations across LUKS/LUKS2, dm-crypt, verity, integrity, BITLK, FVAULT2, OPAL, and reencryption flows.
- **Important symbols/configuration**:
  - Standard PO metadata header (`Project-Id-Version: cryptsetup 2.8.5-rc0`, `POT-Creation-Date: 2026-03-30`, `Language: uk`).
  - `Plural-Forms: nplurals=1; plural=0;` (Ukrainian plural rule configured here as single form).
  - Extensive `#, c-format` entries with format placeholders (`%s`, `%d`, `%<PRIu64>`, escaped newlines) that must stay spec-compatible.
  - Source references (`#: lib/...`, `src/...`, `tokens/...`) map each msgid to code locations.
  - Contains active entries plus obsolete history entries prefixed by `#~`.
- **Dependencies**: GNU gettext toolchain (`xgettext/msgmerge/msgfmt`), libintl runtime locale loading, and cryptsetup source strings as the canonical keys.
- **Integration role**: Built into locale artifacts (`.mo`) used at runtime when `uk` locale is selected; directly affects operator-facing safety messages and interactive decision prompts.
- **Risks**:
  - Placeholder mismatch or reordered specifiers can cause format/runtime issues.
  - Semantic drift can weaken safety messaging (critical for destructive operations like wipe/format/reencrypt).
  - Large surface area increases chance of regressions when upstream msgids change.
  - A few strings appear linguistically suspicious in this snapshot (possible polarity/wording issues), so QA review is important.
- **Study notes**:
  - Treat this file as security-relevant UX, not just localization.
  - Validate with strict PO checks (`msgfmt -c`) and targeted review of high-impact prompts/warnings.
  - Prioritize consistency for technical terms (OPAL, keyslot, reencryption, deferred remove, integrity modes) and placeholder fidelity.

