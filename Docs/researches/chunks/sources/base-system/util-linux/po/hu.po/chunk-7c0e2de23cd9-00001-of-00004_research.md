## `sources/base-system/util-linux/po/hu.po` (CHUNK `chunk-7c0e2de23cd9-00001-of-00004`)

### Purpose
Hungarian gettext catalog (`hu.po`) for `util-linux`.  
This chunk maps English `msgid` UI/CLI strings to Hungarian `msgstr` across many tools (`fdisk`, `cfdisk`, `sfdisk`, `mkswap`, `mkfs.*`, `mount`/`umount`, `login-utils`, etc.).

### Important symbols / configuration
- PO header metadata:
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2010-07-02` (very old vs template date)
  - `Language: hu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Core PO mechanics visible:
  - `msgid` / `msgstr`
  - `#, c-format` for printf-style placeholders
  - `#, fuzzy` marks uncertain/stale translations
  - source references like `#: disk-utils/fdisk.c:...`
- Pluralized entries exist (`msgid` + `msgid_plural` + `msgstr[0/1]`), critical for grammatical correctness and count-dependent output.

### Dependencies
- Build/runtime i18n stack: gettext tooling (`xgettext`/`msgmerge`/`msgfmt`) and runtime locale loading (libintl/gettext behavior).
- Tight coupling to source format strings in many C files; specifiers like `%s`, `%ju`, `%<PRIu64>`, `%zu`, etc. must stay compatible in translation.

### Integration role
This file is a cross-cutting UX layer for util-linux commands.  
At runtime, Hungarian users see these messages in interactive/destructive workflows (partitioning, filesystem checks, swap setup, mount/login), so translation quality directly affects operator decisions.

### Risks observed in this chunk
- **Staleness risk:** revision date is far older than template date; many new strings appear untranslated (`msgstr ""`) or fuzzy.
- **Safety/clarity risk:** fuzzy/legacy wording on disk-management prompts can mislead in high-impact operations.
- **Format-string risk:** any placeholder mismatch in translated `c-format` messages can break output or cause runtime formatting issues.
- **Prompt semantics risk:** yes/no and interactive prompts must remain consistent with parser expectations and user intent.

### Study notes for continuation
- Audit remaining chunks for:
  - untranslated/fuzzy density by subsystem (`fdisk/sfdisk/mount/login`)
  - placeholder parity (`msgid` vs `msgstr`) including `PRI*` macros
  - plural-form correctness and completeness
  - critical confirmation prompts (“write to disk”, “remove signature”, destructive warnings)
- Prioritize high-risk command families first (partitioning, swap, mount).
