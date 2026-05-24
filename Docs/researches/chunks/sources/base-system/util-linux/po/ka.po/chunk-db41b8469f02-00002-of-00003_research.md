## CHUNK Notes — `sources/base-system/util-linux/po/ka.po` (bytes 262144–524288)

**Scope and purpose**
- This chunk is a mid-section of the Georgian (`ka`) gettext catalog for util-linux CLI tools.
- It maps English UI/help/error strings (`msgid`) from many binaries (e.g., `findmnt`, `lsblk`, `kill`, `mount`, `hwclock`, `ipcs`, `nsenter`) to Georgian `msgstr` values.

**Important symbols / localization mechanics**
- Source anchors: `#: path/to/file.c:<line>` tie each message to originating code.
- Format-sensitive flags: `#, c-format` indicates printf-style placeholders must be preserved exactly.
- Translation state flags: `#, fuzzy` marks uncertain/outdated translations needing review.
- Plural handling appears via `msgid_plural` + `msgstr[0]`, `msgstr[1]` (plural rule definition likely in file header, not in this chunk).
- Many entries are still untranslated (`msgstr ""`) in this range.

**Dependencies and coupling**
- Runtime depends on gettext/libintl locale loading (`.po` -> compiled `.mo`).
- Strong coupling to util-linux option parsing and kernel-facing tools; strings reference kernel/syscall features (seccomp, namespaces, ioctls, sched policies, block/IPC controls).
- Specifier-heavy strings (`%s`, `%d`, `%<PRId64>`, `%ju`, escaped newlines) depend on strict placeholder integrity.

**Integration role**
- Provides localized UX for `--help`, warnings, and errors across misc/sched/sys utilities.
- Acts as a cross-cutting i18n layer: no logic changes, but directly affects operator usability and diagnostics quality in Georgian locales.

**Risks**
- Placeholder mismatch or dropped specifiers can cause runtime formatting errors or misleading output.
- `fuzzy` and empty translations cause mixed-language UX and potential ambiguity in operational tooling.
- Multi-line help text and option alignment are fragile if newline/spacing escapes are altered.
- Terminology consistency risk across related tools (`mount/findmnt/lsblk`, `ipcs/lsipc/ipcrm`) due to distributed entries.

**Study notes**
- Prioritize QA on high-impact/admin commands visible in this chunk: `mount`, `findmnt`, `lsblk`, `dmesg`, `nsenter`, `ipcs`, `hwclock`, `fstrim`, `losetup`.
- Audit all `c-format` + plural entries first, then clear `fuzzy` markers.
- Since this is chunk `00002/00003`, final completeness and plural-rule correctness need confirmation against the file header and remaining chunks.
