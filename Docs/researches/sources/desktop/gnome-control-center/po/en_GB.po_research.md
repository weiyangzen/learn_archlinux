# Research: sources/desktop/gnome-control-center/po/en_GB.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/en_GB.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/en_GB.po/chunk-bc6bd36919d8-00001-of-00002_research.md` |
| 2 | 262144-318292 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/en_GB.po/chunk-bc6bd36919d8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bc6bd36919d8-00001-of-00002`

## CHUNK: `sources/desktop/gnome-control-center/po/en_GB.po` (bytes 0–262144)

### Purpose
This chunk is the British English gettext catalog for GNOME Control Center UI text. It maps source `msgid` strings to `msgstr` for `en_GB`, including spelling/style localization (for example `color`→`colour`, `airplane`→`aeroplane`, `trash`→`wastebasket`) while keeping functional UI semantics unchanged.

### Important symbols and configuration
- Header metadata defines catalog identity and workflow:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date: 2026-03-04`
  - `PO-Revision-Date: 2026-03-08`
  - `Language: en_GB`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- `#:` source references connect each string to concrete UI/code files (`.blp`, `.ui`, `.c`, `.desktop.in`, policy files).
- `msgctxt` disambiguates identical words by UI meaning (`"Search"` verb, printer status, rotation labels, etc.).
- `msgid_plural`/`msgstr[0|1]` handle counts (`%u permission(s)`, `%d network(s) deleted`).
- Many entries include:
  - `c-format` placeholders (`%s`, `%d`, `%u`, `%1$s`) that must remain structurally compatible.
  - Mnemonic markers (`_`) for keyboard accelerators.
  - Inline markup/entities (`<b>`, `<i>`, `<a href>`, `&amp;`) that must stay syntactically valid.

### Dependencies and integration role
- Depends on GNU gettext/intltool localization pipeline.
- Integrated across nearly all control-center panels (Apps, Network, Privacy, Power, Users, Printers, Sound, System, etc.), meaning this file is a cross-cutting UX surface.
- Works with GTK/libadwaita UI definitions (`.blp`, `.ui`) and C code paths where status/error text is emitted.

### Risks
- Placeholder or format-token drift can cause runtime format errors or broken messages.
- Mnemonic collisions/omissions (`_`) can reduce keyboard accessibility.
- Markup breakage in translated strings can render malformed UI labels.
- Terminology consistency risk across panels (especially privacy/security and network states).
- Since this is a partial chunk, later-file constraints or duplicate-resolution behavior may not be visible here.

### Study notes
- Treat this as a behavioral contract for user-facing text, not “just copy”: each string may be tied to logic, accessibility, or security messaging.
- For review/audit, prioritize:
  - `c-format` correctness,
  - plural/context correctness,
  - markup/escape integrity,
  - consistency of en_GB terminology across related settings panels.

### Chunk 2: `chunk-bc6bd36919d8-00002-of-00002`

## `sources/desktop/gnome-control-center/po/en_GB.po` (chunk `00002/00002`)

- **Purpose**: UK-English localisation catalog for GNOME Settings (`gnome-control-center`), mapping UI/source strings (`msgid`) to en_GB variants (`msgstr`) across multiple panels.
- **Chunk scope**: Covers strings for Users errors, Universal Access, Wacom, Wellbeing, WWAN/mobile networking, shell/app metadata, shortcuts dialog, and GVC audio labels.
- **Important i18n symbols/configuration**:
  - `msgctxt` used to disambiguate identical text in different UI contexts (for example cursor size labels, shortcuts dialog, network mode).
  - `msgid_plural`/`msgstr[0..]` used for count-dependent grammar (`%u tries`, `%d pixels`, `%u Inputs/Outputs`).
  - `#, c-format` marks format-string entries requiring placeholder fidelity (`%s`, `%u`, `%d`, `%1$u`).
  - Underscore mnemonics (`_Help`, `Co_lour`, etc.) define keyboard accelerators.
  - Translator comments enforce rules for search keywords with semicolon-separated terms and required trailing `;`.
- **Dependencies and coupling**:
  - Bound to gettext/libintl tooling and PO compilation (`msgfmt`).
  - Strongly coupled to referenced source files (`.c`, `.blp`, `.desktop.in`, `.gschema.xml`) listed in `#:` lines.
  - Depends on runtime locale selection and GNOME panel/shell code using these keys.
- **Integration role**:
  - Provides locale-specific UI text for accessibility, tablet input, wellbeing analytics, modem/SIM workflows, and shell chrome/CLI options.
  - Includes accessibility-facing narrative strings (screen-time chart descriptions), so translation quality affects assistive technology output, not just visuals.
- **Risks in this chunk**:
  - Placeholder or positional mismatch can cause runtime format warnings or broken text.
  - Mnemonic collisions/invalid accelerator placement may degrade keyboard navigation.
  - Terminology consistency risk across similar strings (`Unknown error` vs `Unknown Error`, `Cancelled` vs `Canceled` variants).
  - Search-term strings are fragile: changing separator rules can break discoverability.
  - Numeric/network-mode matrices (WWAN combinations) are high-volume and easy to desync from source additions.
- **Study notes**:
  - Treat this as a **data-contract file**: verify with `msgfmt --check` and placeholder parity checks before edits.
  - Review `msgctxt` entries first when reconciling duplicates.
  - For this chunk, prioritize QA on Universal Access and WWAN flows because they combine many plural, formatted, and state-sensitive strings.
