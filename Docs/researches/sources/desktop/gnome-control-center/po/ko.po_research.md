# Research: sources/desktop/gnome-control-center/po/ko.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/ko.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ko.po/chunk-89a3ae462ced-00001-of-00002_research.md` |
| 2 | 262144-340068 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ko.po/chunk-89a3ae462ced-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-89a3ae462ced-00001-of-00002`

## CHUNK Notes — `sources/desktop/gnome-control-center/po/ko.po` (bytes 0–262144)

### Purpose
Korean localization catalog for `gnome-control-center` using GNU gettext PO format.  
This chunk covers header metadata, translator glossary/rules, and a large set of UI strings across many Settings panels (Apps, Display, Network, Privacy, Power, Printers, Users, etc.).

### Important symbols/configuration
- **PO header fields**: `Project-Id-Version`, bug URL, `POT-Creation-Date`, `PO-Revision-Date`, `Language: ko`, `Plural-Forms: nplurals=1; plural=0;`.
- **Translator policy block (comments)**:
  - Terminology normalization (e.g., Airplane Mode, input source, night light, VPN form, tablet distinctions).
  - Search-keyword rule: keep `msgid`/`msgstr` keyword pairs separated by `;`.
- **UI/format-sensitive constructs**:
  - Mnemonics: `_` markers in labels (e.g., `_Cancel`).
  - `msgctxt` for disambiguation (e.g., security, rotation, profile quality).
  - Plurals via `msgid_plural` + `msgstr[0]` (Korean single plural form).
  - Format placeholders: `%s`, `%d`, `%u`, `%1$s`, `%2$s`, `%.2lf`, and escaped percent `%%`.
  - Embedded markup/entities in strings: `<a href=...>`, `<b>...</b>`, `&amp;`.
  - Source references map each message to `.c`, `.blp`, `.ui`, `.desktop.in`, `.xml.in`.

### Dependencies and integration role
- Integrates with gettext/i18n pipeline for GNOME Settings.
- Tightly coupled to source UI definitions and runtime messages from multiple modules/panels.
- Reflects subsystem-facing UX text for components like NetworkManager, VPN/WireGuard, CUPS printing, Thunderbolt/boltd, firmware security, remote desktop, etc.

### Risks
- **High regression risk** if placeholders, mnemonics, or markup are altered incorrectly.
- **Search keyword integrity risk** if semicolon structure changes.
- **Terminology consistency risk** across many domains (security/networking/hardware).
- **Observed potential QA hotspots in this chunk**: occasional awkward/duplicated fragments and wording inconsistencies; these should be validated against upstream English intent.
- **Chunk is incomplete**: ends mid-entry (`cc-fingerprint-dialog.c` message truncated), so final correctness requires chunk 2.

### Study notes
- Prioritize QA on:
  - Placeholder fidelity and plural correctness.
  - Mnemonic collisions in the same dialog.
  - Security/network terms and policy-sensitive wording.
  - Search keyword rows (`*.desktop.in`) for delimiter/coverage correctness.
- When reviewing chunk 2, continue from the truncated fingerprint-dialog message and verify no split-entry corruption at the boundary.

### Chunk 2: `chunk-89a3ae462ced-00002-of-00002`

## `sources/desktop/gnome-control-center/po/ko.po` (chunk `89a3ae462ced-00002-of-00002`)

- **Purpose**
  - Korean localization catalog for GNOME Control Center, covering user management, accessibility, Wacom, wellbeing, WWAN/mobile networking, shell/app metadata, and some subproject audio strings.
  - This chunk is the later portion of the `.po` file and includes active plus obsolete (`#~`) translations.

- **Important symbols/configuration in this chunk**
  - Gettext primitives: `msgid`, `msgstr`, `msgctxt`, `msgid_plural`, `msgstr[0]`.
  - Format-sensitive entries marked `#, c-format` (must preserve placeholders like `%s`, `%u`, `%1$u`).
  - UI accelerator markers (`_`) in translated labels must stay valid and non-conflicting per dialog/page.
  - Translator constraints for search keywords in `.desktop.in` entries: semicolon-separated list must end with `;` and semicolons must not be localized.
  - Obsolete translations are retained as `#~` history and are not currently active at runtime.

- **Dependencies and linkage**
  - Strings are linked to many source/UI files via references (e.g., `*.c`, `*.blp`, `*.desktop.in`, `*.gschema.xml`, `*.policy.in`).
  - Runtime integration depends on GNOME i18n/gettext loading and panel code consuming these keys.
  - Cross-module coupling is visible through shared UI wording (Users, Universal Access, WWAN, shell metadata/help, GVC audio).

- **Integration role**
  - Provides end-user Korean text for system settings workflows: authentication, fingerprint enrollment, password quality hints, accessibility toggles, SIM unlock/network modes, and panel discovery via search terms.
  - Also localizes accessibility narration text and chart descriptions in wellbeing views, which affects usability and assistive-tech clarity.

- **Risks observed in this chunk**
  - Potential semantic mismatch: `msgid "2G, 4G, 5G (Preferred)"` is translated as `3G, 4G, 5G (기본값)` in one entry.
  - Typo risk: `잘못된 압호를 입력했습니다.` appears where `암호` is expected.
  - Placeholder safety risk across many `c-format` lines; any placeholder loss/reordering break can cause runtime formatting issues.
  - Terminology consistency risk across domains (`Zoom`/`Reduced Motion`/`screen limits`, WWAN vocabulary, tablet terms) may affect UX clarity.
  - Search-term quality risk: duplicated/awkward keywords can reduce discoverability relevance.

- **Study notes**
  - Prioritize QA on high-impact flows in this chunk: Users auth/fingerprint, WWAN SIM unlock/network mode, accessibility settings labels.
  - Run automated checks (`msgfmt --check-format`) plus targeted linguistic review for:
    - placeholder/index preservation,
    - accelerator collisions,
    - domain-specific correctness (network mode combinations, security/policy messages).
  - Treat obsolete `#~` entries as historical context only; avoid reviewing them as active regressions unless reintroduced.
