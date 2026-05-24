### `sources/base-system/util-linux/po/eu.po` (CHUNK `chunk-a93db2e2ab03-00003-of-00003`)

**Purpose**
- Basque (`eu`) gettext catalog entries for a large set of util-linux commands (`lscpu`, `lsipc`, `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `zramctl`, `agetty`, `script*`, `column`, `more`, `pg`, etc.).
- This chunk is mostly user-facing CLI/help/error text and option descriptions.

**Important symbols/configuration in this chunk**
- `#: path:line` source references tie each string to exact C locations.
- `msgid`/`msgstr` pairs define translation mapping; many `msgstr ""` are untranslated in this segment.
- `#, fuzzy` flags indicate uncertain/outdated translations needing review.
- `#, c-format` and plural forms (`msgid_plural`, `msgstr[0]`, `msgstr[1]`) require strict placeholder/plural correctness.
- `#~` entries at the end are obsolete historical strings retained by gettext tooling.

**Dependencies**
- GNU gettext workflow (`.po` source -> compiled `.mo` catalogs).
- Runtime localization in util-linux binaries via gettext/libintl.
- Correct formatting semantics for C printf-style tokens (`%s`, `%d`, `%<PRIu64>`, etc.).

**Integration role**
- Central i18n layer for many independent utilities in util-linux.
- Reflects cross-module CLI surface changes; when command options/messages change in C sources, this file must be synchronized.

**Risks**
- Fuzzy/untranslated entries can cause partial English output and inconsistent UX.
- Placeholder mismatch in translated strings can cause runtime formatting bugs.
- Obsolete (`#~`) and stale translations can hide drift between current code and locale coverage.
- Plural/format-heavy entries are high-risk for subtle localization errors.

**Study notes**
- This chunk is a good index of util-linux feature exposure by command (especially newer namespace, mount, seccomp, landlock, zram options).
- For correctness audits, prioritize: `c-format` entries, pluralized entries, and heavily-optioned help text blocks.
- Use source refs in this file to jump directly into corresponding C implementations during repo-wide research.
