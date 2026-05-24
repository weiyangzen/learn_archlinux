# Research: sources/base-system/polkit/gettext/its/polkit.loc

Source group: `group-004333-56d0d5750877`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/polkit/gettext/its/polkit.its`

**Purpose**
Defines ITS 2.0 translation rules for Polkit policy XML so gettext tooling knows exactly which nodes are translatable.

**Important symbols/configuration**
- `its:rules` with `version="2.0"`: declares ITS rule set.
- `translateRule selector="//*" translate="no"`: default is **do not translate any element**.
- `translateRule selector="//action/description | //action/message" translate="yes"`: opt-in translation only for human-facing policy text fields.

**Dependencies**
- ITS 2.0 namespace: `http://www.w3.org/2005/11/its`.
- Consumed by gettext/itstool-style XML extraction flow.
- Assumes Polkit policy XML structure includes `action/description` and `action/message`.

**Integration role**
Acts as the extraction policy for `.policy` files (wired via `polkit.loc`), preventing accidental localization of identifiers/metadata while preserving user-visible authorization text.

**Risks**
- XPath coupling: if policy schema changes element names/paths, strings may stop being extracted.
- Overly strict default (`translate="no"` on all nodes) means any missed selector silently drops translatable text.
- Broad `//` search can match nested/unexpected `action` contexts if schema expands.

**Study notes**
- Verify this against current Polkit policy schema examples.
- Check gettext extraction logs for dropped or newly introduced fields.
- If new user-facing nodes are added, update selectors here first.

---

## `sources/base-system/polkit/gettext/its/polkit.loc`

**Purpose**
Maps files to the correct ITS ruleset by telling the locator which documents should use `polkit.its`.

**Important symbols/configuration**
- `locatingRule name="polkit policy" pattern="*.policy"`: targets Polkit policy files by filename pattern.
- `documentRule localName="policyconfig" target="polkit.its"`: only applies when XML root/local name is `policyconfig`, and then loads `polkit.its`.

**Dependencies**
- Locator mechanism used by XML gettext pipeline.
- Depends on `polkit.its` being discoverable at expected path.
- Depends on Polkit policy root element being `policyconfig`.

**Integration role**
Gatekeeper for rule application: ensures translation rules attach only to the intended XML document type among `*.policy` files.

**Risks**
- If root element changes from `policyconfig`, rules won’t apply even if filename matches.
- If file naming diverges from `*.policy`, localization may be skipped.
- Path/packaging mistakes can break `target="polkit.its"` resolution.

**Study notes**
- Validate real repository `.policy` files match both pattern and root element.
- Confirm build/install layout preserves relative reference to `polkit.its`.
- In mixed-policy repos, consider whether extra locating rules are needed for variant schemas.

