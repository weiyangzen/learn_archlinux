# Research: sources/virtualization-containers/libvirt/po/its/polkit.loc

Source group: `group-029570-fe51a19ebeee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/po/its/polkit.its`

- **Purpose**: Defines ITS 2.0 translation rules for polkit policy XML so gettext tooling knows exactly which XML nodes are translatable.
- **Important symbols/configuration**:
  - `xmlns:its="http://www.w3.org/2005/11/its"` and `version="2.0"`: declares ITS namespace/version.
  - `translateRule selector="//*" translate="no"`: default deny; nothing is translatable unless explicitly allowed.
  - `translateRule selector="//action/description | //action/message" translate="yes"`: only `<description>` and `<message>` inside `<action>` are extracted/translated.
- **Dependencies**:
  - ITS-aware localization tooling (typically gettext ITS integration such as `itstool` workflows).
  - Polkit policy XML structure using `action/description` and `action/message`.
- **Integration role**: Acts as the extraction policy referenced by localization locating rules (`polkit.loc`) for `*.policy` files.
- **Risks**:
  - If polkit schema evolves (new user-facing nodes), strings may be missed because default is `translate="no"`.
  - XPath selectors are broad (`//action/...`); unexpected matches could occur in nonstandard XML layouts.
- **Study notes**:
  - This is a conservative i18n strategy: explicit allowlist minimizes accidental translation of IDs/metadata.
  - Verify with sample `.policy` files that all user-visible prompts are covered.

## `sources/virtualization-containers/libvirt/po/its/polkit.loc`

- **Purpose**: Maps files and document roots to the ITS ruleset so localization tooling applies `polkit.its` only to relevant policy files.
- **Important symbols/configuration**:
  - `locatingRule name="polkit policy" pattern="*.policy"`: applies to files matching `.policy`.
  - `documentRule localName="policyconfig" target="polkit.its"`: for XML docs rooted at `<policyconfig>`, use `polkit.its`.
- **Dependencies**:
  - ITS locating-rule consumer in the i18n pipeline.
  - `.policy` files with root element `policyconfig`.
  - Co-located `polkit.its` target path resolution.
- **Integration role**: Entry-point filter/dispatcher connecting filesystem patterns + XML root validation to the actual translation rules.
- **Risks**:
  - Non-matching root element names will bypass the ITS rules even if filename matches.
  - Renaming/moving `polkit.its` without updating `target` breaks extraction.
- **Study notes**:
  - Two-stage gating (glob + root element) reduces false positives.
  - Useful place to extend support if additional policy-like XML formats appear.

