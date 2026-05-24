## `sources/desktop/gnome-control-center/po/es.po` (chunk `00001/00003`)

**Purpose**
- Spanish (`es_ES`) gettext catalog for GNOME Control Center UI text.
- Maps English source strings (`msgid`) to Spanish translations (`msgstr`) across many panels (Apps, Display, Network, Privacy, Power, Printers, Users, etc.).

**Important symbols / configuration**
- PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Last-Translator`, `Language`, `Plural-Forms`, `X-Generator`.
- Core gettext structures present:
- `msgid` / `msgstr` for singular translations.
- `msgid_plural` + `msgstr[0]` / `msgstr[1]` for plural rules (`nplurals=2`).
- `msgctxt` for context-disambiguated strings.
- Flags/comments like `#, c-format` and translator notes that constrain formatting/placeholders.
- Source references (`#:`) point to `.blp`, `.ui`, `.c`, `.xml.in`, `.desktop.in` origins.

**Dependencies**
- GNU gettext toolchain (`po` -> compiled `mo`).
- GNOME Control Center modules that emit these keys at runtime.
- Correct placeholder handling for `c-format` strings and preserved markup (`<b>`, `<a ...>`, entities like `&amp;`).

**Integration role**
- Localization layer for UI rendering and panel discoverability.
- Includes `.desktop` search keywords; impacts Settings search behavior in Spanish.
- Covers runtime status/error strings from backend-integrated panels (NetworkManager, CUPS, power, fingerprint, remote desktop, etc.).

**Risks observed in this chunk**
- Translation quality inconsistencies: typos/grammar issues and occasional mistranslations are visible (example patterns: duplicated words, wrong terms, spelling errors).
- Terminology drift across similar concepts (`Reset` translated inconsistently as `Reiniciar`/`Restablecer` in different contexts).
- Unicode normalization looks mixed (precomposed vs combining accents such as `Añadir`), which can hurt grep/search consistency and QA tooling.
- High volume and cross-module breadth increase regression risk when upstream `msgid` changes.

**Study notes**
- Prioritize QA around:
- `c-format` entries (placeholder order/count).
- Security/privacy and destructive-action prompts (must be unambiguous).
- `.desktop` keyword strings (search relevance, delimiter correctness).
- Track repeated strings with different translations to identify normalization/consistency cleanup candidates in later chunks.
