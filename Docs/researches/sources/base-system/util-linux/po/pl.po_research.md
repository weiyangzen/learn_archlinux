# Research: sources/base-system/util-linux/po/pl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po/pl.po`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po/pl.po/chunk-3d90984735cd-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po/pl.po/chunk-3d90984735cd-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po/pl.po/chunk-3d90984735cd-00003-of-00004_research.md` |
| 4 | 786432-851454 | `Docs/researches/chunks/sources/base-system/util-linux/po/pl.po/chunk-3d90984735cd-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3d90984735cd-00001-of-00004`

### `sources/base-system/util-linux/po/pl.po` (CHUNK `chunk-3d90984735cd-00001-of-00004`)

**Purpose**
- Polish gettext catalog for `util-linux` user-facing messages.
- Maps English `msgid` strings to Polish `msgstr` across many binaries/libs (notably `disk-utils`, `libfdisk`, `libmount`, `login-utils`, `sys-utils`, etc.).
- This chunk is an early/large partial view (bytes `0-262144`), heavily focused on storage/partitioning/fs tooling text.

**Important symbols / configuration**
- Standard PO header metadata present:
  - `Project-Id-Version: util-linux 2.41.2-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2025-09-17`
  - `Language: pl`
- Plural rule is explicitly defined and critical:
  - `Plural-Forms: nplurals=3; plural=...`
- Uses gettext flags and markers:
  - `#, c-format` for printf-style placeholders.
  - `#, fuzzy` for potentially outdated translations needing review.
- Source references (`#: path:line`) tie each string to exact C source locations.

**Dependencies**
- Depends on GNU gettext PO workflow (extraction, merge, compile to MO).
- Coupled to upstream source string stability; msgid changes in C files can invalidate translations or mark them fuzzy.
- Runtime dependency is locale selection (`pl`) in util-linux programs.

**Integration role**
- Provides localized CLI UX for critical low-level operations (partition edits, fs checks, mount/unmount, swap setup, disklabel management).
- Affects warnings, confirmations, destructive-action prompts, and help/usage output.
- Cross-cuts many executables/libraries, so consistency here directly impacts operator safety and supportability.

**Risks observed in this chunk**
- Multiple `fuzzy` entries indicate potential drift from current upstream wording.
- Some entries appear untranslated (`msgstr ""`) in this slice (e.g., selected newer strings), which can cause mixed-language output.
- High placeholder density (`%s`, `%ju`, `%<PRIu64>`, etc.) means format mismatch risk if edits are careless.
- Safety-critical prompts are present (wipe/discard/write partition table); wording quality directly affects user error rates.
- Terminology consistency risk across many modules (partition labels/types, disk geometry, mount errors).

**Study notes**
- Prioritize review of:
  - `fuzzy` entries,
  - empty `msgstr` entries,
  - destructive-action prompts and confirmation texts.
- Validate placeholder parity (`msgid` vs `msgstr`) and plural forms with `msgfmt --check`.
- Because this is chunk `1/4`, defer final completeness judgments until remaining chunks are reviewed (especially for repeated terms and consistency).

### Chunk 2: `chunk-3d90984735cd-00002-of-00004`

## `sources/base-system/util-linux/po/pl.po` (chunk 2/4)

**Purpose**
- Polish gettext catalog for `util-linux` CLI tools.
- This chunk is dominated by user-facing help text, errors, and status messages for `login-utils`, `misc-utils`, `schedutils`, and `sys-utils`.

**Important Symbols / Configuration**
- `msgid` / `msgstr`: source English string to Polish translation mapping.
- Flags seen here:
- `c-format`: string includes printf-style placeholders (`%s`, `%d`, `%ju`, etc.); translation must preserve format semantics.
- `fuzzy`: translation is tentative/outdated after upstream msgid changes.
- Plural forms via `msgid_plural` + `msgstr[0..2]` are present and critical for Polish grammar.
- Some entries have empty `msgstr ""` in this chunk (untranslated text remains).

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime `libintl` usage in util-linux binaries.
- Locale activation via environment (`LANG`/`LC_MESSAGES=pl_*`).
- Tight coupling to source files referenced in comments (e.g., `login-utils/*.c`, `misc-utils/*.c`, `schedutils/*.c`, `sys-utils/*.c`).

**Integration Role**
- Provides localized UX for many core system commands (`login`, `chsh`, `lsblk`, `findmnt`, `dmesg`, `taskset`, etc.).
- Impacts CLI help output, diagnostics, security/permission warnings, and operational messages.
- Supports newer options in this range (e.g., JSON modes, hyperlink options, pidfd/namespace-related messages), indicating active upstream feature churn.

**Risks**
- `fuzzy` entries can be semantically stale (especially for security/authentication and destructive-operation warnings).
- Placeholder mismatch risk in `c-format` strings can cause runtime format errors or incorrect output.
- Terminology inconsistency across modules may confuse operators.
- Untranslated entries lead to mixed-language output.
- Newline/spacing-sensitive help text changes can affect script parsing and docs/tests that compare output.

**Study Notes**
- Prioritize review of `fuzzy` + `c-format` entries first.
- Validate placeholder parity (`msgid` vs `msgstr`) and plural correctness.
- Focus QA on high-impact commands in this chunk: auth/session tools (`login`, `su*`, `sulogin`), storage/destructive tools (`wipefs`, `blkdiscard`), and scripting-facing help text.
- Because this is chunk 2/4, final consistency checks should wait until whole-file pass (style, terminology, untranslated leftovers).

