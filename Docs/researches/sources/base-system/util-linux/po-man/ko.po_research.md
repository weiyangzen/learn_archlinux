# Research: sources/base-system/util-linux/po-man/ko.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/util-linux/po-man/ko.po`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/ko.po/chunk-c35900ba42bf-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/ko.po/chunk-c35900ba42bf-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/ko.po/chunk-c35900ba42bf-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/ko.po/chunk-c35900ba42bf-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/ko.po/chunk-c35900ba42bf-00005-of-00006_research.md` |
| 6 | 1310720-1546234 | `Docs/researches/chunks/sources/base-system/util-linux/po-man/ko.po/chunk-c35900ba42bf-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c35900ba42bf-00001-of-00006`

## Source: `sources/base-system/util-linux/po-man/ko.po` (chunk `c35900ba42bf-00001-of-00006`)

### Purpose
- Korean gettext catalog for util-linux manpages (`po-man`), mapping English `msgid` strings from many AsciiDoc man sources to Korean `msgstr`.
- Central localization layer for shared manpage fragments (`man-common/*.adoc`) and command/library pages (e.g., `fdisk`, `sfdisk`, `fsck`, `libblkid`, `terminal-colors.d`).

### Important Symbols / Configuration
- PO metadata shows translation/build contract:
  - `Project-Id-Version: util-linux-man 2.40.1-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2024-05-04`
  - `Language: ko`, `Plural-Forms: nplurals=1; plural=0;`
- Structural markers matter:
  - `#, fuzzy` indicates stale/needs-review translations.
  - `#, no-wrap` preserves formatting-sensitive lines.
  - `#:` source refs tie entries to exact upstream adoc files/lines.
- Placeholder/markup tokens that must stay intact:
  - AsciiDoc variables: `{command}`, `{configfile}`, `{lib}`, `{firstversion}`, `{plus}`
  - Substitution token `%1`
  - CLI syntax/flags (`*--lock*[**=**_mode_]`, etc.), env vars (`NO_COLOR`, `LIBBLKID_DEBUG`, etc.).

### Dependencies
- Gettext PO toolchain behavior (`msgid/msgstr`, fuzzy lifecycle, merge/update workflows).
- Upstream util-linux AsciiDoc man sources referenced by `#:` comments.
- Manpage rendering expects preserved inline formatting (`*...*`, `_..._`, links, literals).

### Integration Role
- Acts as a shared localization database consumed during manpage generation for Korean output.
- Because one PO file spans many commands/libs, quality or formatting regressions here propagate broadly across docs.

### Risks
- Metadata lag: POT date (2026) is newer than PO revision (2024), so untranslated/stale entries are expected.
- Several entries in this chunk are clearly untranslated (`msgstr ""`) or fuzzy/mismatched (old color text reused for new `--annotate`/`--hyperlink` semantics).
- High risk of breaking docs if placeholders/markup are altered, especially option spellings and brace variables.
- Terminology inconsistency risk across many commands due to file size and multi-era edits.

### Study Notes
- Treat this chunk as localization QA-critical, not logic code.
- Next-pass checks should prioritize:
  - fuzzy entries tied to newly added options/features,
  - empty `msgstr` entries,
  - placeholder integrity (`{...}`, `%1`, option literals),
  - consistency of technical terms across disk/filesystem tooling pages.

### Chunk 2: `chunk-c35900ba42bf-00002-of-00006`

## `sources/base-system/util-linux/po-man/ko.po` (chunk 2/6)

- **Purpose**: Korean gettext catalog for util-linux manpages. This chunk is mostly documentation strings for `libsmartcols`, `libuuid`, `login-utils`, `lsfd`, and `misc-utils`.
- **Important symbols/config**:
  - PO structure: `msgid` (source), `msgstr` (translation), source refs `#:` to `*.adoc`, translator flags like `#, fuzzy` and `#, no-wrap`.
  - Many operational/config tokens are documented here (not executable config in this file), e.g. `CHFN_RESTRICT`, `LOGIN_*`, `ENV_PATH`, `ALWAYS_SET_PATH`, `MOTD_FILE`, `HUSHLOGIN_FILE`.
  - Option/interface docs for high-impact tools: `login`, `su`, `runuser`, `lsfd`, `blkid`, `findmnt`, `getopt`, etc.
