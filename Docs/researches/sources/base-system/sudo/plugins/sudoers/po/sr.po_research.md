# Research: sources/base-system/sudo/plugins/sudoers/po/sr.po

Source group: `group-008356-8fe7c27dd506`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/po/sr.po`

- **Purpose**: Serbian (`sr`) gettext catalog for `sudoers` and closely related sudo components (`sudoers` plugin, `visudo`, `sudoreplay`, `cvtsudoers`, `logsrvd`, `sendlog`, auth backends, parser/lexer errors). It localizes user-facing prompts, diagnostics, and CLI help.
- **Important symbols/configuration**:
  - PO header metadata: `Project-Id-Version: sudoers-1.9.18b1`, `POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-11-01`, UTF-8, Poedit generator.
  - `Plural-Forms` for Serbian: `nplurals=3` with the standard Serbian plural rule expression.
  - Extensive `#, c-format` entries: translated strings must preserve printf placeholders (`%s`, `%d`, `%zu`, `%m`, etc.).
  - Source references (`#:`) map each message to concrete C/Yacc/Lex files, giving traceability back to call sites.
  - Obsolete entries marked with `#~` keep historical strings for translator context.
- **Dependencies**:
  - GNU gettext toolchain (`xgettext`, `msgfmt`, runtime `libintl`) and sudo build/install locale handling.
  - Tightly coupled to upstream msgids emitted from many sudo source modules; msgid churn requires catalog updates.
- **Integration role**:
  - Loaded at runtime when locale is Serbian, affecting security prompts, denial messages, parse/config errors, and operational logs shown to users/admins.
  - Cross-cuts multiple binaries/services, so this single catalog impacts UX across local sudo execution and remote log-server flows.
- **Risks**:
  - Any placeholder mismatch in `c-format` entries can cause runtime format errors or broken output.
  - Terminology consistency risk across many subsystems (policy, TLS, LDAP, audit, replay) can confuse operators during incidents.
  - Staleness risk when upstream adds/changes msgids; untranslated/fuzzy/misaligned strings may silently degrade usability.
  - Security-sensitive text (auth failures, cert mismatch, policy denial) must remain semantically exact; mistranslation can cause wrong operator action.
- **Study notes**:
  - Validate with `msgfmt --check --check-format sr.po`.
  - Diff against POT updates to detect new/removed keys and confirm no placeholder-count/type regressions.
  - Review high-impact paths first: authentication prompts, policy denials, TLS/certificate errors, and `visudo` safety prompts.

