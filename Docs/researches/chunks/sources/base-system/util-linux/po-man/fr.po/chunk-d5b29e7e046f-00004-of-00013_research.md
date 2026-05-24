## `sources/base-system/util-linux/po-man/fr.po` (chunk `d5b29e7e046f-00004-of-00013`)

**Purpose**  
French gettext catalog for util-linux manpages. This chunk is a mid-file slice containing `msgid`/`msgstr` pairs for many manpages under `misc-utils`, `schedutils`, and `sys-utils`.

**Important symbols / configuration patterns**  
- `msgid` / `msgstr`: source English string and French translation.  
- `#, fuzzy`: translation marked uncertain/stale and needing review.  
- `#, no-wrap`: preserve line wrapping exactly (important for manpage formatting).  
- `#:` references to upstream AsciiDoc sources (e.g., `../misc-utils/logger.1.adoc`).  
- Placeholder/text conventions that must stay intact: option flags (`*-x*`), metavars (`_name_`), literals (`*SCHED_*`), escapes (`\\x<code>`), and inline links.

**Dependencies**  
- Gettext/PO processing for localization workflows.  
- Upstream manpage AsciiDoc sources referenced in comments.  
- Build/docs pipeline that converts localized strings into rendered manpages.

**Integration role**  
Acts as the French localization layer for util-linux manual content. Changes in upstream `.adoc` option sets and semantics surface here as new/changed `msgid`s and fuzzy/empty `msgstr`s.

**Risks observed in this chunk**  
- Many `msgstr ""` untranslated entries and many `fuzzy` entries: likely partial coverage and potential user-facing English fallback.  
- High churn areas (`lsblk`, `logger`, scheduler tools like `chrt`/`taskset`/`uclampset`) increase mismatch risk between translated text and current behavior.  
- Formatting-sensitive strings (examples, option syntax, escaped sequences) can break rendering or meaning if altered incorrectly.  
- Safety-critical wording exists (`wipefs`, `blkdiscard`, destructive operations); stale translation can cause operational mistakes.

**Study notes**  
- Prioritize review of fuzzy/empty entries for operational commands first (`wipefs`, `blkdiscard`, `chmem`, `taskset`, `chrt`, `uuid*`).  
- Verify new/modern options reflected in this slice (e.g., `lsblk --filter/--ct*`, `chrt` `SCHED_EXT`, `uuidgen` v6/v7 options, `logger --journald`).  
- Keep terminology consistent across related tools (`PID`, affinity, scheduling policy/class, zone/discard semantics).
