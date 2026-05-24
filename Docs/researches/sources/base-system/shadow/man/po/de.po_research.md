# Research: sources/base-system/shadow/man/po/de.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/shadow/man/po/de.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/shadow/man/po/de.po/chunk-85216239af01-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/shadow/man/po/de.po/chunk-85216239af01-00002-of-00003_research.md` |
| 3 | 524288-709570 | `Docs/researches/chunks/sources/base-system/shadow/man/po/de.po/chunk-85216239af01-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-85216239af01-00001-of-00003`

### `sources/base-system/shadow/man/po/de.po` (chunk 1/3)

**Purpose**
- GNU gettext `.po` catalog for German (`Language: de`) translations of `shadow` man pages.
- Maps English manpage source strings (`msgid`) to German output (`msgstr`) for many commands (`chage`, `chfn`, `chpasswd`, `groupadd`, `login`, etc.).

**Important symbols/configuration**
- Header metadata:
  - `Project-Id-Version: shadow-man-pages`
  - `POT-Creation-Date: 2024-03-14`
  - `PO-Revision-Date: 2023-02-08` (older than POT)
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - UTF-8 content and transfer settings.
- Source mapping comments (`#: chage.1.xml.out:...`) show each string’s origin in generated XML manpage sources.
- `itstool` placeholder syntax appears heavily (for example `<_:command-1/>`), meaning XML element placeholders must remain structurally correct in translations.
- Many entries are marked `#, fuzzy`, and several have empty `msgstr` (not yet finalized).

**Dependencies**
- Gettext toolchain (`msgfmt`, `msgmerge`, etc.) for validation/compilation.
- `itstool`/DocBook-like XML extraction pipeline (indicated by `(itstool) path:` comments and placeholderized markup).
- Upstream shadow manpage XML sources (`*.xml.out`) that provide `msgid` strings.

**Integration role**
- Feeds localized German manpage build/install path for shadow-utils documentation.
- Acts as a cross-command shared catalog, not a single-command file, so translation quality here affects many man pages at once.

**Risks**
- `fuzzy` entries can ship stale/incorrect semantics if not resolved.
- Empty `msgstr` entries can cause fallback to English or incomplete localization.
- Placeholder/tag correctness risk: malformed XML-like fragments in translations can break rendering.
- Content drift risk: translator comments indicate known wording/behavior mismatches; some command behavior notes appear under active correction.
- Version drift signal: POT is newer than PO revision date.

**Study notes**
- In later chunks, verify:
  - unresolved `fuzzy`/empty strings count and high-impact commands (`login`, `passwd`, `group*`, `chage`);
  - placeholder parity (`msgid` vs `msgstr`) for `<_:.../>` tokens;
  - any syntax anomalies in translated XML fragments;
  - whether translator comments correspond to unresolved known issues.

### Chunk 2: `chunk-85216239af01-00002-of-00003`

## `sources/base-system/shadow/man/po/de.po` (chunk `262144-524288`)

- **Purpose**
  - German gettext catalog for `shadow` man pages, generated from DocBook/XML (`*.xml.out`) and localized via `msgid`/`msgstr`.
  - This chunk covers authentication/account-management docs (`login`, `su`, `passwd`, `pwck/pwconv`, `newusers`, `useradd/usermod/userdel`, `shadow(3|5)`, `suauth`, `porttime`, etc.).

- **Important symbols/configuration**
  - PO mechanics: `msgid`, `msgstr`, `#, fuzzy`, translator comments (`# MH...`, `# FIXME`), source anchors (`#: file:line`), structural hints (`(itstool) path: ...`).
  - XML placeholder tokens like `<_:emphasis-1/>`, `<_:filename-1/>` indicate inline markup placeholders that must remain structurally valid in translations.
  - Security/account config terms frequently referenced: `/etc/login.defs`, `PASS_MAX_DAYS`, `PASS_MIN_DAYS`, `PASS_WARN_AGE`, `USE_TCB`, `ENCRYPT_METHOD`, `SHA_CRYPT_*`, `YESCRYPT_COST_FACTOR`, `SUB_UID_*`, `SUB_GID_*`, `USERGROUPS_ENAB`, PAM references.

