# Research: sources/base-system/networkmanager/po/hu.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/hu.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/hu.po/chunk-37fa2e43e6e2-00001-of-00002_research.md` |
| 2 | 262144-502676 | `Docs/researches/chunks/sources/base-system/networkmanager/po/hu.po/chunk-37fa2e43e6e2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-37fa2e43e6e2-00001-of-00002`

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

### Chunk 2: `chunk-37fa2e43e6e2-00002-of-00002`

## `sources/base-system/networkmanager/po/hu.po` (chunk 2/2)

**Purpose**
- Hungarian gettext catalog for NetworkManager, mapping English `msgid` strings to Hungarian `msgstr`.
- This chunk mainly covers:
  - Long setting/property documentation strings from `src/libnmc-setting/settings-docs.h.in`.
  - User-facing CLI/TUI text for `nm-online`, `nmcli`, and `nmtui` (`usage`, prompts, errors, state labels).

**Important symbols / configuration**
- PO mechanics: `msgid`, `msgstr`, source references (`#:`), `c-format`, and plural entries (`msgid_plural` + `msgstr[0/1]`).
- Many `settings-docs.h.in` entries in this chunk are still untranslated (`msgstr ""`), while most `nmcli`/`nmtui` operational strings are translated.
- Embedded constants and modes in documentation strings are important compatibility anchors, e.g. `NM_SETTING_*`, `NM_TERNARY_*`, WireGuard, VLAN, Wi-Fi security modes, routing/policy options.

**Dependencies**
- Depends on gettext tooling/runtime (`msgfmt`, locale loading) and NetworkManager source string extraction.
- Tight coupling to referenced source modules: `libnmc-setting`, `nm-online`, `nmcli/*`, `nmtui/*`.
- Relies on placeholder correctness for runtime formatting (`%s`, `%d`, positional `%1$s`, etc.).

**Integration role**
- Controls Hungarian UX across documentation-like property descriptions and interactive command flows.
- Affects CLI stability for users/scripts expecting specific localized messages, especially `usage` and error output in `nmcli`.
- Serves as localization layer only; behavior comes from referenced C sources.

**Risks**
- Untranslated `msgstr ""` for many setting docs leads to mixed-language UX.
- Placeholder/order mistakes in `c-format` lines can cause runtime formatting errors or misleading output.
- Large, option-dense help text can drift from real command behavior when upstream options change.
- Terminology inconsistency across nmcli/nmtui sections can reduce usability.

**Study notes**
- Treat this as a localization artifact, not logic; verify behavior in referenced `.c`/`.h.in` files.
- Prioritize audit of:
  - `c-format` and plural forms.
  - Newly added settings help (especially networking/security/routing options).
  - Consistency between `nmcli` command syntax text and actual parser behavior.
