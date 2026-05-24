### [sources/base-system/shadow/man/po/ro.po](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/man/po/ro.po) (chunk `c0347f322fec-00002-of-00002`)

**Purpose**
- Romanian gettext catalog for `shadow` manpages, mapping DocBook-derived English `msgid` strings to Romanian `msgstr` text.
- This chunk covers substantial security/account-management docs (`passwd`, `pwck`, `pwconv`, `shadow(3|5)`, `su`, `suauth`, `useradd`, `userdel`, `usermod`, `vipw`, etc.).

**Important symbols/configuration patterns**
- Standard PO structure: source refs (`#: ...xml.out:line`), extraction metadata (`(itstool) path:`), `msgid`/`msgstr`, plus obsolete entries (`#~`).
- Heavy use of inline placeholders/tokens that must remain structurally intact: `<_:option-1/>`, `<_:filename-1/>`, `<_:replaceable-1/>`, `<_:command-1/>`.
- Content includes many admin-facing config keys/options (`ENV_PATH`, `ENV_SUPATH`, `CREATE_HOME`, `MAIL_DIR`, `SUB_UID_*`, `SUB_GID_*`, SELinux flags), so translation precision is operationally significant.

**Dependencies**
- Depends on upstream generated XML message sources (`*.xml.out`) and `itstool` extraction conventions.
- Consumed by gettext-enabled manpage build/install flow for localized documentation.

**Integration role**
- Feeds Romanian localized manpages for the `shadow` toolchain in distro/base-system docs.
- Acts as user/operator guidance layer; does not change runtime behavior directly, but affects correctness of human actions.

**Risks observed in this chunk**
- Clear translation quality defects that can mislead:
  - Semantic mismatch (example: `must` mapped to unrelated phrase).
  - Mixed untranslated English strings in Romanian output.
  - Apparent machine-translation artifact left in content (`Translated with DeepL.com (free version)`).
  - Example data drift (`oper`/`games` changed to `adrian`), which may reduce fidelity to upstream examples.
- Security-sensitive docs (`su`, password locking/expiry, account disable flows) are especially high-impact if mistranslated.
- Placeholder-rich strings are fragile; any token corruption would break rendering/substitution.

**Study notes**
- Prioritize QA on entries affecting authentication/account lifecycle semantics first (`passwd`, `su`, `useradd/usermod/userdel`, `shadow(5)`).
- Validate placeholder parity (`msgid` vs `msgstr`) and punctuation/markup preservation.
- Review obsolete (`#~`) entries separately; useful for history but should not leak into active output.
