# Research: sources/base-system/sudo/plugins/sudoers/po/ro.po

Source group: `group-008352-2f31bb005208`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/plugins/sudoers/po/ro.mo`

- **Purpose**: Compiled GNU gettext catalog for Romanian (`ro`) used at runtime by sudo/sudoers components.
- **Important symbols/config**:
  - Contains gettext runtime payload (binary string tables for `msgid`/`msgstr`).
  - Header metadata embedded: `Project-Id-Version: sudoers 1.9.18b1`, `Language: ro`, UTF-8, and `Plural-Forms: nplurals=4; ...`.
- **Dependencies**:
  - Generated from `ro.po` via `msgfmt` (or equivalent gettext build step).
  - Loaded through gettext/libintl according to process locale (`LANG/LC_MESSAGES`).
- **Integration role**:
  - Supplies Romanian UI/error/help text across sudoers plugin tools (`sudo`, `visudo`, `cvtsudoers`, `sudoreplay`, log server/client paths).
- **Risks**:
  - Binary artifact should not be hand-edited; drift risk if `ro.po` changes but `.mo` is not rebuilt.
  - Any format-string mismatch inside catalog (e.g., `%s`, `%d`) can surface as runtime formatting issues.
- **Study notes**:
  - Treat this file as build output; review translation quality in `ro.po`, then regenerate.

---

### FILE: `sources/base-system/sudo/plugins/sudoers/po/ro.po`

- **Purpose**: Source Romanian translation catalog for sudoers plugin messages (human-editable localization source).
- **Important symbols/config**:
  - Header config: UTF-8, `Plural-Forms` with 4 Romanian plural branches, translator/revision metadata.
  - Strong source mapping via `#:` references to parser, policy, logging, LDAP/TLS, I/O log, `visudo`, `sudoreplay`, etc.
  - Includes pluralized entries (`msgid_plural` + `msgstr[0..3]`) and many `c-format` strings.
- **Dependencies**:
  - Consumed by gettext toolchain (`msgfmt`, `msgmerge`, `msgattrib`) and sudo build i18n flow.
  - Coupled to upstream sudo source strings; updates required when upstream `msgid`s change.
- **Integration role**:
  - Central Romanian locale text source for sudoers ecosystem, then compiled into `ro.mo` for runtime.
- **Risks**:
  - **Placeholder consistency risk**: translated format specifiers must exactly match msgid (several entries are sensitive).
  - **Observed quality issues**: mixed-language strings (e.g., one help block still starts with `Options:`), typos (`closeform` vs `closefrom`), and at least one suspicious `%s` insertion where msgid appears not to require it.
  - Translator commentary is extensive and sometimes informal; acceptable for source notes but can hinder strict maintenance workflows.
- **Study notes**:
  - Run strict checks (`msgfmt --check-format --check`) before release.
  - Prioritize audit of `c-format` entries and pluralized messages.
  - Keep `ro.po` as source of truth; regenerate `ro.mo` after any edit.