- **Dependencies**
  - Localization toolchain: gettext PO processing + `itstool`/DocBook extraction pipeline.
  - Upstream manpage sources from shadow-utils (`*.xml.out` references).
  - Runtime concepts documented here depend on PAM, NIS/LDAP, SELinux, `/etc/passwd|shadow|group|gshadow|subuid|subgid`.

- **Integration role**
  - Supplies localized manual text packaged with shadow manpages; affects operator-facing documentation quality, not executable behavior.
  - Cross-page consistency is important because many options/files are referenced across multiple man pages in the same catalog.

- **Risks observed in this chunk**
  - Many `fuzzy` entries and unresolved placeholders can produce inaccurate or awkward manpage output.
  - Translator notes flag potential semantic mismatches in security-sensitive areas (password aging, lock semantics, group/password source precedence, PAM behavior).
  - Some strings appear mechanically transformed (flattened program listings, malformed emphasis tags), increasing formatting/regression risk.
  - Terminology drift (e.g., “database” vs flat files, account vs password expiration) may confuse admins.

- **Study notes**
  - Prioritize review of `fuzzy` entries touching auth/expiry/lock logic (`passwd`, `shadow`, `su`, `newgrp`, `useradd/usermod`).
  - Validate placeholder integrity (`<_:.../>`) against source XML to avoid broken rendering.
  - Track repeated config symbols across entries to keep translations consistent (`login.defs` knobs, PAM notes, TCB paths).
  - Treat translator comments (`MH*`, `FIXME`) as a built-in issue backlog for targeted cleanup.

### Chunk 3: `chunk-85216239af01-00003-of-00003`

## `sources/base-system/shadow/man/po/de.po` (chunk `00003/00003`)

### Purpose
German gettext catalog for Shadow man pages, mapping English `msgid` strings to German `msgstr` translations.  
This chunk mainly covers `usermod(8)` and `vipw/vigr(8)` text, plus a long tail of obsolete (`#~`) historical entries.

### Important symbols/configuration
- `msgid` / `msgstr`: active translation pairs.
- `#, fuzzy`: translation marked uncertain/outdated and needing review.
- `#~ msgid` / `#~ msgstr`: obsolete entries kept for translator history; not active output.
- `#.` `(itstool) path: ...` and refs like `usermod.8.xml.out:...`: source-location metadata from XML/manpage extraction.
- XML inline placeholders like `<_:option-1/>`, `<_:command-1/>`, `<_:citerefentry-1/>`: structured markup tokens that must be preserved exactly.
- Translator notes (`# MH...`, `SH ...`) document terminology and upstream wording concerns.

### Dependencies
- Upstream manpage XML exports referenced as `*.8.xml.out` (e.g., `usermod.8.xml.out`, `vipw.8.xml.out`).
- `itstool`-style extraction/merge workflow (visible from comment markers).
- GNU gettext toolchain (`msgfmt`/`msgmerge`) for validation/compilation of PO content.

### Integration role
- Feeds localized German manpage generation for Shadow utilities.
- Synchronizes translated text with evolving command options/config docs (`SUB_UID_*`, `SUB_GID_*`, SELinux options, `VISUAL`/`EDITOR`, etc.).
- Preserves historical translation context via obsolete blocks to assist future merges and reviews.

### Risks
- Many `fuzzy` or empty `msgstr` entries can degrade translation quality or fall back to English.
- Placeholder/tag corruption risk: malformed `<_:.../>` or XML tags can break formatting/build.
- Terminology drift across similar options/pages (noted repeatedly by translator comments).
- Legacy/obsolete block is very large; increases maintenance noise and review burden.
- Visible mojibake in obsolete names (e.g., `KÅoczko`, `FranÃ§ois`) suggests past encoding issues in history.

### Study notes
- Prioritize resolving current `fuzzy` entries in active (non-`#~`) blocks for `usermod`/`vipw`.
- Run strict PO validation checks focused on placeholder/tag integrity.
- If cleanup is planned, separate active-translation QA from obsolete-history pruning to reduce risk.
- Translator comments are useful signals for where upstream English text changed and may require re-sync.
