## Chunk Notes: `sources/virtualization-containers/libvirt/po/mk.po` (bytes 262144-524288)

- **Purpose:** This chunk is a Macedonian (`mk`) gettext catalog segment for libvirt/virsh messages. It localizes user-facing diagnostics, command help text, and status output across many subsystems.
- **What’s in this segment:** It heavily covers `Missing...`, `No...`, `Unable to...`, `Unknown...`, `Unsupported...`, and `cannot...` error families, plus virsh action text (`Start`, `Stop`, `Save`, `Snapshot`, `Network`, `Pool`, `Secret`, etc.).
- **Important symbols/config markers:**
- `msgid` = source English string; `msgstr` = Macedonian translation.
- `#, c-format` and `#, sh-format` indicate printf/shell-style placeholders must be preserved exactly.
- Positional placeholders like `%1$s`, `%2$d`, `%1$llu` are common and order-sensitive for translation.
- `#, fuzzy` marks uncertain/outdated translations that need reviewer confirmation.
- Many `msgstr ""` entries show untranslated strings in this range.
- **Dependencies/tooling:** Standard gettext pipeline (`xgettext`/`msgmerge`/`msgfmt`) and libvirt runtime i18n loading. Correct format checking depends on gettext format validation.
- **Integration role:** This file is not business logic; it is the localization layer for libvirt core, drivers (QEMU/Xen/bhyve/VZ/VBox), networking/storage/migration/auth/security paths, and CLI UX. It directly affects operator-facing clarity and troubleshooting quality.
- **Risks in this chunk:**
- Placeholder mismatches in translated `c-format`/`sh-format` entries can break formatting or produce runtime i18n errors.
- High volume of empty/fuzzy translations means mixed-language output and weaker usability.
- Security/authorization/TLS/polkit messages are numerous; mistranslation could mislead operators during incident response.
- Long multiline help strings are easy to break during edits.
- **Study notes:**
- Prioritize QA on `fuzzy` and empty `msgstr` entries in high-impact categories: migration, storage, network, auth/TLS, domain lifecycle.
- Run `msgfmt --check-format` as a mandatory validation step for this segment.
- Cross-review repeated patterns (`Unable to ...`, `cannot ...`) for consistent terminology across subsystems.

