# Research: sources/desktop/gnome-control-center/gettext/its/gnome-keybindings.loc

Source group: `group-010014-27400cfd530f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/gettext/its/gnome-keybindings.its`

**Purpose**
- Defines ITS/gettext extraction rules for GNOME keybindings XML so only intended fields are marked translatable and context/escaping behavior is controlled.

**Important symbols/config**
- `its:translateRule selector="/KeyListEntries" translate="no"`: container element itself is not a translatable string.
- `its:translateRule selector="/KeyListEntries/@name" translate="yes"`: root `name` attribute is extracted.
- `its:translateRule selector="//KeyListEntry" translate="yes"` and `//KeyListEntry/@description`: keybinding entry text and description attribute are extracted.
- `gt:contextRule ... contextPointer="@msgctxt"`: optional gettext context (`msgctxt`) comes from attribute when present.
- `gt:escapeRule selector="/KeyListEntries" escape="no"`: disables escaping for extracted strings from this document type.

**Dependencies**
- W3C ITS 2.0 namespace.
- GNU gettext ITS extensions namespace (`gt:*` rules).

**Integration role**
- Used by gettext tooling (via `.loc` file) when scanning keybindings XML; determines which messages land in POT/PO and how context/escaping is applied.

**Risks**
- Broad selectors like `//KeyListEntry` may capture unintended nested content if schema evolves.
- `escape="no"` can be risky if downstream consumers assume escaped content.
- Missing/incorrect `msgctxt` attributes can cause ambiguous translations.

**Study notes**
- Verify actual keybinding XML schema against these selectors.
- Confirm extraction pipeline never performs merge-back (comment indicates one-way consumption).

---

### `sources/desktop/gnome-control-center/gettext/its/gnome-keybindings.loc`

**Purpose**
- Locating rules that map matching XML documents to `gnome-keybindings.its`.

**Important symbols/config**
- `pattern="*.xml"`: applies to XML files.
- `documentRule localName="KeyListEntries" target="gnome-keybindings.its"`: only XML docs with root/local name `KeyListEntries` use this ITS profile.

**Dependencies**
- gettext locating-rules mechanism.
- `gnome-keybindings.its` in same ITS ruleset set.

**Integration role**
- Dispatcher layer: ensures the right ITS rules are selected automatically during extraction.

**Risks**
- Over-broad file pattern relies on `documentRule` correctness; malformed root names skip intended rules.
- Renaming root element without updating this file breaks extraction.

**Study notes**
- Check where this locating file is registered in build tooling (`xgettext`/intltool-equivalent config).

---

### `sources/desktop/gnome-control-center/gettext/its/sounds.its`

**Purpose**
- ITS translation rules for `sounds` XML documents.

**Important symbols/config**
- `translate="no"` on `/sounds`: root/container not translated.
- `translate="yes"` on `//name`: all `name` elements are translatable.

**Dependencies**
- W3C ITS 2.0 only (no gettext extension rules here).

**Integration role**
- Controls extraction of sound display names from sound config XML into translation catalogs.

**Risks**
- `//name` is very broad; any `name` element anywhere in the doc becomes translatable, including potentially non-UI names if schema grows.

**Study notes**
- Consider whether selector should be narrowed (e.g., path-constrained) if future schema adds technical `name` nodes.

---

### `sources/desktop/gnome-control-center/gettext/its/sounds.loc`

**Purpose**
- Locates XML documents that should use `sounds.its`.

**Important symbols/config**
- `pattern="*.xml"` plus `documentRule localName="sounds" target="sounds.its"`.

**Dependencies**
- gettext locating rules and `sounds.its`.

**Integration role**
- Routing file for extraction: if XML root/local name is `sounds`, apply sound-specific ITS rules.

**Risks**
- If root element changes from `sounds`, extraction silently stops for those files.
- Same general XML pattern means correctness depends on root-name gate.

**Study notes**
- Confirm all relevant sound metadata files use root `sounds` and are in extraction search paths.

