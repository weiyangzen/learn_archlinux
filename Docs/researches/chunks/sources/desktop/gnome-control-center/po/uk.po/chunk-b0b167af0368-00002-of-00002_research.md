## `sources/desktop/gnome-control-center/po/uk.po` (chunk `262144-478578`)

**Purpose**
- Ukrainian gettext catalog entries for GNOME Control Center (`gnome-settings`) UI text.
- This chunk mainly covers panels under `system`, `universal-access`, `wacom`, `wellbeing`, `wwan`, plus shell/app metadata and legacy obsolete entries (`#~`).

**Important symbols/configuration**
- Core PO structures: `msgid`/`msgstr`, `msgctxt`, `msgid_plural` + `msgstr[0..3]`, `#, c-format`.
- Keyboard mnemonics via `_` in labels (for accelerators), e.g. `_About`, `_Language`.
- Format placeholders that must stay structurally intact: `%s`, `%d`, `%u`, `%um`, `%uh`, `%<PRIX64>`.
- Search keyword entries in `.desktop.in` explicitly require semicolon-separated lists with trailing `;`.
- Translator comments encode constraints (do-not-localize semicolons, architecture labels, date/time format semantics).

**Dependencies**
- Consumed by GNU gettext/libintl at runtime.
- Bound to source strings from `.blp`, `.c`, `.desktop.in`, `.policy.in(.in)`, `.gschema.xml`, `.metainfo.xml`.
- Correctness depends on exact placeholder parity, context (`msgctxt`), and plural-form handling for Ukrainian.

**Integration role**
- Provides localized UX across many GNOME Settings subsystems: account/security flows, remote desktop/SSH, accessibility, modem/SIM management, and shell-level menus/help/search.
- Supports discoverability through localized search terms in desktop metadata.

**Risks observed in this chunk**
- Placeholder/format drift risk in many `c-format` strings (high impact if broken).
- Accelerator conflicts risk (`_` markers) across translated labels in the same dialog/page.
- Search term quality risk: mixed EN+UK lists are intentional, but malformed tokenization/trailing semicolon errors would hurt panel search.
- Terminology/quality inconsistencies visible in some entries (potential localization QA issues), and a large `#~` obsolete tail indicates translation-history churn that can hide stale phrasing.

**Study notes**
- Prioritize automated checks: `msgfmt --check --check-format` and plural validation.
- Manually review high-risk clusters: authentication/password prompts, SIM unlock flows, and accessibility options where wording precision matters.
- Spot-check mnemonic uniqueness per page and semantic fidelity for short status labels (`Registered`, `Denied`, `No Data`, etc.).

