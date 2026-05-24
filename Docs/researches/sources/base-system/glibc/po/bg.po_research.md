# Research: sources/base-system/glibc/po/bg.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/po/bg.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/po/bg.po/chunk-e28b59c4b1e6-00001-of-00002_research.md` |
| 2 | 262144-267314 | `Docs/researches/chunks/sources/base-system/glibc/po/bg.po/chunk-e28b59c4b1e6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e28b59c4b1e6-00001-of-00002`

## `sources/base-system/glibc/po/bg.po` (CHUNK `00001/00002`)

- **Purpose**: Bulgarian gettext catalog for glibc (`msgid` → `msgstr`) covering runtime errors, CLI help, diagnostics, and tool output across many glibc components.
- **Important symbols/configuration**:
  - PO header metadata: `Project-Id-Version: libc 2.42.9000`, `POT-Creation-Date: 2026-01-19`, `PO-Revision-Date: 2026-01-19`, `Language: bg`.
  - Plural rule: `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Format-safety markers appear throughout: `#, c-format`, `#, sh-format`.
  - Source mapping (`#:`) spans many subsystems: `argp`, `elf`, `locale/programs`, `nscd`, `nss`, `iconv`, `timezone`, `sunrpc`, `sysdeps/...`.
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, PO validation).
  - glibc source strings (line-linked references must stay aligned with upstream msgids).
  - Runtime consumers include libc error/signal string paths and userland tools (`ldconfig`, `ldd`, `localedef`, `nscd`, etc.).
- **Integration role**:
  - Central localization asset for Bulgarian output in both library-originated messages and bundled glibc utilities.
  - Impacts UX, diagnostics clarity, and script parsing where exact punctuation/placeholders matter.
- **Risks observed in this chunk**:
  - **Placeholder/escape correctness risk** (`%s`, `%d`, `%<PRIuMAX>`, `\\n`, shell `$1`) if msgstr diverges from msgid format contract.
  - **Terminology consistency risk** across many domains (ELF/linker, locale, RPC, signals, SELinux).
  - **Potential translation defects** visible in excerpt (example: msgid `*standard input*` translated as `*стандартен изход*`).
  - Multiple in-file `# TODO` markers indicate known unfinished/uncertain translations.
  - Chunk ends mid-entry (`timezone/zic.c`), so validation must continue in chunk `00002/00002`.
- **Study notes**:
  - Run strict PO checks (`msgfmt --check --check-format`) and targeted grep for TODOs and suspicious keyword flips (`input/output`, `enable/disable`, `start/stop`).
  - Prioritize review of high-impact domains: dynamic linker/ELF errors, `strerror`/signal text, and admin tools (`nscd`, `localedef`, `ldconfig`).

### Chunk 2: `chunk-e28b59c4b1e6-00002-of-00002`

### CHUNK Notes: [sources/base-system/glibc/po/bg.po](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/po/bg.po)

**Purpose**
- This chunk is a Bulgarian localization segment for `glibc` timezone compiler (`zic`) diagnostics.
- It maps English `msgid` strings from `timezone/zic.c` to Bulgarian `msgstr` messages, mainly for validation errors and compatibility warnings.

**Important symbols / configuration**
- `msgid` / `msgstr`: gettext key-value translation entries.
- `#, c-format`: marks strings with format placeholders (for example `%s`, `%d`) that must remain placeholder-compatible.
- Source references like `#: timezone/zic.c:2480` tie each message to exact `zic.c` call sites.
- Diagnostics here cover:
  - Transition-time limits (`too many transition times`, pre-2014/client limits).
  - Leap-second handling and `-r` option interactions.
  - TZ abbreviation constraints (length/POSIX conformity).
  - Parse/grammar errors (`Odd number of quotation marks`, `Too many input fields`).
  - Backward-compatibility warnings for old `zic`/client versions.

**Dependencies**
- GNU gettext PO workflow (`msgfmt`, runtime locale catalogs).
- `glibc` timezone tooling (`zic`) and tzdata processing pipeline.
- Downstream consumers of tzfiles (older clients explicitly referenced in warnings).

**Integration role**
- Provides localized operator/developer-facing output when building/validating timezone data with Bulgarian locale.
- Helps preserve compatibility messaging across historical tzfile/client behaviors.

**Risks**
- Placeholder mismatch risk in `c-format` entries can break runtime formatting.
- Terminology accuracy risk: timezone/leap-second language is highly technical and easy to mistranslate.
- Some strings suggest minor grammatical/word-choice issues; unclear phrasing can reduce diagnostic clarity.
- Any divergence from evolving upstream `msgid` text can cause untranslated fallbacks.

**Study notes**
- Treat this as diagnostics-focused i18n, not timezone logic itself.
- Cross-check `c-format` entries first in QA.
- For future review, compare with `timezone/zic.c` warnings around client-version compatibility and leap-second expiry/truncation to ensure semantic fidelity.
