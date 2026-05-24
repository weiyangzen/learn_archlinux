# Research: sources/graphics/wayland/doc/publican/xsl/protocol-interfaces-to-docbook.xsl

Source group: `group-022258-ce619c8544bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland/doc/publican/xsl/doxygen-to-publican.xsl`

**Purpose**
Transforms Doxygen XML into DocBook/Publican-oriented sections: class/struct-style compounds plus a synthesized “Functions” section from file-level members.

**Important symbols / configuration**
- Global param: `which`  
  Used as ID prefix (`{$which}-...`) for generated `section`, `varlistentry`, and `linkend` targets.
- Root template:
  - Emits non-file/dir compounds first.
  - Emits `<section id="{$which}-Functions">` and processes file `sectiondef`.
- Filtering logic in `sectiondef`:
  - Includes public functions where either non-static or declared in header-like bodyfile suffix `.h`.
  - Includes non-function members only if `briefdescription` is non-empty.
- Specialized formatting templates:
  - `parameterlist`/`parameteritem` -> `variablelist`.
  - `simplesect` kinds (`return`, `see`, `since`, `note`) mapped to DocBook-like structures/text.
  - `ref` -> internal link with prefixed `linkend`.
  - `detaileddescription/para` forces explicit `<para>` emission.

**Dependencies**
- Input schema assumptions: Doxygen XML nodes (`compounddef`, `memberdef`, `sectiondef`, `briefdescription`, `detaileddescription`, etc.).
- Output target assumptions: DocBook/Publican consumers expect `section`, `variablelist`, `synopsis`, etc.
- Relies on consistent `@id`, `@refid`, and optional `location/@bodyfile`.

**Integration role**
Likely part of Wayland docs build pipeline converting API reference XML into Publican-ready DocBook fragments; ID prefixing (`which`) helps avoid collisions across merged documents.

**Risks / edge cases**
- Header detection via suffix substring is brittle (hardcoded `.h`, simple string slicing).
- Template ordering for `arg`-like specializations is not relevant here, but for this file `detaileddescription/para` behavior constrains nesting and representation of return/see blocks.
- If `which` is empty/non-unique, cross-reference collisions can occur.
- `briefdescription` flattened with `value-of` can lose inline markup.
- “See also/Since” emitted as plain text snippets, not richer structured blocks.

**Study notes**
- Key behavior is in `sectiondef` selection expression and ID conventions.
- This stylesheet is intentionally pragmatic: favors robust extraction over perfect semantic formatting.
- Good candidate for regression tests around function inclusion/exclusion and cross-link integrity.

---

## `sources/graphics/wayland/doc/publican/xsl/merge-mapcoords.xsl`

**Purpose**
Merges external image map coordinate data (`.map`) into DocBook `areaspec` blocks for callout-enabled images, replacing placeholder/sourced areas.

**Important symbols / configuration**
- Param: `basedir`  
  Base path used to load map files via `document(concat($basedir, '/', $mapfile))`.
- Root template injects DocBook 4.5 chapter DOCTYPE + `Wayland.ent` entity include.
- Identity transform (`@*|node()`) preserves default structure.
- `area` template suppresses existing areas globally.
- `areaspec[area][name(..)='imageobjectco']`:
  - Computes `pngfile` from sibling `imageobject/imagedata/@fileref`.
  - Derives `mapfile` by changing extension to `.map`.
  - For each original `area`, uses custom `@x_steal` token to find matching HTML-map `<area href=...>` in loaded map doc.
  - Emits new `area` with copied `id`, `linkends`, and imported `coords`; otherwise inserts warning comment.

**Dependencies**
- Input DocBook with `imageobjectco/areaspec/area` and custom attribute `x_steal`.
- External `.map` files present and parseable as XML/HTML enough for XPath `//area`.
- DocBook toolchain tolerating injected DOCTYPE/entity block.

**Integration role**
Acts as a post-processing merge step in documentation builds where clickable hotspot coordinates are authored externally (likely generated from image map tooling) and then injected into canonical DocBook sources.

