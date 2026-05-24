## `sources/base-system/networkmanager/po/ko.po` (chunk `00001/00003`)  

### Purpose
This file is the Korean (`ko`) GNU gettext catalog for NetworkManager UI/CLI/log/policy strings.  
This chunk shows the catalog header plus a large block of translated runtime messages and nmcli/nmtui setting help text.

### Important symbols and configuration
- `msgid` / `msgstr`: source English string to Korean translation mapping.
- `msgctxt`: disambiguation context (for example connection-id fallback format).
- `#:` source references: links each string to exact C/header source locations across NetworkManager modules.
- `#, fuzzy`: translation marked approximate/outdated and needing review.
- Header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2020-08-23`
  - `Language: ko`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translator guidance comments (Korean) define preferred terminology consistency (bridge, tunnel, team, etc.).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and locale loading at runtime.
- NetworkManager source tree modules referenced in this chunk:
  - Core daemon/policy/device handling.
  - `libnm-core`, `libnm-client`, `libnmc-*`, `nmcli`, `nmtui`, crypto backends.
- Build/install locale packaging so compiled MO files are shipped and discoverable.

### Integration role
- User-visible text layer for almost all operator touchpoints:
  - PolicyKit authorization prompts.
  - Device/connection type labels.
  - Validation and parser errors.
  - Secret prompts/auth flows.
  - nmcli interactive help and settings documentation.
- If a key is untranslated/fuzzy, runtime typically falls back to English, affecting UX consistency.

### Risks observed in this chunk
- Significant `fuzzy` markers indicate potentially stale/incorrect wording after upstream msgid changes.
- Multiple empty `msgstr ""` entries appear in this chunk (newer strings likely not yet translated), causing English fallback.
- Old `PO-Revision-Date` vs newer POT date suggests translation lag.
- Some wording inconsistencies/typos are visible (can confuse operators in failure/debug scenarios).
- Chunk is partial (`00001/00003`) and ends mid-entry, so full-file quality cannot be concluded yet.

### Study notes
- Prioritize review of:
  - `fuzzy` entries.
  - Empty `msgstr` entries.
  - Security/network-critical validation messages (UUID, key/cert, routing, WireGuard, 802.1x).
- Compare against adjacent chunks for completion and consistency before judging catalog health.
- For terminology QA, use the translator guidance at file top as the canonical style baseline.
