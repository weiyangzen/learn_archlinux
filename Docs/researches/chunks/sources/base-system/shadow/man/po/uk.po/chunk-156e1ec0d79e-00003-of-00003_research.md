### `sources/base-system/shadow/man/po/uk.po` (chunk `156e1ec0d79e-00003-of-00003`)

**Purpose**
- Ukrainian localization catalog for `shadow` manpages/help text.
- This tail chunk is mostly **obsolete** entries (`#~`), preserving older translations and references for commands/options/config docs.

**Important symbols / configuration surfaced in this chunk**
- `login.defs`-related keys documented in translated text: `MOTD_FILE`, `NOLOGINS_FILE`, `PORTTIME_CHECKS_ENAB`, `QUOTAS_ENAB`, `TTYGROUP`, `TTYPERM`, `ULIMIT`, `HOME_MODE`, `OBSCURE_CHECKS_ENAB`, `PASS_*`, `SYSLOG_SU_ENAB`, `TCB_*`, `USERDEL_CMD`, `SUB_UID_*`, `SUB_GID_*`, etc.
- Many CLI option strings for `useradd/usermod/userdel/passwd/gpasswd/su/chage/...` (`-a`, `-d`, `-m`, `-M`, `-R`, `-Z`, etc.).
- Structured inline placeholders like `<_:option-1/>`, `<_:filename-1/>`, `<citerefentry>...` indicate DocBook/po4a-style markup-sensitive translations.

**Dependencies**
- GNU gettext PO workflow (`msgid`/`msgstr`, obsolete markers).
- Upstream `shadow` manpage XML/DocBook sources and tooling that injects placeholder tags.
- Linux account-management docs/manpages (`login.defs(5)`, `passwd(1|5)`, `useradd(8)`, etc.) as source text dependencies.

**Integration role**
- Feeds localized man/documentation output for Ukrainian users in the `shadow` package docs pipeline.
- Even obsolete entries can aid translator history/merge conflict resolution, but are not active runtime strings.

**Risks**
- Placeholder/tag mismatch can break doc rendering or produce malformed localized output.
- Stale obsolete strings may mislead maintainers during manual edits if mistaken for active entries.
- Visible quality issues exist in this chunk (example typo: `"Secure group account informatio."`) indicating potential translation drift.
- Security-sensitive docs (password policy, `su`, logging, UID/GID/subid ranges) risk semantic mistranslation if not reviewed carefully.

**Study notes**
- Treat `#~` entries as historical; confirm active strings elsewhere in non-obsolete sections before drawing conclusions.
- Prioritize validation of placeholder integrity and config-key consistency over prose polish.
- Cross-check high-impact policy text (`PASS_*`, `USERGROUPS_ENAB`, `SU_*`, `TCB_*`, `SUB_UID/GID_*`) against current upstream English sources.
