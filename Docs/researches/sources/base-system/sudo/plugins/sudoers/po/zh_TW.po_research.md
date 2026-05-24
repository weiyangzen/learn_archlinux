# Research: sources/base-system/sudo/plugins/sudoers/po/zh_TW.po

Source group: `group-008363-2acb4059bbf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/plugins/sudoers/po/zh_TW.po`

**Purpose**
- Traditional Chinese (`zh_TW`) gettext catalog for the sudoers plugin and related sudo/logsrvd components.
- Maps English runtime/user-facing strings (`msgid`) to localized text (`msgstr`) used in CLI prompts, errors, diagnostics, help text, and policy/audit logging paths.

**Important symbols / configuration**
- Header metadata defines translation domain state:
  - `Project-Id-Version: sudoers 1.9.18b1`
  - `POT-Creation-Date: 2025-10-05`
  - `PO-Revision-Date: 2025-11-12`
  - `Language: zh_TW`, `charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;` (single plural form in this locale file)
- Uses printf-style placeholders heavily (`%s`, `%d`, `%u`, `%zu`, `%m`, positional forms like `%2$s`), which must stay format-compatible with source.
- Contains active entries plus obsolete historical entries (`#~ ...`), including one marked `#, fuzzy` in obsolete block.

**Dependencies**
- Consumed by gettext/libintl tooling in build/install pipeline (`.po` -> compiled `.mo`).
- Coupled to source strings across many modules referenced in comments (`#: ...`), including:
  - `plugins/sudoers/*` (policy, auth, logging, visudo, sudoreplay, defaults)
  - `logsrvd/*` (remote I/O logging server, TLS, relay, journal)
  - `lib/eventlog/*`, `lib/iolog/*`, parser/lexer (`gram.y`, `toke.l`)
- Depends on source-string stability: msgid changes invalidate existing translations until merged/refreshed.

**Integration role**
- Provides localized UX for security-critical flows:
  - Password prompts and auth failures
  - Sudoers parse/validation errors
  - Policy deny reasons
  - TLS/log-server diagnostics and recovery messages
  - Tool usage/help for `visudo`, `cvtsudoers`, `sudoreplay`, `sendlog`
- Because this catalog spans many components, it acts as a cross-cutting localization layer for both local policy and remote logging features.

**Risks**
- Placeholder mismatch risk (format specifiers/order drift) can cause malformed output or runtime format warnings/failures.
- Security messaging quality risk: mistranslations in deny/auth/audit/TLS text can mislead operators during incident response.
- Large surface area increases staleness risk when upstream introduces new msgids; untranslated strings may fall back to English.
- Presence of obsolete/fuzzy historical entries can confuse maintenance if not cleaned during periodic l10n syncs.

**Study notes**
- Focus review on high-impact strings: auth prompts, denial reasons, TLS/cert validation, path traversal/protocol errors.
- Verify placeholder fidelity with automated `msgfmt --check-format` in CI.
- Track msgid churn near sudo upgrades (especially around `logsrvd` and policy parsing) and refresh catalog promptly.
- Consider periodic pruning of obsolete `#~` entries to reduce maintenance noise while preserving history in VCS.

