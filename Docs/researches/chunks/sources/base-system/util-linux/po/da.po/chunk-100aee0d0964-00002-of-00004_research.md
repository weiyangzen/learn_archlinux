## CHUNK Notes: [sources/base-system/util-linux/po/da.po](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/po/da.po) (bytes 262144–524288)

**Purpose**
- This chunk is Danish (`da`) gettext localization data for `util-linux` user-facing CLI messages.
- It maps English `msgid` strings from many binaries (login/session tools, block/storage tools, sched tools, misc utilities) to Danish `msgstr`.

**Important symbols/configuration**
- Standard PO constructs are heavily used: `msgid`, `msgstr`, source refs (`#:`), `#, c-format`, `msgid_plural`/`msgstr[0|1]`, and many `#, fuzzy` markers.
- `c-format` entries are critical because placeholder compatibility must be exact (`%s`, `%d`, `%ju`, `PRI*` macros, newline behavior).
- Multiple new/expanded CLI surfaces appear in this slice (e.g., JSON output flags, new options in `lsfd`, `findmnt`, `lsblk`, `uuid*`, `kill`, `hardlink`, `copyfilerange`, `enosys`, `waitpid`, sched tooling).

**Dependencies**
- Runtime depends on gettext/libintl locale loading and compiled MO catalogs.
- Build/release flow depends on PO tooling (`msgfmt`, `xgettext`, merge/update workflows) and source-string stability in `util-linux`.

**Integration role**
- This file is a cross-cutting UX layer: it does not change behavior, but it controls operator-facing text for many commands.
- It integrates with option help, warnings, errors, and diagnostics across modules (`login-utils`, `misc-utils`, `schedutils`, `sys-utils`, `lsfd-cmd`).

**Risks observed in this chunk**
- Many `fuzzy` translations indicate pending review and possible stale/inexact wording.
- Some `msgstr` are empty or clearly lagging newer `msgid` text, which can ship untranslated English or misleading Danish.
- Placeholder drift risk is non-trivial in changed messages (type/width updates like `%lu` vs `%u`, added parameters, changed sentence structure).
- Security/operations wording (auth failures, destructive ops, privilege limits) needs high-precision translation to avoid admin mistakes.

**Study notes**
- This slice shows active upstream feature churn; translation maintenance cost is high because new options/messages span many subsystems.
- Priority review areas: all `fuzzy` entries, all `c-format` entries, and messages tied to destructive actions (`wipefs`, `blkdiscard`, auth/session tools).
- Useful follow-up pass: run PO format checks and compile checks, then targeted linguistic QA for login/security and storage-destructive command paths.
