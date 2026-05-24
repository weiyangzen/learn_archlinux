# Research: sources/graphics/vulkan-loader/docs/images/svgs/loader_device_surface_chain.svg

Source group: `group-021912-8193acc9587e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/docs/images/svgs/loader_device_chain_loader.svg`

- **Purpose:** Diagram asset showing a linear device call chain: `Application -> Loader Trampoline -> Layer A -> Layer B -> Layer C -> Driver`.
- **Important symbols/configuration:** Uses many reusable `<defs>` entries (`marker*`, `Arrow1Lend*`, `linearGradient*`), two main layers (`layer2` background, `layer1` foreground), and connector paths (`path5037-*`) with `marker-end` arrows. Node labels are explicit text elements (`Application`, `Loader Trampoline`, `Layer A/B/C`, `Driver`).
- **Dependencies:** Pure SVG + Inkscape metadata (`inkscape:*`, `sodipodi:*`, `xlink`). No external image/font includes; everything is embedded.
- **Integration role:** Documentation illustration for Vulkan loader behavior, likely exported to PNG (export hint points to `loader_device_chain_loader.png`).
- **Risks:** Heavy duplication (repeated large logo/vector groups) makes manual edits error-prone; many auto-generated IDs reduce readability; hard-coded export paths reference an author-local filesystem.
- **Study notes:** Treat as generated artwork; safest edits are label text, connector geometry, and box positioning while preserving shared defs and marker references.

## `sources/graphics/vulkan-loader/docs/images/svgs/loader_device_surface_chain.svg`

- **Purpose:** Diagram for a device+surface-related dispatch chain. It extends the linear chain with an explicit `Loader Terminator` block before `Driver`.
- **Important symbols/configuration:** Same core structure as the prior file (`defs`, gradients, arrow markers, two layers), plus terminator-specific nodes (`Loader Terminator` red block around `x≈1062`) and a connector from terminator to driver (`path1537`).
- **Dependencies:** Same SVG/Inkscape stack; gradients linked via `xlink:href`; no external assets.
- **Integration role:** Doc figure for explaining where loader terminator participates in device surface paths, exported as `loader_device_surface_chain.png`.
- **Risks:** Large copy-pasted geometry and IDs across files can drift semantically (visual changes in one file not reflected in others); duplicated marker definitions increase maintenance overhead.
- **Study notes:** Compare against `loader_device_chain_loader.svg` to isolate terminator-specific additions; this file is effectively a variant template with one extra stage.

## `sources/graphics/vulkan-loader/docs/images/svgs/loader_instance_chain.svg`

- **Purpose:** Instance-chain diagram variant showing fan-out from loader terminator toward multiple driver targets (three driver boxes with branching arrows).
- **Important symbols/configuration:** Reuses prior chain blocks (`Application`, `Loader Trampoline`, `Layer A/B/C`, `Loader Terminator`) and adds multiple driver nodes (top/middle/bottom blue blocks). Branching is encoded by connector paths `path1535`, `path1537`, `path1539`.
- **Dependencies:** Same embedded SVG/Inkscape ecosystem with extensive defs and gradient reuse; no external references.
- **Integration role:** Documentation visual for instance-level dispatch behavior where calls appear to split across multiple drivers.
- **Risks:** Most complex of the three due to vertical branching and extra duplicated driver groups; high chance of accidental misalignment or broken marker references during edits.
- **Study notes:** Use this as the “fan-out” reference image; when updating chain semantics, verify arrow endpoints and label alignment first, since that carries the core meaning more than decorative vectors.

