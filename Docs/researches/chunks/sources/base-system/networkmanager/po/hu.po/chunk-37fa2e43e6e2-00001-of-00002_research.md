## `sources/base-system/networkmanager/po/hu.po` (CHUNK `00001/00002`)

- **Purpose**
  - Hungarian (`hu`) gettext catalog for NetworkManager UI/CLI/daemon text.
  - Maps upstream English `msgid` strings to Hungarian `msgstr` for user-facing output across policy prompts, runtime errors, connection/device labels, and `nmcli`/`nmtui` help.

- **Important symbols / configuration**
  - PO header metadata is present and meaningful:
    - `Language: hu`, `Plural-Forms: nplurals=2; plural=(n != 1);`
    - `POT-Creation-Date` and `PO-Revision-Date` (both 2022-10-12 in this chunk).
  - Many entries are `#, c-format` and require placeholder correctness (`%s`, `%u`, positional formats like `%2$u. %1$s`).
  - `msgctxt` appears (e.g., `"connection id fallback"`, `"long device name"`), so context-sensitive translation is used.
  - Source references (`#:`) span large portions of NetworkManager (`src/core`, `libnm-core`, `libnmc-setting`, `nmcli`, `nmtui`, policy files).

- **Dependencies**
  - GNU gettext toolchain (`.po` -> `.mo`) and runtime localization via libintl/gettext.
  - Tight coupling to upstream string keys from many C sources and policy templates; changes in code msgids drive churn here.

- **Integration role**
  - Central locale layer for Hungarian users:
    - authorization/polkit descriptions,
    - validation/error diagnostics,
    - connection type naming,
    - interactive prompts and docs in `nmcli`/`nmtui`.
  - Affects operator comprehension and troubleshooting quality, not networking logic itself.

- **Risks observed in this chunk**
  - High regression risk from placeholder mismatch in `c-format` strings (ordering/count/type).
  - Terminology consistency risk across many modules (e.g., slave/master wording, tunnel/security terms).
  - Some later `settings-docs.h.in` entries show empty `msgstr` in this chunk, implying untranslated/fallback-English docs for Hungarian users.

- **Study notes**
  - On full-file review, verify:
    - `msgfmt --check-format` clean,
    - no stale/fuzzy/untranslated critical runtime strings,
    - consistency for security/networking terms (WPA/WEP/802.1X/VPN/WireGuard).
  - Chunk 2 should be checked for continuation of long settings-doc entries and any additional untranslated blocks.