### Chunk 3: `chunk-3d90984735cd-00003-of-00004`

## `sources/base-system/util-linux/po/pl.po` (CHUNK `chunk-3d90984735cd-00003-of-00004`)

### Purpose
This chunk is part of the Polish gettext catalog for `util-linux`, mapping English UI/help/error strings (`msgid`) to Polish translations (`msgstr`) for many `sys-utils` and `term-utils` programs.

### Important symbols / configuration patterns
- `#: path:line` references link each message to source locations (e.g., `sys-utils/dmesg.c`).
- `msgid` / `msgstr` pairs provide runtime localization text.
- `#, c-format` marks format-string safety requirements (`%s`, `%d`, `PRId64`, etc.).
- `msgid_plural` + `msgstr[0..2]` implements Polish plural forms.
- `#, fuzzy` flags uncertain/outdated translations after upstream string changes.
- Empty `msgstr ""` entries indicate untranslated strings still pending.

### Functional coverage seen in this chunk
- Logging/kernel tools: `dmesg`, `irqtop`, `lsirq`, `readprofile`.
- Storage/fs tools: `eject`, `fallocate`, `fstrim`, `mount`, `umount`, `mountpoint`, `losetup`, `swap{on,off}`, `zramctl`, `switch_root`.
- Namespace/process/privilege tools: `nsenter`, `unshare`, `setpriv`, `setarch`, `setpgid`, `setsid`, `prlimit`, `renice`.
- IPC tooling: `ipcmk`, `ipcrm`, `ipcs`, `lsipc`, `ipcutils`.
- Time/RTC/watchdog: `hwclock*`, `rtcwake`, `wdctl`.
- Terminal/login: `agetty`, `mesg`, `ldattach`, `tunelp`.

### Dependencies and integration role
- Depends on GNU gettext PO workflow (`xgettext`/`msgmerge`/`msgfmt`) and util-linux build/install locale handling.
- Integrates with all translated binaries at runtime when `LANG/LC_MESSAGES=pl_*`.
- Acts as user-facing compatibility layer for CLI UX, diagnostics, and `--help` output in Polish.

### Risks / quality concerns in this chunk
- Multiple `fuzzy` entries and some empty translations can produce stale/inaccurate Polish help.
- Option text drift risk: if flags changed in C sources, outdated translations may misdescribe behavior.
- Format-string mismatch risk in `c-format` entries (high impact if placeholders diverge).
- Some visible wording/grammar inconsistencies suggest mixed translation age/quality across tools.

### Study notes
- This chunk is translation-heavy but also a good change detector: new options/features appear first as new `msgid`s (e.g., newer namespace/annotate/output options).
- For auditing, prioritize:
  1. `fuzzy` entries,
  2. empty `msgstr`,
  3. `c-format` messages with complex specifiers,
  4. command help blocks where option semantics changed upstream.

### Chunk 4: `chunk-3d90984735cd-00004-of-00004`

### CHUNK: `sources/base-system/util-linux/po/pl.po` (bytes `786432-851454`, chunk `4/4`)

**Purpose**
- Polish (`pl`) GNU gettext catalog for `util-linux` user-facing strings.
- This tail section mostly localizes `term-utils/*` and `text-utils/*` programs (`script`, `scriptlive`, `scriptreplay`, `setterm`, `wall`, `write`, `bits`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`, etc.).

**Important symbols / configuration**
- Standard PO structure: `msgid` (source), `msgstr` (Polish translation), source refs like `#: term-utils/script.c:...`.
- Flags used:
- `#, c-format` indicates format placeholders must match exactly.
- `#, fuzzy` marks uncertain/outdated translations needing review.
- `#~` marks obsolete/deprecated entries retained by gettext tooling.
- Plural handling appears via `msgid_plural` + `msgstr[0..2]` (important for Polish plural rules).

**Dependencies**
- Depends on gettext/libintl runtime loading of locale catalogs.
- Tied to exact source strings in util-linux C files; any `msgid` change in code invalidates prior translations.
- Format safety depends on C `printf`-style compatibility (`%s`, `%d`, `%zu`, `%<PRIu64>`, etc.).

**Integration role**
- Provides localized CLI help, warnings, and errors for many core tools.
- Directly impacts UX, troubleshooting clarity, and script/operator understanding on Polish locales.
- Covers both normal help text and interactive pager prompts (`more`, `pg`) and terminal/session tools (`script*`, `setterm`).

**Risks observed in this chunk**
- At least one untranslated entry remains empty:  
  `msgid "option --command and a command after '--' cannot be combined"` -> `msgstr ""`.
- Multiple `fuzzy` entries indicate potential drift from updated upstream semantics/options.
- Placeholder-sensitive strings are high risk if translator changes specifiers or ordering incorrectly.
- Apparent translation inconsistencies/typos worth audit:
- `rev` option line shows `-0` in `msgid` but translated as `-o`.
- `setterm` “unknown terminal type” translated as “unknown signal type” (`nieznany typ sygnału`) looks semantically wrong.
- Old `#~` entries can confuse maintenance if reused accidentally instead of active entries.

**Study notes**
- Prioritize a QA pass on all `fuzzy` + empty `msgstr` entries.
- Run `msgfmt --check-format` (or equivalent CI step) to catch format-string mismatches.
- Diff against upstream `util-linux` POT to ensure option/help text changes are reflected accurately.
- Review interactive/help-heavy tools first (`script*`, `column`, `more`, `pg`) since mistranslations there have highest operator impact.
