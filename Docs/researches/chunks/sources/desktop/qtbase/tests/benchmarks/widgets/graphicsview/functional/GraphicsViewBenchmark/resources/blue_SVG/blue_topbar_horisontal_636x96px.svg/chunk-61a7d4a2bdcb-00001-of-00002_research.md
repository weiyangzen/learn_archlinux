## `blue_topbar_horisontal_636x96px.svg` (chunk `61a7d4a2bdcb-00001-of-00002`)

- **Purpose**
  - This file is a decorative SVG asset (blue horizontal top bar, `636x96`) used by Qt’s Graphics View benchmark resources, likely to exercise realistic UI-like vector rendering in performance tests.

- **Important symbols / configuration seen in this chunk**
  - Root SVG config: `width="636px"`, `height="96px"`, `viewBox="0 0 636 96"`, SVG 1.1 + Adobe Illustrator export metadata.
  - Two early large paths (`SVGID_1_`, `SVGID_2_`) define the main bar shape and a lower highlight/shadow strip.
  - Very large sequence of `linearGradient` + `path` pairs (`SVGID_3_` through at least `SVGID_443` in this chunk), mostly blue-cyan stops (`#80E6FF`, `#2BD5FF`, `#28C4EB/#28C6ED`).
  - Repeated `gradientTransform="matrix(-1 0 0 1 265.7217 336.5049)"` and `gradientUnits="userSpaceOnUse"` indicate mirrored/reused geometric motifing.
  - Paths consistently fill via `fill="url(#SVGID_x_)"`, so ID integrity is critical.

- **Dependencies**
  - Requires SVG renderer support for: `linearGradient`, `stop`, `path`, `fill:url(#id)`, coordinate transforms, and SVG 1.1 parsing.
  - In Qt context, consumed by benchmark code/resource loading in `qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/...`.

- **Integration role**
  - Serves as a high-complexity vector workload asset: many small gradient-filled primitives increase paint/path/gradient overhead and are useful for comparing renderer performance or regressions.

- **Risks / caveats**
  - Generated, dense markup is hard to maintain manually.
  - Generic IDs (`SVGID_*`) can collide if this SVG is inlined into larger SVG/DOM contexts.
  - Legacy attributes (`enable-background`, DOCTYPE declaration) may be ignored or treated differently across renderers.
  - High primitive count can skew benchmarks toward gradient/path overhead rather than broader scene behavior.

- **Study notes**
  - This is only chunk 1/2; file ends mid-definition (`SVGID_443`), so full motif completion and possible additional elements are in chunk 2.
