## `sources/base-system/shadow/man/po/sv.po` (chunk `ee0d58394ce6` 2/2)

- **Purpose**
  - Swedish gettext catalog for Shadow manpages, covering account/auth tooling docs (`shadow(5)`, `su(1)`, `suauth(5)`, `useradd(8)`, `userdel(8)`, `usermod(8)`, `vipw/vigr(8)`, etc.).
  - Stores source English strings (`msgid`) and Swedish translations (`msgstr`) used when rendering localized man documentation.

- **Important symbols/config**
  - `msgid` / `msgstr`: translation key/value pairs.
  - `#, fuzzy`: translation marked uncertain/outdated; needs review.
  - Many empty `msgstr ""`: untranslated entries in this segment.
  - `#~`: obsolete/removed historical translation entries retained for reference.
  - XML placeholder tokens like `<_:option-1/>`, `<_:filename-1/>`: structured markup placeholders that must be preserved exactly.
  - `#:` refs like `useradd.8.xml.out:...`: link each string to generated manpage XML output location.

- **Dependencies**
  - Depends on Shadow manpage XML sources (`*.xml.out`) and gettext/PO tooling.
  - Depends on `itstool`-style XML extraction conventions (seen in `(itstool) path:` comments).
  - Indirectly tied to manpage build/packaging pipeline that consumes PO catalogs.

- **Integration role**
  - Localization layer between Shadow upstream docs and Swedish end-user man output.
  - Central for translating security/account-management behavior text; affects operator understanding of `su`, password aging, account lifecycle, UID/GID/subuid/subgid, SELinux flags, and hook directories (`/etc/shadow-maint/*`).

- **Risks**
  - High volume of `fuzzy` and empty translations can cause mixed-language or stale documentation.
  - Placeholder corruption risk (`<_:.../>` tokens) can break formatting or semantic mapping in rendered docs.
  - Security-sensitive wording drift (auth/account expiration semantics) may mislead admins.
  - Obsolete `#~` entries indicate churn; easy to accidentally revive outdated option text.

- **Study notes**
  - Prioritize review of `su`, `useradd`, `usermod`, `userdel`, and `shadow(5)` sections due to operational/security impact.
  - Validate placeholder fidelity and PO syntax with strict gettext checks before build.
  - Track semantic consistency for option pairs (`--login`, `--preserve-environment`, `--selinux-*`, subid/subgid flags) across related manpages.
  - Treat this chunk as documentation content only; no executable logic, but high impact on correctness of system administration guidance.
