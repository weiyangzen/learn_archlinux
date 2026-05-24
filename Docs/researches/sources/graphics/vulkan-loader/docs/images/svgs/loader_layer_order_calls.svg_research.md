# Research: sources/graphics/vulkan-loader/docs/images/svgs/loader_layer_order_calls.svg

Source group: `group-021913-4f4eff93e2b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-loader/docs/images/svgs/loader_layer_order.svg`
- **Purpose:** Static architecture diagram showing layer categories around the Vulkan loader: application side, implicit/environment/application-enabled layer groups, loader core, and multiple drivers.
- **Important symbols/configuration:** Heavy use of `<defs>` with reusable `linearGradient`s (`Red-1`, `Green-3`, `Brown-4`, `Blue-2`, `Shine-2`) and many arrow `marker` IDs; three Inkscape layers (`Background`, `Arrows`, `Layer 1`); labeled blocks (`Application`, `Implicit Layers`, `Environment Enabled Layers`, `Application Enabled Explicit Layers`, `Loader`, `Driver`).
- **Dependencies:** Pure SVG/Inkscape asset (no runtime code); depends on SVG namespaces, `xlink` gradient references, and embedded vector logo groups reused multiple times.
- **Integration role:** Documentation source image (export hints to `loader_layer_order.png`) used to explain conceptual layer placement/order in Vulkan loader docs.
- **Risks:** Large duplicated geometry and many near-duplicate marker/gradient IDs make edits brittle; manual coordinate transforms can easily misalign arrows/text; generated IDs from Inkscape reduce maintainability for hand-editing.
- **Study notes:** Safest edits are in Inkscape layer view; keep marker IDs stable when adjusting arrows; after changes, re-export PNG and verify label/arrow alignment at doc display scale.

### `sources/graphics/vulkan-loader/docs/images/svgs/loader_layer_order_calls.svg`
- **Purpose:** Call-chain diagram of **overall layer ordering**: `Application -> Loader Trampoline -> Implicit Layers -> Environment Enabled Layers -> Application Enabled Explicit Layers -> Loader Terminator -> Driver(s)`.
- **Important symbols/configuration:** Horizontal call paths in `Layer 1` (`path5037-*` with arrow markers) plus fan-out from loader terminator to three driver blocks in `Background`; same gradient family and icon reuse pattern as the other SVG; explicit labels for trampoline/terminator clarify loader interception points.
- **Dependencies:** SVG-only doc asset with Inkscape metadata; relies on reusable defs and marker references for all directional flow arrows.
- **Integration role:** This is the figure used in loader documentation’s “Overall Layer Ordering” explanation, showing practical call traversal and driver dispatch/fan-out.
- **Risks:** Semantic meaning is encoded by relative positions and arrow directions (not machine-readable), so small coordinate edits can change interpretation; many repeated objects increase drift risk when updating one lane but not others.
- **Study notes:** When modifying, validate both logical flow order and arrow direction against docs text; check consistency between `Loader Trampoline`/`Loader Terminator` labels and the left-to-right path sequence; keep duplicated driver rows visually synchronized.

