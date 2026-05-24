# Research: sources/input/fcitx5/data/icon/scalable/apps/org.fcitx.Fcitx5.svg

Source group: `group-022551-9a56613046ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/data/icon/scalable/apps/fcitx.svg`

- **Purpose**
  - Primary scalable application icon asset for Fcitx in the icon theme tree (`scalable/apps`), intended for runtime/icon-cache rendering at multiple sizes.

- **Important symbols / configuration**
  - Root SVG is `128x128`, authored with old Inkscape metadata (`inkscape:version="0.48.4"`), includes editor-specific namespaces/`sodipodi` blocks.
  - Heavy `<defs>` section with many `linearGradient`/`radialGradient` IDs, extensive `gradientTransform` usage, and `clipPath` (`clipPath4508`, `clipPath4508-5`).
  - Main drawing is under `<g id="g3360">` with many `<path>` elements using gradient fills and strokes for a shaded mascot-like icon.
  - Contains significant duplicated gradient definitions (same base gradients re-referenced with near-identical transforms).

- **Dependencies**
  - Depends on SVG-capable icon rendering stack (e.g., librsvg/Qt SVG backend used by desktop environments).
  - No code/runtime logic dependency; it is a static asset consumed by packaging/icon-theme indexing.

- **Integration role**
  - Serves the legacy/non-reverse-DNS icon name (`fcitx`) for app launchers, menus, and desktop files expecting that icon key.

- **Risks**
  - Very large/verbose SVG with repeated defs increases maintenance cost and merge noise.
  - Duplicate IDs would conflict if this SVG were inlined into another SVG/HTML document.
  - No `<title>`/`<desc>` accessibility metadata for assistive tooling.
  - Old editor metadata suggests potential style drift if edited with modern SVG optimizers.

- **Study notes**
  - Candidate for lossless optimization (`svgo`/manual dedupe of repeated gradients) if byte-for-byte compatibility is not required.
  - Keep path/gradient IDs stable if downstream tools/tests reference them.

---

## `sources/input/fcitx5/data/icon/scalable/apps/org.fcitx.Fcitx5.svg`

- **Purpose**
  - Same icon artwork under reverse-DNS naming convention, matching modern desktop/app ID patterns (`org.fcitx.Fcitx5`).

- **Important symbols / configuration**
  - Structure, metadata style, `<defs>` complexity, clip paths, and path composition match the `fcitx.svg` file in the provided content.
  - Same 128x128 root and Inkscape-authored gradient-heavy vector construction.

- **Dependencies**
  - Same as above: static SVG asset rendered by system icon infrastructure; no executable logic dependencies.

- **Integration role**
  - Provides icon lookup compatibility for components that request `org.fcitx.Fcitx5` specifically (desktop entries, portals, packaging conventions).

- **Risks**
  - Apparent full duplication of a large SVG means dual-file maintenance burden (easy to drift if one is edited).
  - Same ID-collision/accessibility/verbosity risks as `fcitx.svg`.

- **Study notes**
  - If project policy allows, consider deduplication strategy (symlink or generated copy in build/install step) to avoid divergence.
  - If both files must remain separate, add a maintenance note/check to ensure they stay synchronized.