- **Dependencies**:
  - Upstream AsciiDoc manpage sources referenced in comments (e.g. `../login-utils/*.adoc`).
  - Gettext toolchain (`msgfmt`, `msgmerge`, `msgattrib`) for build/merge/validation.
  - Runtime man localization stack (locale-aware `man` display).
- **Integration role**:
  - Central localization layer connecting many util-linux subprojects; one PO file propagates wording into many installed Korean manpages.
  - Includes cross-tool behavioral guidance (security notes, exit statuses, environment behavior), so translation quality affects operational understanding.
- **Risks**:
  - Large number of empty `msgstr ""` and `fuzzy` entries indicates partial/stale translation.
  - Security-sensitive text can drift if mistranslated: TIOCSTI warnings, auth bypass semantics (`-f`, `login.noauth`), PAM behavior, shell restrictions.
  - Formatting fragility: regex strings, escapes, placeholders (`%`, `\n`, `_*_*` markup) and command examples must remain exact.
  - Version-shift risk: option meaning/history notes (e.g., short-option changes across versions) can become inconsistent across translated entries.
- **Study notes**:
  - Prioritize review of `fuzzy` and untranslated entries in auth/security/network-facing tools (`login/su/runuser/lsfd/blkid/findmnt`).
  - Validate placeholder/markup fidelity before semantic edits.
  - Compare critical option docs with referenced `*.adoc` to avoid stale translations after upstream interface changes.

### Chunk 3: `chunk-c35900ba42bf-00003-of-00006`

## Chunk `chunk-c35900ba42bf-00003-of-00006` — `sources/base-system/util-linux/po-man/ko.po`

- **Purpose**
  - Korean gettext catalog for util-linux manpages (`po-man`), mapping English `msgid` strings from `.adoc` man sources to Korean `msgstr`.
  - This chunk spans many manuals (`getopt`, `hardlink`, `kill`, `logger`, `lsblk`, `pipesz`, `rename`, `uuid*`, `taskset`, `chrt`, `dmesg`, `chmem`, etc.), so it is localization content, not command implementation code.

- **Important symbols / configuration patterns**
  - `msgid` / `msgstr`: source string and Korean translation target.
  - `#, fuzzy`: translation likely outdated or uncertain; should be reviewed before release.
  - `#, no-wrap`: preserve formatting exactly (critical for manpage layout/tables/examples).
  - Translator guards like `TRANSLATORS: Keep {plus} untranslated.` and similar (`{colon}`, `{copyright}`): placeholders/macros must remain intact.
  - Source anchors (`#: ../misc-utils/*.adoc:<line>`) tie each string to a specific upstream manpage location.

- **Dependencies**
  - Upstream AsciiDoc manpage files under `../misc-utils`, `../schedutils`, `../sys-utils`, etc.
  - Gettext/manpage localization toolchain (PO parsing, merge/update, localized manpage generation).
  - Consistency with macro expansion and AsciiDoc formatting rules (examples, tables, inline markup like `*bold*`, `_italics_`, backticks).

- **Integration role**
  - Feeds Korean manpage build artifacts for util-linux documentation packages.
  - Acts as a synchronization layer between evolving English docs and localized output; changed CLI options in upstream docs must be reflected here.

- **Risks observed in this chunk**
  - Many `msgstr ""` entries are untranslated; localized manpages will be partially English/incomplete.
  - Multiple `fuzzy` entries around changed option syntax (e.g., new flags/forms) risk semantic drift.
  - Highly technical option docs (e.g., `kill` pidfd form, `lsblk --filter/--ct`, `chrt` `SCHED_EXT`, `uuidgen` v6/v7, `chmem --memmap-on-memory`) are easy to mistranslate and can cause operational misuse.
  - Formatting-sensitive blocks (command examples, tables, escaped sequences) can break rendering if edited incorrectly.
  - Placeholder tokens and braces must be preserved exactly; mistranslation can break generated docs.

- **Study notes for follow-up**
  - Prioritize non-empty + non-fuzzy coverage for safety-critical/storage/scheduling tools in this chunk (`wipefs`, `blkdiscard`, `chcpu/chmem`, `taskset/chrt`, `dmesg`).
  - Validate newly added/changed options against referenced `.adoc` lines before translating.
  - Run a targeted QA pass for:
    - placeholder preservation (`{plus}`, `{colon}`, etc.),
    - example command correctness,
    - manpage formatting integrity (`no-wrap`/tables).

