### `sources/base-system/util-linux/po/id.po` (chunk `a7aa9a4de73d-00004-of-00004`)

**Purpose**
- Indonesian (`id`) gettext catalog content for `util-linux`, focused on user-facing CLI text: errors, warnings, usage/help, and interactive prompts.
- This chunk is heavily dominated by **obsolete entries** (`#~`) and many **fuzzy translations** (`#, fuzzy`), indicating historical strings kept from older templates.

**Important symbols / configuration**
- `msgid` / `msgstr`: source English text to Indonesian translation mapping.
- `#~`: obsolete/deprecated translation units retained in PO history.
- `#, fuzzy`: translation flagged as uncertain/outdated and needing review.
- Extensive C-style format placeholders (`%s`, `%d`, `%llu`, `%m`, `%<PRIu64>`, etc.) and command option blocks; these must stay placeholder-compatible with source strings.

**Dependencies**
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and runtime locale resolution (`LC_MESSAGES`).
- Tight coupling to many util-linux tools’ message catalogs (e.g., `fdisk/sfdisk/cfdisk`, `mount/umount`, `hwclock`, `swapon/swapoff`, `flock`, `ionice`, `chrt`, etc.).
- Depends on exact formatting expected by underlying C code paths.

**Integration role**
- Provides Indonesian localization across a broad set of util-linux binaries.
- Serves both operational output and safety-critical prompts/warnings (partitioning, mounting, shutdown/login flows).

**Risks**
- High stale-content risk: many obsolete/fuzzy units imply potential drift from current source behavior/options.
- Placeholder mismatch risk can cause broken output or runtime formatting issues.
- Semantic drift in critical warnings (disk/partition/mount operations) can mislead users.
- Legacy terminology (DOS/CHS/LILO-era messaging) may confuse modern users if reactivated.

**Study notes**
- Prioritize non-obsolete, non-fuzzy entries for active quality assessment.
- Run strict format-specifier validation during PO QA.
- Compare against current POT to identify dead vs. live strings before cleanup.
- Treat this chunk as historical + maintenance-heavy rather than feature-defining logic.
