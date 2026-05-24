# Research: sources/graphics/vulkan-loader/docs/images/svgs/function_instance_chain.svg

Source group: `group-021910-1c302f2dc1a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/docs/images/svgs/function_instance_chain.svg`

**Purpose**  
Visual documentation asset showing an instance-level Vulkan function dispatch chain. It depicts `vkFunction1..vkFunction4` flowing through `Application -> Loader Trampoline -> Layer A -> Layer B -> Loader Terminator -> Driver`, with arrows indicating both straight-through and fan-out paths.

**Important symbols/configuration**  
- Large `<defs>` block defines reusable arrow markers (`marker*`) and gradients (`Green-3`, `Red-9`, `Brown-8`, `Blue-6`, `Darken-9` plus many `linearGradient*` aliases).  
- Multiple labeled layers: `Background`, `Layer 1`, `arrows`.  
- Extensive Inkscape metadata/attributes (`inkscape:*`, `sodipodi:*`) indicate this is primarily edited in Inkscape.  
- Function nodes are repeated labeled text+rounded dashed rectangles (`vkFunction1`…`vkFunction4`) across each stage.

**Dependencies**  
- Depends on SVG rendering features: gradients, markers, transforms, and text layout.  
- Internal dependency graph is marker/gradient ID references (`marker-end:url(#...)`, `fill:url(#...)`, `xlink:href="#..."`).  
- No runtime code dependency; this is a static documentation artifact.

**Integration role**  
- Serves as explanatory diagram in Vulkan loader docs (`docs/images/svgs`), likely exported to PNG for published docs (`inkscape:export-filename` points to a PNG path).  
- Complements prose about loader/layer/driver dispatch behavior rather than implementing behavior itself.

**Risks**  
- Very high XML verbosity and many duplicated marker definitions make manual edits error-prone.  
- Refactoring IDs or deleting seemingly redundant defs can silently break arrows/gradients.  
- Inkscape-specific attributes reduce readability in non-Inkscape workflows and can create noisy diffs.

**Study notes**  
- Read this as a structural map: columns are pipeline stages, dashed function capsules are per-function entry points, arrows show forwarding and branching.  
- For code correlation, map stage labels to loader concepts (`trampoline`, `terminator`, layers, driver ICD dispatch) in adjacent documentation/source comments.

