## `sources/base-system/procps/po-man/ro.po` (chunk `b73486dabc17-00003-of-00003`)

**Purpose**
- Romanian localization entries (`msgid` → `msgstr`) for procps manpages, mainly `top(1)` advanced usage/config sections and libproc2 API docs (`procps(3)`, `procps_misc(3)`, `procps_pids(3)`).
- Provides user-facing translated operational guidance and API reference text.

**Important symbols / configuration captured in this chunk**
- PO mechanics: `#.`, `#: ../man/...`, `msgid`, `msgstr`, `#, no-wrap`, and many obsolete entries marked `#~`.
- `top(1)` behavior and config details:
  - Interactive keys (window/scroll/search/filter commands like `=`, `+`, `A`, `a/w`, `g`, `L`, `&`, `o/O`, `^O`, `C`).
  - RC/config file semantics (`W` write), user rc path migration (`$HOME/.config/procps/...rc`), system files (`/etc/topdefaultrc`, `/etc/toprc`).
  - `Inspect` entries format (`file|pipe`, tab-delimited fields, `%d` PID placeholder, `2>&1`, shell usage caveats).
  - Env var: `LIBPROC_HIDE_KERNEL`.
- libproc2 API docs:
  - Link flag `-lproc2`.
  - Core function families and symbols: `procps_*`, `procps_pids_*`, `procps_misc` functions, `fatal_proc_unmounted`, namespace enums, debug switch `-DXTRA_PROCPS_DEBUG`, `xtra-procps-debug.h`.

**Dependencies**
- Gettext/PO toolchain (format preservation required for `msgfmt` validation).
- Upstream man sources referenced by `#: ../man/...`.
- Build/runtime docs ecosystem for procps/libproc2.

**Integration role**
- Acts as a centralized locale catalog for multiple procps manpages in one file.
- Translation quality here directly affects packaged Romanian manpage usability and technical correctness.

**Risks**
- High placeholder/markup fragility: `%d`, escaped roff tokens (`\\[oq]`, `E<gt>`, `\\*(...)`), tab literals (`\\et`) must remain structurally correct.
- `#, no-wrap` blocks and command examples are easy to break during edits.
- Obsolete `#~` entries add noise and can confuse maintenance/review.
- Terminology drift/inconsistency across long sections (interactive command names, API terms) may reduce clarity.
- A few visible translation typos/inconsistencies suggest QA pass is needed.

**Study notes**
- This chunk is the tail of the file and spans multiple manuals, not just one topic.
- Key focus areas for future review: formatting fidelity first, then linguistic consistency, then pruning/handling obsolete entries per project policy.
