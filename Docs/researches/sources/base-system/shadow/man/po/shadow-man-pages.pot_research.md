# Research: sources/base-system/shadow/man/po/shadow-man-pages.pot

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/shadow/man/po/shadow-man-pages.pot`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/shadow/man/po/shadow-man-pages.pot/chunk-c4f814276105-00001-of-00002_research.md` |
| 2 | 262144-290032 | `Docs/researches/chunks/sources/base-system/shadow/man/po/shadow-man-pages.pot/chunk-c4f814276105-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c4f814276105-00001-of-00002`

## `shadow-man-pages.pot` (chunk `00001/00002`)  

### Purpose
- Gettext POT template for `shadow-utils` man pages, generated from XML manpage sources (`*.xml.out`).
- Acts as the canonical source of translatable strings (`msgid`) for translators; `msgstr` entries are intentionally empty in POT.
- Header confirms generation workflow: `cd man/po; make update-po` and creation timestamp `2026-03-25 14:59+0100`.

### Important symbols / configuration in this chunk
- Core gettext structure: `msgid`, `msgstr`, and source-location comments (`#:`) mapping each string back to manpage XML outputs and line numbers.
- `itstool` path annotations (e.g., `path: refsect1/title`, `path: term/option`) indicate XML node context, important for translation precision.
- XML placeholder tokens like `<_:command-1/>`, `<_:filename-1/>`, `<_:replaceable-1/>` are embedded in strings and must be preserved exactly.
- Contains translatable content for many commands/files: `chage`, `chfn`, `chpasswd`, `groupadd`, `groupmod`, `passwd`, `pwck`, `pwconv`, `useradd`, `usermod`, `login`, `su`, etc.
- Includes many config-key/documentation strings from `login.defs` domain (e.g., `ENCRYPT_METHOD`, `PASS_MAX_DAYS`, `UID_MIN`, `GID_MIN`, `YESCRYPT_COST_FACTOR`, `USE_TCB`).

### Dependencies
- Gettext/PO toolchain for POT/PO lifecycle.
- `itstool` + XML manpage sources (`*.xml.out`) as extraction inputs.
- `man/po` Makefile workflow (`make update-po`) for regeneration and synchronization.

### Integration role
- Central i18n template bridging manpage source docs and per-language PO catalogs.
- Cross-links a large portion of shadow-utils CLI/docs semantics into localizable form, so translation quality directly affects usability of system administration documentation.
- Line-mapped references support traceability during doc updates and translator review.

### Risks
- High churn and merge noise: generated file with thousands of entries across many manuals.
- Placeholder corruption risk: mistranslating/removing `<_:.../>` tokens can break rendered manpage formatting/content.
- Semantic risk in security-sensitive docs (password aging, PAM, account locking, SELinux notes): inaccurate translations can mislead operators.
- Staleness risk if `update-po` is not rerun after XML edits, causing translation drift.

### Study notes
- Treat this as generated artifact; prefer editing source XML and regenerating POT.
- For audits, focus on:
  - Placeholder-preservation checks.
  - Option/config-name consistency (must remain exact).
  - Security-related wording around auth/account state transitions.
- This chunk is a partial view (first half) but already shows broad command coverage and shared phrase reuse patterns.

### Chunk 2: `chunk-c4f814276105-00002-of-00002`

## File: `sources/base-system/shadow/man/po/shadow-man-pages.pot` (chunk `c4f814276105-00002-of-00002`)

**Purpose**
- gettext POT template segment for Shadow man pages; this chunk captures translatable strings mainly from `useradd(8)`, `userdel(8)`, `usermod(8)`, and `vipw/vigr(8)`.
- Serves as source text for downstream `.po` translations (`msgid` populated, `msgstr` empty).

**Important symbols / configuration surfaced in this chunk**
- XML/itstool placeholder tokens like `<_:option-1/>`, `<_:filename-2/>`, `<_:command-1/>` that must be preserved exactly in translations.
- Referenced config/files:
  - `/etc/default/useradd`, `/etc/skel/`
  - `/etc/shadow-maint/useradd-pre.d/*`, `useradd-post.d/*`
  - `/etc/shadow-maint/userdel-pre.d/*`, `userdel-post.d/*`
  - `/etc/login.defs` (e.g., `SUB_UID_MIN/MAX/COUNT`, `SUB_GID_MIN/MAX/COUNT`)
- Behavioral/exit semantics documented in strings:
  - user lifecycle defaults and constraints (`useradd -D`, username rules, UID/GID constraints)
  - hooks/run-parts execution order and non-zero abort behavior
  - `usermod` subuid/subgid add/remove ordering rules
  - `vipw/vigr` editor selection via `VISUAL` then `EDITOR` then default `vi`

**Dependencies**
- Generated from `*.xml.out` manpage sources (DocBook/XML pipeline indicated by `itstool` comments and source refs).
- gettext tooling conventions (`msgid/msgstr`) and PO placeholder discipline.
- Operational coupling to Linux account databases and tools referenced in docs (`passwd`, `shadow`, `group`, `gshadow`, SELinux mapping tools).

**Integration role**
- Acts as localization contract between shadow manpage source and translated manuals.
- Encodes admin-facing safety guidance (account deletion force flags, process checks, NIS/LDAP caveats, SELinux/subid behavior), so translation quality directly affects system-administration correctness.

**Risks**
- Placeholder corruption risk: malformed `<_:.../>` tokens can break formatting/build or produce invalid localized docs.
- Terminology risk: subtle differences (`lock password` vs `lock account`, `--add-subids` vs explicit subuid/subgid flags) are easy to mistranslate and can mislead admins.
- Drift risk: hook paths, option semantics, and exit-code texts must stay aligned with actual binaries across releases.
- Security/operations risk: mistranslating warnings around `--force`, home-directory deletion, and non-unique IDs can cause destructive admin actions.

**Study notes**
- This chunk is dense with high-impact account-management semantics; prioritize it for translation QA and placeholder validation.
- Pay extra attention to:
  - run-parts hook environment vars (`ACTION`, `SUBJECT`) and pre/post ordering
  - UID/GID ownership side effects limited to home directory vs outside filesystems
  - explicit limitations in prefix/cross-target mode (no chroot, limited NIS/LDAP/SELinux handling)
  - `vipw/vigr` locking/editor fallback behavior.
