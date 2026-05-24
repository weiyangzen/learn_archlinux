# Research: sources/base-system/shadow/po/fr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/shadow/po/fr.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/shadow/po/fr.po/chunk-ceda2a9c4a54-00001-of-00002_research.md` |
| 2 | 262144-523339 | `Docs/researches/chunks/sources/base-system/shadow/po/fr.po/chunk-ceda2a9c4a54-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ceda2a9c4a54-00001-of-00002`

## `sources/base-system/shadow/po/fr.po` (chunk `00001/00002`)

### Purpose
- French gettext catalog (`fr.po`) for `shadow` user/group/account management tooling and related manpage text.
- Maps English `msgid` strings to French `msgstr` for CLI output, errors, prompts, and help text (`passwd`, `login`, `su`, `useradd`, `usermod`, `group*`, `newgrp`, etc.).

### Important symbols/configuration
- PO header metadata is present and important for tooling:
  - `Project-Id-Version: shadow-man-pages 4.16.0`
  - `POT-Creation-Date: 2025-12-30`
  - `PO-Revision-Date: 2024-07-06`
  - `Language: fr`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Uses gettext directives heavily:
  - `#, c-format` for printf-style placeholder validation.
  - `msgid_plural` + `msgstr[0]/msgstr[1]` for pluralization.
  - `#, fuzzy` entries indicating translation needs review.
  - `#~` obsolete/deprecated entries retained for history.

### Dependencies
- GNU gettext pipeline (`xgettext`/`msgmerge`/`msgfmt`) and runtime `libintl` locale loading.
- Upstream `shadow` source strings must stay placeholder-compatible (`%s`, `%ld`, `%ju`, newline/tab formatting).

### Integration role
- Build-time localization asset consumed to generate French message catalogs (`.mo`), then loaded at runtime based on locale (`LANG`/`LC_MESSAGES`).
- Affects operator-facing UX and potentially admin decision quality for security/account operations.

### Risks observed in this chunk
- Many `fuzzy` entries: likely stale or partially incorrect translations after source string updates.
- Formatting-sensitive strings (usage blocks, tabs, trailing `\n`) risk layout breakage or confusing CLI help if mismatched.
- Placeholder/type drift risk (`%d` vs `%jd`, etc.) in translated strings can cause runtime formatting errors.
- Mixed translation quality/terminology consistency issues visible (spelling/wording inconsistencies, some untranslated fragments like `**Never logged in**`).
- Large obsolete block (`#~`) increases maintenance noise and review burden.

### Study notes for next pass
- Run strict PO checks (`msgfmt --check --check-format`) and prioritize fixing `fuzzy` `c-format` entries first.
- Compare updated `%jd`/`%ju` families carefully across all fuzzy lines.
- Review security-critical prompts/errors first (`passwd`, `su`, `login`, account lock/expiry, SELinux messages).
- Since this is chunk 1/2 and ends mid-obsolete content, confirm in chunk 2 whether active (non-`#~`) entries remain and whether header/status metadata is still coherent.

### Chunk 2: `chunk-ceda2a9c4a54-00002-of-00002`

### CHUNK Notes — `fr.po` (part 2/2)
File: [sources/base-system/shadow/po/fr.po](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/po/fr.po)

- **Purpose**
  - This chunk is a French gettext catalog segment for the Shadow suite documentation/manpage strings.
  - The excerpt is dominated by `#~ msgid` / `#~ msgstr` entries, meaning these are **obsolete/deactivated translations** kept for history/reference.

- **Important symbols/configuration surfaced**
  - Shadow/account tools documented in strings: `pwconv`, `pwunconv`, `grpconv`, `grpunconv`, `pwck`, `grpck`, `passwd`, `newusers`, `chage`, `chfn`, `chsh`, `groupadd/groupmod/groupdel`, `gpasswd`, `faillog`, `lastlog`, `login`, `nologin`, `newgrp`, `chpasswd`, `chgpasswd`, `expiry`.
  - Key config variables repeatedly referenced from `login.defs`: `USE_TCB`, `ENCRYPT_METHOD`, `MD5_CRYPT_ENAB`, `PASS_*`, `SHA_CRYPT_*`, `UID/GID` ranges, `TTYGROUP`, `TTYPERM`, `PORTTIME_CHECKS_ENAB`, etc.
  - Conditional DocBook markers appear heavily: `condition="tcb"`, `no_pam`, `sha_crypt`, `gshadow`, `subids`.
  - Runtime integration points referenced: `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`, `/etc/login.defs`, `/etc/pam.d/*`, `/var/log/faillog`, `/var/log/lastlog`, `/etc/porttime`.

- **Dependencies and integration role**
  - Depends on gettext PO workflow plus DocBook/manpage source extraction.
  - Integrates as localization content for Shadow docs/help/manpages, not core auth logic itself.
  - Because entries are obsolete (`#~`), they likely do not affect generated active translations unless revived/merged.

- **Risks**
  - Security guidance in text may be stale (e.g., legacy DES/MD5 framing), creating documentation drift risk if reused.
  - Obsolete/fuzzy/malformed fragments (placeholder tokens, tag condition typos, occasional encoding artifacts) can propagate bad translations if reactivated blindly.
  - High density of policy-sensitive wording (password aging, lockout, PAM/TCB behavior) means mistranslation can mislead administrators.

- **Study notes**
  - Treat this chunk as **historical translation memory**, not authoritative current behavior.
  - If modernizing docs, cross-check against current upstream man sources and active non-obsolete `msgid/msgstr`.
  - Prioritize auditing strings touching authentication policy, crypto defaults, and account lock semantics before reuse.
