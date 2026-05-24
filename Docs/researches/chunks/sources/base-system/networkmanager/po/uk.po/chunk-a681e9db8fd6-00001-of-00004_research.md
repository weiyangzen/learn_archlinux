### `sources/base-system/networkmanager/po/uk.po` (CHUNK 1/4)

**Purpose**
- Ukrainian gettext catalog for NetworkManager.
- Maps English `msgid` strings to Ukrainian `msgstr` for daemon logs, `nmcli`/`nmtui` UI, policy prompts, validation errors, and crypto/VPN messaging.

**Important symbols/config**
- PO header metadata: project/versioning, translator/team, charset UTF-8, generator (`Lokalize`), revision dates.
- `Plural-Forms` is explicitly defined for Ukrainian (`nplurals=4` with custom rule).
- Uses gettext features: `msgctxt` (context-sensitive translations), `#, c-format` (printf-style placeholders), source references (`#:`) to exact C/policy files.

**Dependencies**
- GNU gettext PO/POT workflow (`xgettext`, `msgmerge`, `msgfmt`-style lifecycle).
- Tight coupling to NetworkManager source strings across many modules (`src/core`, `libnm-core`, `libnmc-*`, `nmcli`, `nmtui`, policy files).

**Integration role**
- Runtime localization layer for nearly all user-facing text: permissions/polkit actions, device/connection type labels, auth prompts, parser/validator failures, and crypto/certificate/key handling errors.
- Serves as a cross-module “string surface” that reflects behavior of config parsing and validation logic across the stack.

**Risks**
- Format-placeholder mismatch risk in translated `c-format` strings (`%s`, `%u`, `%d`, etc.) can break output or crash formatting paths.
- Terminology consistency risk across repeated concepts (device types, auth modes, routing, VPN secrets).
- Chunk is partial (1/4): some entries appear cut at boundaries, so any quality judgment must be finalized after full-file review.

**Study notes**
- Use source refs (`#:`) to jump from a translation to owning code path quickly.
- High-value audit targets in this chunk: Wi‑Fi security validation strings, WireGuard/VPN secrets flow, IP route/rule validation, plugin loading/crypto error paths.
- For QA, prioritize: placeholder parity, plural handling, and consistency of security-critical prompts/errors.
