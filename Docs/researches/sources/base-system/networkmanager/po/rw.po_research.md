# Research: sources/base-system/networkmanager/po/rw.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/rw.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/rw.po/chunk-98c44213a467-00001-of-00002_research.md` |
| 2 | 262144-390254 | `Docs/researches/chunks/sources/base-system/networkmanager/po/rw.po/chunk-98c44213a467-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-98c44213a467-00001-of-00002`

## `sources/base-system/networkmanager/po/rw.po` (chunk 1/2)

- **Purpose**
  - Kinyarwanda (`rw`) gettext catalog for NetworkManager UI/CLI/polkit strings.
  - Maps English `msgid` strings from many modules to localized `msgstr` text.

- **Important symbols/configuration**
  - PO header fields: `Project-Id-Version`, bug URL, `Language: rw`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Key PO mechanics present: `msgid`, `msgstr`, `msgctxt`, `#, c-format`, `#, fuzzy`, source references (`#: path:line`).
  - Metadata is clearly stale/incomplete in this chunk:
    - `PO-Revision-Date: 2005-03-31...` vs `POT-Creation-Date: 2022-08-15...`.
    - Broken header line `ULL NAME <EMAIL@ADDRESS>` (likely a malformed template remnant).
  - Large number of untranslated entries (`msgstr ""`) and fuzzy entries reusing generic text like `urusobe Ukwihuza`.

- **Dependencies**
  - Standard gettext toolchain (`xgettext/msgmerge/msgfmt`) for extraction/merge/compile.
  - Runtime consumers are broad: NetworkManager core daemon, `libnm*`, `nmcli`, `nmtui`, crypto helpers, VPN/plugin loaders, and polkit policy text.

- **Integration role**
  - User-facing localization layer for:
    - Policy authorization prompts.
    - Device/connection type labels (Ethernet, Wi-Fi, VLAN, WireGuard, OVS, etc.).
    - Validation/error diagnostics (IP parsing, MAC, routing rules, certs, keys, JSON, plugin loading).
    - Long interactive setting documentation used by CLI help/edit flows (`settings-docs.h.in` strings).

- **Risks**
  - Outdated catalog likely causes heavy English fallback and inconsistent UX for `rw` users.
  - `fuzzy`/generic mistranslations on security-sensitive prompts (auth/secrets/certs) can mislead.
  - Future translation edits must preserve format placeholders (`%s`, `%u`, `%d`) and context (`msgctxt`) to avoid runtime formatting issues.
  - Because chunk is partial (1/2), full coverage of remaining entries and plural handling quality cannot yet be assessed.

- **Study notes**
  - Highest-value review targets in this chunk:
    - Polkit permission strings.
    - Secret/authentication prompts.
    - Connection validation failures and networking error reasons.
    - Newer technologies (WireGuard, MACsec, MPTCP, OVS, SR-IOV) that likely postdate the 2005 translation base.

### Chunk 2: `chunk-98c44213a467-00002-of-00002`

## `sources/base-system/networkmanager/po/rw.po` (chunk `00002-of-00002`)

**Purpose**
- Kinyarwanda (`rw`) gettext catalog for NetworkManager user-facing text.
- This chunk is dominated by:
  - Long property descriptions from `src/libnmc-setting/settings-docs.h.in` (Wi-Fi/WireGuard/WEP/WPS/802.15.4/s390/etc.).
  - CLI/TUI strings from `nmcli`, `nmtui`, `nm-online`, and related modules (usage help, prompts, status/error messages).

**Important symbols/configuration in this chunk**
- Standard gettext structure: `msgid` (source string) and `msgstr` (translation).
- Many entries marked `#, fuzzy` and many `msgstr ""` are still untranslated/incomplete.
- `#, c-format` appears frequently: translated strings must preserve format placeholders (`%s`, `%d`, `%u`, `%lld`, `%zd`, positional forms like `%1$s`).
- Plural handling present via `msgid_plural` + `msgstr[0]` / `msgstr[1]`.
- Context disambiguation present via `msgctxt` (for terms like Wi-Fi/security labels).
- Obsolete historical entries exist at the end (`#~ ...`), indicating deprecated strings retained in PO history.

**Dependencies and linkage**
- Depends on gettext toolchain and locale loading (`rw` locale) at runtime.
- Source references (`#:`) tie each string to upstream C files such as:
  - `src/nmcli/*.c`
  - `src/nmtui/*.c`
  - `src/libnmc-setting/settings-docs.h.in`
- Integration depends on upstream msgid stability; changes in source strings invalidate old translations.

**Integration role**
- Provides localization coverage for:
  - Command usage/help and argument validation in `nmcli`.
  - Interactive editor/menu text in `nmcli` connection editor.
  - Terminal UI labels/actions in `nmtui`.
  - Network status/error output (`nm-online`, `general`, `device`, `connection` flows).
- Directly affects operator usability and safety when performing networking actions in Kinyarwanda.

**Risks**
- High untranslated surface in this chunk (`msgstr ""`) likely causes English fallback and mixed-language UX.
- `fuzzy` entries may be outdated or semantically wrong, especially for security-sensitive settings (WPA/WEP/PMF/FILS/WireGuard routing behavior).
- `c-format` mismatch risk can cause runtime formatting issues if placeholders are altered in translation.
- Long technical descriptions increase risk of truncation/ambiguity if translated imprecisely.

**Study notes**
- Priority QA targets: `#, fuzzy` + `#, c-format` entries first.
- Validate with `msgfmt --check` and placeholder-focused review.
- Pay extra attention to:
  - Option names/keywords that must remain literal (`nmcli` commands/flags).
  - Security and routing semantics in `settings-docs.h.in` strings.
- Obsolete `#~` block is informational history; not active at runtime.
