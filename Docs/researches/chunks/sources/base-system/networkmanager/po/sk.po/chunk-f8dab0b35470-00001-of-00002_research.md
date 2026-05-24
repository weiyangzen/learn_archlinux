### `sources/base-system/networkmanager/po/sk.po` (Chunk `f8dab0b35470-00001-of-00002`)

**Purpose**
- Slovak (`sk`) gettext catalog for NetworkManager.
- Maps English UI/CLI/system messages (`msgid`) to Slovak translations (`msgstr`) across daemon, `nmcli`, `nmtui`, libnm, crypto, VPN, and policy text.

**Important symbols/configuration**
- PO header defines locale behavior and metadata:
  - `Language: sk`
  - `Plural-Forms: nplurals=3; plural= (n==1) ? 1 : (n>=2 && n<=4) ? 2 : 0;`
  - `PO-Revision-Date: 2025-09-26`
  - `POT-Creation-Date: 2022-08-15`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (e.g., connection-id fallback)
  - flags like `#, c-format` and `#, fuzzy`
- Source references (`#:`) point to many NM modules, so this file is cross-cutting, not feature-local.

**Dependencies**
- gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale loading.
- Tight coupling to upstream source strings from many files (`src/core/*`, `src/libnm-*`, `src/nmcli/*`, `src/nmtui/*`).
- Build/install pipeline must include compiled `.mo` output from this `.po`.

**Integration role**
- Provides Slovak text for:
  - PolicyKit actions/descriptions.
  - Connection/device type labels (Ethernet, Wi-Fi, VLAN, WireGuard, OVS, etc.).
  - Validation and error messages (IP config, keyfile parsing, certificates, VPN/plugin loading).
  - Interactive prompts in `nmcli`/`nmtui` (username/password/PIN/keys).
  - Large embedded setting/property documentation strings for CLI help.

**Risks observed in this chunk**
- Many untranslated entries (`msgstr ""`) remain, causing English fallback.
- Multiple `fuzzy` entries indicate potentially outdated/incorrect translations.
- Format-sensitive strings (`c-format`, `%s/%d/%u`) must match placeholders exactly; mismatch risks runtime formatting errors.
- Very long documentation strings increase merge-conflict and drift risk when upstream POT changes.
- Chunk ends mid-entry (partial file view), so completeness/syntax cannot be fully verified from this chunk alone.

**Study notes**
- Priority QA targets:
  - Untranslated and `fuzzy` messages in critical paths (errors, auth prompts, policy prompts).
  - `c-format` placeholder correctness.
- Suggested checks after full file view:
  - `msgfmt --check --check-format sk.po`
  - Review diff vs latest POT for obsolete/new strings.
- For research continuity: inspect chunk `00002-of-00002` for remaining entries and file closure integrity.
