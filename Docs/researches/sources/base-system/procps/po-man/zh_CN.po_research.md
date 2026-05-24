# Research: sources/base-system/procps/po-man/zh_CN.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/procps/po-man/zh_CN.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/procps/po-man/zh_CN.po/chunk-2f5391872a1c-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/procps/po-man/zh_CN.po/chunk-2f5391872a1c-00002-of-00003_research.md` |
| 3 | 524288-581329 | `Docs/researches/chunks/sources/base-system/procps/po-man/zh_CN.po/chunk-2f5391872a1c-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2f5391872a1c-00001-of-00003`

## CHUNK Research Notes — `sources/base-system/procps/po-man/zh_CN.po` (bytes 0–262144, part 1/3)

### Purpose
- This is a Simplified Chinese gettext PO catalog for `procps-ng` manpages (`po-man`), mapping English `msgid` strings to Chinese `msgstr`.
- It localizes documentation for many procps tools (in this chunk: `free`, `kill`, `pgrep/pkill/pidwait`, `pidof`, `pmap`, `pwdx`, `skill/snice`, `slabtop`, `sysctl`, `sysctl.conf`, `tload`, `uptime`, `vmstat`, `w`, `watch`, and a large beginning of `ps`).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: procps-ng-man 4.0.6rc1`
  - `POT-Creation-Date: 2026-01-06`
  - `PO-Revision-Date: 2026-01-09`
  - `Language: zh_CN`, `Plural-Forms: nplurals=1; plural=0;`
  - `X-Generator: Poedit 3.8`
- Format-critical markup appears throughout and must stay intact:
  - roff/gettext tokens like `B<...>`, `I<...>`, `E<lt>...`, escapes (`\\:` etc), `#, no-wrap`, table blocks, section tags (`TH`, `SH`, `TP`, `SS`).
- Source anchors (`#: ../man/*.?`) show each string’s origin in upstream manpage sources.

### Dependencies
- Depends on upstream manpage source text (`../man/*.1`, `*.5`, `*.8`) and gettext toolchain semantics.
- Depends on roff/man rendering conventions; translation must preserve inline macros and escapes.
- Domain/content dependencies are Linux procfs/sysfs/runtime interfaces documented by these manpages (`/proc`, `/proc/sys`, `/etc/sysctl*.conf`, namespaces, signals, cgroups, etc.).

### Integration role
- Acts as localization input for building/installing zh_CN man documentation in procps-ng packaging.
- Cross-page consistency is important because shared terminology appears across related commands (`kill`/`pkill`, `uptime`/`w`, `free`/`vmstat`/`slabtop`, `sysctl`/`sysctl.conf`).

### Risks / quality concerns seen in this chunk
- High fragility: accidental edits to roff/gettext markup can break rendered manpages or formatting.
- Terminology consistency risk across many tools and kernel concepts (signal/process/thread/memory terms).
- Possible translation accuracy issue spotted:
  - `pgrep -p/--pid` (`msgid`: match listed process IDs) appears translated as matching “父进程 ID” in one entry, which conflicts with `--parent` semantics nearby.
- Chunk ends mid-`ps` “STANDARD FORMAT SPECIFIERS” table (`stat/STAT`), so full-context validation requires chunks 2/3 and 3/3.

### Study notes
- Treat this file as documentation source code: preserve macros first, then language quality.
- For review workflow: validate mechanically (msgfmt/PO checks), then domain review for kernel/process terminology, then cross-command consistency pass.
- Prioritize `ps` section review later: it is very large, option-dense, and most likely to hide subtle mistranslations.

### Chunk 2: `chunk-2f5391872a1c-00002-of-00003`

### `sources/base-system/procps/po-man/zh_CN.po` (chunk `2f5391872a1c-00002-of-00003`, bytes `262144-524288`)

**Purpose**
- This chunk is a Simplified Chinese localization segment for procps manual content, covering late `ps(1)` field docs and large parts of `top(1)` (overview, options, fields, interactive commands, filtering, config files).

