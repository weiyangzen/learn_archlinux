### `sources/base-system/networkmanager/po/el.po` (Chunk `00001/00002`)

- **Purpose**
  - Greek (`Language: el`) gettext catalog for NetworkManager UI/CLI/runtime messages.
  - Localizes user-facing strings from many components: daemon, `nmcli`, `nmtui`, core validators, VPN/plugin loading, crypto errors, policykit actions, and setting docs/help text.

- **Important symbols/configuration**
  - PO header metadata:
    - `POT-Creation-Date: 2022-08-15`
    - `PO-Revision-Date: 2017-05-29`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
    - `X-Generator: Zanata 3.9.6`
  - Uses gettext constructs:
    - `msgid` / `msgstr`
    - `msgctxt` (e.g., `"connection id fallback"`, `"long device name"`)
    - `#, c-format` for format-string placeholders
    - `#, fuzzy` marks uncertain/stale translations.
  - Contains many untranslated entries (`msgstr ""`) and fuzzy carryovers, especially for newer features (WireGuard, OVS, MACsec, policy entries, modern validation messages).

- **Dependencies**
  - Runtime i18n stack: gettext/libintl loading `.mo` compiled from this `.po`.
  - Source string producers span modules under `src/core`, `src/libnm-*`, `src/libnmc-*`, `src/nmcli`, `src/nmtui`, plus `data/org.freedesktop.NetworkManager.policy.in.in`.
  - Tight coupling to exact `msgid` text from upstream POT templates.

- **Integration role**
  - Provides Greek localization for:
    - permission/policy prompts,
    - connection type names and state reasons,
    - validation and parser diagnostics (IP routes, MACs, tunnel settings, secrets),
    - interactive prompts in `nmcli`/`nmtui`,
    - long property documentation excerpts (`settings-docs.h.in`).
  - Acts as a cross-cutting UX layer across nearly all NetworkManager surfaces.

- **Risks observed in this chunk**
  - **Version drift risk:** translation revision is much older than POT date; likely incomplete coverage for newer NetworkManager features.
  - **Placeholder correctness risk:** fuzzy/legacy translations around `c-format` strings can cause mistranslation or placeholder mismatch risk if edited incorrectly.
  - **Terminology inconsistency risk:** mixed old/new wording across device types and errors may reduce clarity for Greek users.
  - **Partial-view caution:** this is chunk 1 of 2; final completeness/quality judgments require chunk 2.

- **Study notes**
  - Prioritize audit of:
    - all `#, fuzzy` entries,
    - empty `msgstr`,
    - `c-format`/`msgctxt` entries.
  - Validate placeholder parity (`%s`, `%u`, `%d`, positional formats) before any merge.
  - Use `msgfmt --check` and PO QA tooling to catch format/plural/context issues.
  - Given broad string coverage here, this file is high-impact for Greek UX correctness.
