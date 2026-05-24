### [sources/base-system/util-linux/po/zh_TW.po](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/po/zh_TW.po) (chunk `262144-524288`)

- **Purpose**: Traditional Chinese (`zh_TW`) gettext catalog for util-linux CLI text, especially help text, diagnostics, and status output across many tools (`login-utils`, `lsfd`, `findmnt`, `lsblk`, `dmesg`, `hwclock`, `ipc*`, `schedutils`, etc.).
- **Important symbols/configuration**: Uses standard PO structures (`msgid`, `msgstr`, `msgid_plural`, `msgstr[0]`), source mapping comments (`#:`), translator state flags (`#, fuzzy`), and format-safety markers (`c-format`). This chunk has many `fuzzy` or empty `msgstr`, indicating incomplete or stale localization.
- **Dependencies**: Tied to source strings extracted from C files in util-linux; runtime depends on gettext/libintl locale loading. Format tokens (`%s`, `%d`, `%<PRId64>`, `%ju`, etc.) must stay compatible with upstream C format expectations.
- **Integration role**: Central i18n layer for Traditional Chinese CLI UX; affects command help/usage and operational errors. Broad cross-subsystem coverage means one PO file quality issue can impact many binaries.
- **Risks**:  
  - Placeholder/order mismatches can cause malformed output or runtime formatting issues.  
  - `fuzzy` translations may be semantically wrong for newer options/behaviors.  
  - Empty `msgstr` entries fall back to English, creating mixed-language UX.  
  - Safety-relevant warnings (destructive ops like `blkdiscard`, `wipefs`, `fstrim`) may be mistranslated or unclear.
- **Study notes**: Prioritize review of `fuzzy` and blank entries for high-impact tools and destructive commands; verify plural handling and all `c-format` placeholders against referenced source lines before accepting translation updates.
