# Research: sources/base-system/sudo/plugins/sudoers/po/de.po

Source group: `group-008335-687bf25331db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/sudo/plugins/sudoers/po/de.po](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/plugins/sudoers/po/de.po)

- **Purpose**
  - German gettext catalog for `sudoers` and related components (`plugins/sudoers`, `logsrvd`, `lib/eventlog`, `lib/iolog`, lexer/parser files).
  - Localizes user-facing prompts, errors, audit/logging text, CLI help, and policy diagnostics.

- **Important symbols/configuration**
  - PO header shows active/up-to-date metadata: `Project-Id-Version: sudoers 1.9.18b1`, `POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-10-08`.
  - Locale config: `Language: de`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Heavy use of format placeholders (`%s`, `%d`, `%u`, `%zu`, `%m`, `%p`, `%h`) and plural entries (`msgid_plural`).

- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
  - Tight coupling to source `msgid` stability across many C modules.

- **Integration role**
  - Runtime i18n layer for security-critical workflows: authentication prompts, sudo policy denials, visudo/cvtsudoers/sudoreplay UX, log server/TLS/network failure reporting.
  - Also covers admin-facing defaults descriptions (`def_data.c`), making config introspection translatable.

- **Risks**
  - Placeholder mismatch risk is high due to volume and many format strings.
  - Quality drift risk: some visible German strings contain typos/inconsistencies (for example wording/spelling around protocol/state messages), which can reduce operator clarity.
  - Because strings include security/audit failures, mistranslation can affect incident triage.

- **Study notes**
  - Treat as maintained catalog for current sudo branch features (intercept, log server, TLS, CHROOT deprecation).
  - Prioritize automated checks like `msgfmt --check-format` and targeted review of high-impact auth/logging strings.

---

## [sources/base-system/sudo/plugins/sudoers/po/el.mo](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/plugins/sudoers/po/el.mo)

- **Purpose**
  - Compiled Greek gettext binary catalog (`.mo`) for sudoers messages.
  - Not source-editable; intended for runtime loading by gettext.

- **Important symbols/configuration**
  - Embedded metadata indicates older translation base: `Project-Id-Version: sudoers-1.8.10b3`, `PO-Revision-Date: 2014-06-04`, `Language: el`.
  - Binary contains mapped English/Greek strings for visudo, sudoreplay, auth/logging/policy messages.

- **Dependencies**
  - Generated from a Greek `.po` via `msgfmt`; consumed by libc/gettext at runtime when locale is Greek.
  - Depends on exact `msgid` keys from the build’s source version.

- **Integration role**
  - Provides Greek localization for command help, policy denials, auth failures, and operational diagnostics.
  - Acts as deployable runtime artifact rather than authoring format.

- **Risks**
  - Version skew risk is significant: embedded version is far older than the German PO shown above, so newer sudo features/messages may be untranslated or inconsistent.
  - Binary-in-repo maintenance risk: hard to diff/review, easy to become stale, and may create reproducibility noise if regenerated with different tool versions.
  - Possible placeholder/translation issues are harder to audit directly in `.mo` form.

- **Study notes**
  - Prefer reviewing/updating the corresponding Greek `.po` source (not this compiled blob) and regenerating `.mo`.
  - For research, use `.mo` mainly to confirm runtime payload presence and metadata/version age, not translation quality in depth.

