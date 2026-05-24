## `sources/base-system/util-linux/po/it.po` (chunk `b9419ea7e977-00004-of-00004`)

**Purpose**
- Italian gettext catalog content for `util-linux` user-facing CLI text.
- This tail chunk is dominated by `#~` obsolete entries and many `#, fuzzy` markers, so it mostly preserves historical translations rather than active strings.

**Important symbols / configuration**
- `msgid` / `msgstr`: source English string to Italian translation mapping.
- `#~`: obsolete translation unit (typically removed from active catalog output).
- `#, fuzzy`: translation uncertain/outdated; requires translator review.
- Heavy use of printf-style placeholders (`%s`, `%d`, `%llu`, `%m`, etc.) and escaped newlines that must stay format-compatible.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale resolution.
- util-linux command set (e.g., `mount`, `umount`, `fdisk`, `sfdisk`, `hwclock`, `login`, `shutdown`) that emits these messages.
- C library formatting behavior for placeholder rendering in translated strings.

**Integration role**
- Provides localized diagnostics/help text for many util-linux binaries in Italian environments.
- Even though this chunk is mostly obsolete/fuzzy material, it is part of translator workflow/history and affects maintenance/merging with upstream POT updates.

**Risks**
- Placeholder mismatches in translations can cause runtime format errors or broken output.
- Stale/obsolete messages can mislead maintainers during grep-based audits if not filtered.
- Inconsistent or old terminology across critical admin commands may reduce operator clarity in failure scenarios.
- Visible typos in historical strings indicate quality drift and potential carryover during merges.

**Study notes**
- Treat this chunk as archival-heavy, not a clean view of currently shipped messages.
- When validating quality, focus on non-obsolete entries and run format checks (`msgfmt --check-format`).
- For cleanup-oriented research, compare against current POT and consider obsolete pruning (`msgattrib --no-obsolete`) in dedicated maintenance workflows.