### Chunk 4: `chunk-c35900ba42bf-00004-of-00006`

## `sources/base-system/util-linux/po-man/ko.po` (chunk `c35900ba42bf-00004-of-00006`)

### Purpose
This chunk is part of the Korean man-page translation catalog for util-linux (`po-man/ko.po`).  
It maps English man-page source strings (`msgid`) to Korean translations (`msgstr`) for many `sys-utils` tools (e.g., `eject`, `fallocate`, `flock`, `fsfreeze`, `fstab`, `fstrim`, `hwclock`, `ipcmk/ipcrm/ipcs/lsipc`, `irqtop/lsirq`, `ldattach`, `losetup`, `lscpu`, `lsmem`, `lsns`, `mount`).

### Important symbols / configuration patterns
- PO mechanics present throughout:
  - `msgid` / `msgstr`
  - flags like `#, fuzzy` and `#, no-wrap`
  - source references like `#: ../sys-utils/<tool>.adoc:<line>`
- High-value option surfaces updated in this chunk:
  - `fallocate`: `--report-holes`, `--write-zeroes`, mutually-exclusive mode set.
  - `flock`: `--nonblocking`, `--fcntl`, range locking (`--start`, `--length`).
  - `fstrim`: `--fstab`, `--all`, `--listed-in`, `--quiet-unsupported`.
  - `losetup`: lifecycle split between `--detach` vs `--remove`; `--loop-ref`, `--sector-size`, `--direct-io`.
  - `mount`: newer semantics/options like `--beneath`, `--exclusive`, `--onlyonce`, `--options-mode`, `ro=`/`rw=` modifiers, recursive/VFS-vs-FS semantics.
- Repeated size grammar is standardized across tools (KiB/MiB and KB/MB suffix handling).

### Dependencies
- Upstream text source dependencies are explicit: `../sys-utils/*.adoc` manpage sources.
- Runtime behavior dependencies described by those strings include kernel/ioctl/filesystem support (e.g., `FITRIM`, `flock(2)` vs `fcntl(2)`, loop/mount APIs), but this file itself is translation data only.

### Integration role
- Acts as localization layer in util-linux docs/man build pipeline.
- This chunk is a cross-cutting doc surface for core system-admin tools; translation quality here directly affects Korean operator guidance for storage, mounts, IPC, clocks, and interrupts.

### Risks observed in this chunk
- Many `msgstr ""` entries remain untranslated.
- Multiple `#, fuzzy` entries indicate potentially stale translations after upstream option/wording changes.
- Safety-sensitive docs are included (`mount`, `losetup`, `fstrim`, `hwclock`); outdated translation can cause operational mistakes.
- Command synopsis/options appear to have evolved (new flags added), so mismatch risk is high if fuzzy/empty strings are shipped.

### Study notes
- Prioritize reviewing fuzzy/empty entries for:
  - `mount.8.adoc` (large, complex semantics),
  - `losetup.8.adoc`,
  - `hwclock.8.adoc`,
  - `fallocate.1.adoc` / `fstrim.8.adoc`.
- Validate translation consistency for:
  - option names (must stay exact),
  - units/suffixes,
  - mutually exclusive option groups,
  - warnings/caveats around kernel/filesystem support.
- Because this is chunk `4/6`, final quality assessment should be deferred until all chunks are reviewed for consistency (terminology, style, and option naming).

### Chunk 5: `chunk-c35900ba42bf-00005-of-00006`

### Chunk Notes: `sources/base-system/util-linux/po-man/ko.po` (bytes `1048576-1310720`)

**Purpose**
- This chunk is part of a GNU gettext `.po` catalog for Korean man-page localization in util-linux.
- It maps English `msgid` text from many `sys-utils/*.adoc` sources to Korean `msgstr` values.

**Important symbols/configuration surfaced**
- Heavy coverage of `mount(8)` advanced options:
  - `X-mount.*` (`mkdir`, `nocanonicalize`, `subdir`, `idmap`, ownership/mode post-mount).
  - Filesystem-specific option blocks (fat/vfat/iso9660/ntfs3/overlay/reiserfs/ubifs/udf, etc.).
  - Security/integrity sections: `dm-verity` options (`verity.roothash*`, `oncorruption`), loop-device behavior, external helpers, exit codes.
