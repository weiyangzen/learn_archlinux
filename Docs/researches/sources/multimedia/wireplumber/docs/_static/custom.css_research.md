# Research: sources/multimedia/wireplumber/docs/_static/custom.css

Source group: `group-026344-543e39b29c04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/docs/_static/custom.css`

**Purpose**
- Overrides/extends default Sphinx theme styling (likely ReadTheDocs theme) for WirePlumber docs.
- Focuses on documentation readability: full-width content, cleaner API signature spacing, graph/badge spacing.

**Important selectors / configuration**
- `.wy-nav-content { max-width: none; }`: removes content width cap so docs use full window width.
- `.rst-content .sig-name .n`: styles function name tokens (`color: #000`, left padding).
- `.rst-content .sig-paren`: adds spacing around signature parentheses.
- `.rst-content .sig span.p+span.n`: inserts space between pointer `*` token and variable names in rendered signatures.
- `.rst-content .sig-name+.pre`: spacing between macro name and macro body in API docs.
- `.rst-content .sig.sig-object.cpp`: workaround spacing for GObject properties mis-rendered with C++ signature classes.
- `div.graphviz`: vertical padding around rendered Graphviz diagrams.
- `img+img`: horizontal spacing between adjacent images/badges.

**Dependencies**
- Depends on HTML/CSS class structure emitted by Sphinx/docutils/Pygments and theme classes like `.wy-nav-content`, `.rst-content`, `.sig-*`.
- Implicitly depends on extension output conventions (e.g., Graphviz blocks as `div.graphviz`).

**Integration role**
- Loaded as a docs static asset; acts as a presentation-layer patch over generated reference docs.
- Bridges formatting gaps in auto-generated C/GObject API signatures without changing source comments or generators.

**Risks**
- Fragile against Sphinx/theme upgrades: class names or token structure changes can silently break spacing hacks.
- Global selectors like `img+img` may affect non-badge images unintentionally.
- `max-width: none` can reduce readability on very wide displays.

**Study notes**
- If docs styling regresses, inspect generated HTML for selector drift first.
- Consider scoping broad rules (e.g., badge spacing) to specific containers to reduce side effects.
- Keep these as documented “theme compatibility patches” with version notes when upgrading doc toolchain.