**Risks / edge cases**
- `document()` path and relative file naming are fragile; missing file yields missing matches.
- Assumes image extension length of 3 chars before replacement logic (`string-length($pngfile)-3`), effectively tuned for `.png`; other extensions may break.
- Global suppression of `area` means unmatched entries vanish except warning comments.
- Uses custom nonstandard attribute `x_steal`; upstream schema/tool changes can silently break mapping.

**Study notes**
- Core invariant: each source `area` must have `x_steal` that matches a map `<area href>`.
- Verify build logs/output for inserted warning comments; they are the primary failure signal.
- Modernization target: extension handling and explicit failure reporting.

---

## `sources/graphics/wayland/doc/publican/xsl/protocol-interfaces-to-docbook.xsl`

**Purpose**
Generates a concise “Interfaces” summary section from Wayland protocol XML, listing interface names and one-line summaries with links.

**Important symbols / configuration**
- Root template emits DocBook 4.5 appendix DOCTYPE with `Wayland.ent`.
- Emits `<section id="sect-Protocol-Interfaces">` with static explanatory prose.
- Applies templates to `protocol/interface` into a `variablelist`.
- `interface` template:
  - `term` links to `protocol-spec-{@name}`.
  - `simpara` pulls `description/@summary`.

**Dependencies**
- Input expected in Wayland protocol XML format with `<protocol><interface ...><description summary=...`.
- Link targets must exist in the full protocol spec output (produced by companion stylesheet).

**Integration role**
Companion “index-like” fragment that complements full protocol spec docs, enabling quick navigation to detailed interface sections.

**Risks / edge cases**
- Missing `description/@summary` yields empty summary text.
- Hardcoded link convention (`protocol-spec-*`) must stay aligned with detailed spec generator IDs.
- Fixed prose may drift from actual protocol evolution.

**Study notes**
- Very small, stable transform; main coupling is ID contract with `protocol-to-docbook.xsl`.
- Useful to test with interfaces lacking summary to confirm acceptable rendering.

---

## `sources/graphics/wayland/doc/publican/xsl/protocol-to-docbook.xsl`

**Purpose**
Primary transform from Wayland protocol XML to detailed DocBook appendix: interfaces, requests/events, enums, args, cross-references, and descriptive paragraphs.

**Important symbols / configuration**
- Root emits DocBook 4.5 appendix DOCTYPE and wraps output in `<appendix id="appe-Wayland-Protocol">`.
- Named template `break`:
  - Splits text blocks by double newline into multiple `<para>` nodes recursively.
- `copyright` -> `literallayout`.
- `interface` -> section `id="protocol-spec-{@name}"`, with optional summary and subsections for requests/events/enums.
- `request|event` -> section ID pattern `protocol-spec-{interface}-{request|event}-{name}`; includes argument variablelist and body description.
- `enum` -> section ID `protocol-spec-{interface}-enum-{name}` with bitfield marker and entries.
- `arg` handling has specialized templates:
  - Generic arg: type + summary.
  - Object/new_id with `@interface`: link to referenced interface section.
  - `@enum`: link to enum target; supports qualified `iface.enum` and local enum names.
- `entry` -> enum value list entries.

**Dependencies**
- Wayland protocol XML schema (interfaces/requests/events/enums/args/descriptions).
- ID conventions shared with other docs (notably interfaces summary stylesheet).
- DocBook/Publican pipeline expecting generated section/variablelist structures.

**Integration role**
Core documentation generator for protocol reference; likely consumed alongside API docs and interface summary in unified Wayland manual/book.

**Risks / edge cases**
- `break` uses raw string handling; complex inline markup in descriptions may be flattened/lost depending on source node coercion.
- Template specificity/order is critical for `arg` variants; future template additions can accidentally shadow behavior.
- Link ID coupling is strict; naming convention changes in protocol XML or companion stylesheets break navigation.
- `disable-output-escaping` for DOCTYPE/copyright content depends on processor behavior.
- `@bitfield` check treats presence as true, regardless of value semantics.

**Study notes**
- This file defines the canonical cross-reference grammar (`protocol-spec-*` IDs).
- Highest-value tests: enum-link resolution (`iface.enum` vs local enum), object/new_id link generation, and paragraph splitting fidelity for multi-paragraph descriptions.
- If migrating to XSLT 2.0+, text splitting and robust markup preservation are prime improvement areas.