**Important symbols/configuration**
- PO structure: `msgid`/`msgstr`, source anchors like `#: ../man/ps.1:...` and `#: ../man/top.1:...`.
- Heavy groff/man markup inside strings must remain intact: `B<...>`, `I<...>`, `E<lt>...E<gt>`, `\\[oq]`, `\\*(...)`, `\\et`, `%d`, `2E<gt>&1`.
- Defines/reuses man string macros for `top` (`.ds` entries like `\\*(WE`, `\\*(SA`, `\\*(TA`, `\\*(WX`), so translation must preserve macro references exactly.
- Documented runtime knobs in text include:
  - `ps`: `PS_PERSONALITY`, `CMD_ENV`, `I_WANT_A_BROKEN_PS`, `LIBPROC_HIDE_KERNEL`, `PS_FORMAT`, POSIX compatibility vars.
  - `top`: CLI toggles (`-b`, `-d`, `-H`, `-o`, `-p`, `-u/-U`, `-w`, etc.), interactive keys, and rcfile paths/format (`$XDG_CONFIG_HOME`, `$HOME/.config`, `/etc/topdefaultrc`).

**Dependencies**
- Depends on procps man sources (`ps.1`, `top.1`) and their macro conventions.
- Depends on localization toolchain behavior for man-page PO data (markup-safe parsing/rendering).
- Content references Linux interfaces (`/proc/*`, `/proc/meminfo`, `smaps_rollup`, namespaces, cgroups, scheduler classes), so terminology consistency with kernel docs matters.

**Integration role**
- This file is part of repository localization for base-system procps docs; it provides zh_CN man-page text users read for `ps`/`top`.
- It bridges upstream technical semantics to Chinese while preserving executable/man-renderable markup syntax.

**Risks**
- Markup/escape breakage risk: malformed escapes or macro tokens can break rendered man pages.
- Placeholder integrity risk: `%d`, tabs (`\\et`), shell redirection literals, and control-sequence text must not be altered semantically.
- Translation drift risk: long command/help sections are prone to inconsistency (same key/field translated differently).
- Technical staleness risk: kernel-version notes and behavior claims may age; localized text can lag upstream updates.

**Study notes**
- Verify this chunk with strict PO/markup checks (format placeholders + escape integrity).
- Cross-check repeated terms for consistency: “字段/列”, “驻留/虚拟/交换”, “当前窗口/字段组”, and key names.
- Review neighboring chunks for file header metadata and ending integrity (plural forms, charset, full section continuity).

### Chunk 3: `chunk-2f5391872a1c-00003-of-00003`

## CHUNK `chunk-2f5391872a1c-00003-of-00003` — `sources/base-system/procps/po-man/zh_CN.po`

### Purpose
This chunk is the tail of the Chinese (`zh_CN`) gettext catalog for procps manpages. It localizes:
- `top(1)` sections (env var + “stupid tricks” examples)
- `procps(3)`, `procps_misc(3)`, `procps_pids(3)` API docs
- trailing obsolete (`#~`) historical strings

### Important Symbols / Configuration
- Gettext PO structure: `msgid`/`msgstr`, source refs (`#: ../man/...`), `#, no-wrap`.
- Troff/man escape macros must be preserved: `\*(We`, `\*(CF`, `\[oq]...\[cq]`, `B<...>`, `I<...>`, etc.
- Notable documented knobs inside strings:
  - `LIBPROC_HIDE_KERNEL` env var (hide kernel threads)
  - build/debug flag `CFLAGS='-DXTRA_PROCPS_DEBUG'`
  - link flag `-lproc2`
  - headers like `libproc2/pids.h`, `libproc2/misc.h`

### Dependencies
- Upstream man sources under `../man/*.1` and `../man/*.3`.
- Gettext/msgfmt toolchain for catalog compilation.
- procps/libproc2 API naming and troff formatting conventions.

### Integration Role
This file feeds localized manpage output for procps packaging. The chunk bridges end-user CLI docs (`top`) and developer-facing C API docs (`procps*`), so translation quality affects both system admins and developers.

### Risks
- Many `msgstr ""` entries in `procps(3)`/`procps_misc(3)`/`procps_pids(3)`: likely untranslated gaps in shipped Chinese docs.
- Placeholder/escape corruption risk: small macro mistakes can break rendered manpages.
- Terminology drift (e.g., tasks/threads/namespaces/capabilities) may cause inconsistency across pages.
- Large `#~` obsolete block increases maintenance noise and can hide real regressions.

### Study Notes
- Prioritize filling empty `msgstr` for API sections first (high documentation impact).
- Validate all translated lines preserving troff/gettext tokens exactly.
- Run manpage render checks after updates (formatting + line-wrap sanity).
- Optionally prune or review `#~` entries to reduce diff noise during future syncs.
