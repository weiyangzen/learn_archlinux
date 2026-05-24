# Research: sources/base-system/systemd/po/its/polkit.loc

Source group: `group-008568-3e5b1ad1c2f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/po/its/polkit.its`

- Purpose: Defines ITS 2.0 translation rules for Polkit policy XML so localization tooling knows which XML nodes are translatable.
- Important symbols/configuration:
  - `<its:rules ... version="2.0">`: declares ITS ruleset.
  - `<its:translateRule selector="//*" translate="no"/>`: default deny; nothing is translated unless explicitly enabled.
  - `<its:translateRule selector="//action/description | //action/message" translate="yes"/>`: only `action/description` and `action/message` are marked for translation.
- Dependencies:
  - ITS namespace `http://www.w3.org/2005/11/its`.
  - Consumed by gettext/itstool-style extraction pipelines via locating rules.
- Integration role:
  - Works with `polkit.loc` to attach these rules to `*.policy` files in the source tree.
  - Prevents accidental extraction of non-user-facing XML content.
- Risks/maintenance concerns:
  - If Polkit schema adds new user-visible elements, they will be missed unless selector is updated.
  - XPath specificity (`//action/...`) assumes stable XML structure; structural changes can silently reduce translation coverage.
- Study notes:
  - Default-`no` then explicit-`yes` is a conservative pattern minimizing i18n noise.
  - The union XPath (`|`) keeps rule count small and clear.

### `sources/base-system/systemd/po/its/polkit.loc`

- Purpose: Maps file patterns to ITS rules so matching Polkit policy files are processed with `polkit.its`.
- Important symbols/configuration:
  - `<locatingRule name="polkit policy" pattern="*.policy">`: applies to files ending in `.policy`.
  - `<documentRule localName="policyconfig" target="polkit.its"/>`: only documents whose root/local name is `policyconfig` use the target ITS file.
- Dependencies:
  - References `polkit.its` by target name/path.
  - Relies on locating-rule support in the i18n extraction toolchain.
- Integration role:
  - Entry point that activates the translation selectors for relevant policy documents.
  - Acts as schema guard: avoids applying Polkit ITS rules to unrelated `.policy` XML with different roots.
- Risks/maintenance concerns:
  - If root element changes from `policyconfig`, rules stop applying.
  - Broad `*.policy` pattern may match unrelated files, though `localName` check mitigates this.
- Study notes:
  - Separation of concerns: `.loc` decides “where to apply”, `.its` decides “what to translate”.
  - This pairing is typical for XML-based gettext extraction in mixed-source trees.