- Namespace/process tooling docs:
  - `mountpoint`, `nsenter`, `unshare`, `setarch`, `setpriv`, `setsid`, `setpgid`, `prlimit`, etc.
  - Newer syntax patterns appear (e.g., `PID:inode`, namespace `:nsid`, mapping options).
- Swap/mount lifecycle docs:
  - `swapon/swapoff` fstab semantics, discard policies, priorities, exit status.
  - `umount` recursive/lazy/graceful/helper behavior and namespace execution (`-N`).

**Dependencies and integration role**
- Depends on upstream AsciiDoc man sources referenced in `#:` comments (e.g., `../sys-utils/mount.8.adoc`).
- Built via gettext/localization pipeline; output is consumed by localized man-page packages/runtime docs.

**Risks / quality concerns in this chunk**
- Many `msgstr ""` entries are still untranslated (coverage gaps).
- Multiple `#, fuzzy` markers indicate potentially stale or uncertain translations.
- Option-heavy/security-critical text (idmapped mounts, verity, namespace mapping, overlay export) is easy to mistranslate and can cause operator mistakes.
- Version-sensitive statements (kernel/util-linux “since vX.Y”) require ongoing sync with upstream.

**Study notes**
- Prioritize review of untranslated/fuzzy entries in high-impact sections: `mount`, `umount`, `swapon`, `setpriv`, `nsenter`, `unshare`.
- Verify formatting-sensitive examples (`fstab` escaping like `\040`, nested quoting for `-o` options) because localization edits can break literal command correctness.
- Track consistency of technical terms (namespace, capability, ACL, roothash, discard) across adjacent chunks to reduce operator ambiguity.

### Chunk 6: `chunk-c35900ba42bf-00006-of-00006`

## `sources/base-system/util-linux/po-man/ko.po` (chunk `c35900ba42bf-00006-of-00006`)

**Purpose**
- Korean gettext catalog for util-linux manpages (`po-man`), mapping English `msgid` text to Korean `msgstr`.
- This tail chunk covers many manpages (`unshare`, `wdctl`, `zramctl`, `agetty`, `script*`, `setterm`, `column`, `hexdump`, `lastlog2`, `pam_lastlog2`, etc.), plus obsolete entries.

**Important symbols / configuration**
- Standard PO constructs: `msgid`, `msgstr`, translator comments, source refs (`#:`), and flags like `#, fuzzy`, `#, no-wrap`.
- `#, fuzzy` marks potentially stale/inexact translations; many entries in this chunk are fuzzy or untranslated (`msgstr ""`).
- `#~` entries are obsolete strings kept for reference and should not ship as active translations.
- Source references point to AsciiDoc manpage files (e.g., `../text-utils/column.1.adoc`), indicating translation is tightly coupled to upstream man text.
- Heavy use of escaped sequences and inline markup (`*...*`, `_..._`, `\\x..`, `\\n`) that must remain syntactically intact.

**Dependencies**
- GNU gettext PO tooling and util-linux manpage build pipeline.
- Upstream util-linux AsciiDoc man sources; changes there propagate into this catalog as new/fuzzy/untranslated entries.
- Manpage formatting/rendering rules (roff/asciidoc semantics) influence safe translation boundaries.

**Integration role**
- Supplies localized Korean man content at build/install time for util-linux documentation.
- Acts as a synchronization layer between evolving English docs and Korean output quality.

**Risks**
- High untranslated volume in this chunk means Korean users may see mixed English/Korean output.
- Fuzzy entries can drift from current option semantics (notably security-sensitive/help text around `agetty`, `script`, `pam_lastlog2`, etc.).
- Markup/escape corruption risk: malformed escapes or punctuation can break rendering or alter meaning.
- Obsolete (`#~`) and legacy wording nearby increases chance of accidental reuse of outdated option names/behaviors.

**Study notes**
- Prioritize de-fuzzy + fill `msgstr` for operational/security-impact docs (`agetty`, `script*`, `pam_lastlog2`, `unshare`).
- Run `msgfmt --check` and PO QA checks for format/escape integrity after edits.
- Compare fuzzy entries against referenced `.adoc` sources to confirm newer options/argument shapes are reflected.
- Audit newly added tool docs in this chunk (`bits`, `lastlog2*`) for complete Korean coverage.
