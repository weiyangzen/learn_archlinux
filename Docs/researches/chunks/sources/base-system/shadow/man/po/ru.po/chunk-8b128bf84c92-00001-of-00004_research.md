## `sources/base-system/shadow/man/po/ru.po` (chunk `0-262144`) Research Notes

### Purpose
This chunk is the beginning of a GNU gettext `.po` localization file for Russian man pages in `shadow-utils`.  
It maps English manpage source strings (`msgid`) to Russian translations (`msgstr`) for many commands (`chage`, `chfn`, `chpasswd`, `groupadd`, `grpck`, `lastlog`, `limits`, etc.).

### Important symbols/configuration
- File header metadata:
  - `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: ru`
  - `Plural-Forms: nplurals=3; ...` (Russian plural rules)
- Core PO constructs:
  - `msgid` / `msgstr`
  - translator flags like `#, fuzzy`
- XML extraction traces:
  - comments like `#. (itstool) path: ...`
  - source refs like `#: chage.1.xml.out:...`
- Inline placeholder tokens in newer strings:
  - `<_:command-1/>`, `<_:option-1/>`, etc. (must stay structurally consistent with source)
- Content includes many config/file names and policy keys documented for users:
  - `/etc/login.defs`, `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`, `/var/log/faillog`, `/var/log/lastlog`
  - keys/options such as `ENCRYPT_METHOD`, `MD5_CRYPT_ENAB`, `YESCRYPT_COST_FACTOR`, `SHA_CRYPT_*`, `USERGROUPS_ENAB`

### Dependencies
- Depends on gettext PO toolchain (`msgfmt`, merge/update flow) and `itstool`/DocBook extraction pipeline.
- Depends on upstream man XML outputs (`*.xml.out`) as referenced in comments.
- Runtime dependency is indirect: localized manpage display on systems with Russian locale and installed translated docs.

### Integration role
- Acts as documentation-localization data, not executable logic.
- Feeds manpage build/install pipeline for the `shadow` package in this repo tree.
- Keeps Russian docs aligned with upstream option/behavior changes in account/group/password tooling.

### Risks
- Staleness risk: header shows old `PO-Revision-Date` (2013) while strings include much newer content/options.
- Quality risk from many `fuzzy` entries and empty `msgstr` values (likely partial/outdated translation coverage).
- Structural risk: placeholder-style XML tokens (`<_:.../>`) can break rendering/meaning if mistranslated or reordered incorrectly.
- Security-doc risk: mistranslations in password/account policy sections can cause operator misconfiguration.

### Study notes
- Prioritize audit of `fuzzy` + empty translations first.
- Verify placeholder integrity (`msgid` token set vs `msgstr` token set).
- Focus validation on security-sensitive sections: password hashing methods, PAM behavior, account expiry, group management, and lockout semantics.
- Because this is chunk `1/4`, full-file conclusions (coverage stats, consistency) require remaining chunks.
