### `sources/base-system/networkmanager/po/eu.po` (chunk 1/2, bytes 0-262144)

**Purpose**
- Basque (`Language: eu`) gettext catalog for NetworkManager UI/CLI/daemon messages.
- Localizes policy prompts, connection/device type labels, validation failures, crypto/cert/key errors, and extensive settings documentation text.

**Important symbols/configuration**
- PO header metadata: `Project-Id-Version`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2017-04-21`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Translation units use `msgid`/`msgstr`; many entries are empty or `#, fuzzy` (needs review).
- Context and formatting markers are significant:
- `msgctxt` disambiguates same source text in different contexts.
- `#, c-format` indicates `%s/%d/...` placeholders must be preserved exactly.
- Source references (`#:`) map strings back to many modules (`src/core/*`, `src/libnm-core-*`, `src/nmcli/*`, `src/nmtui/*`).

**Dependencies**
- Gettext toolchain (`xgettext/msgmerge/msgfmt`) and NetworkManager i18n build/install pipeline.
- Tight coupling to upstream POT templates and to string-emitting code across daemon, libnm, nmcli, nmtui, policykit actions.
- Requires translator handling of technical syntax embedded in docs/help text (JSON, URLs, property names, format strings).

**Integration role**
- Runtime localization layer for operator-facing text: errors, prompts, setting descriptions, and policy authorization messages.
- A single PO aggregates messaging from many subsystems (Wi-Fi, VPN, WireGuard, OVS, DHCP, crypto, routing, etc.), so translation quality affects most user touchpoints.

**Risks**
- Staleness risk is visible: POT date (2022) is much newer than PO revision (2017), likely causing untranslated/outdated strings.
- High count of empty/fuzzy entries can degrade UX (fallback to English) and may blur troubleshooting meaning.
- Placeholder/markup mistranslation risk (`c-format`, quotes, `%` tokens, key names) can break output quality or produce misleading diagnostics.
- This is only chunk 1/2; completeness and consistency checks must include the remaining chunk.

**Study notes**
- Prioritize review of:
- Policy/permission strings (`org.freedesktop.NetworkManager.policy`) for admin clarity.
- Validation/error-heavy areas (`nm-setting-*`, `nm-keyfile`, `nm-utils`, crypto backends) where precision matters.
- Long `settings-docs.h.in` explanatory blocks, which are numerous and easy to leave untranslated.
- Suggested audit approach: count `fuzzy` + empty `msgstr`, then validate formatted entries (`c-format`) and terminology consistency for network/security terms.
