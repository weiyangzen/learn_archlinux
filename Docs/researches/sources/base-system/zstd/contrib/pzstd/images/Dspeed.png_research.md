# Research: sources/base-system/zstd/contrib/pzstd/images/Dspeed.png

Source group: `group-009570-4c71c2e5070e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/contrib/pzstd/images/Cspeed.png`

- **Purpose**
  - Static benchmark chart image used in `pzstd` README to show **compression speed vs ratio** comparisons.

- **Important symbols/configuration**
  - No code symbols (binary PNG asset).
  - Referenced from README alt/title: `"Compression Speed vs Ratio"`.
  - File characteristics: PNG RGBA, `1228x869`, ~`69K`.

- **Dependencies**
  - Depends on Markdown rendering in `sources/base-system/zstd/contrib/pzstd/README.md`.
  - Depends on relative path correctness: `images/Cspeed.png`.

- **Integration role**
  - Documentation-only artifact in the **Benchmarks** table.
  - Supports claims tied to README’s benchmark setup (4 threads, Silesia corpus, min of 2 runs).

- **Risks**
  - Can become stale as `zstd/pzstd`, compiler, CPU, and benchmark methodology evolve.
  - Not machine-readable/reproducible by itself (no embedded procedure/data points in image).
  - Broken relative path would silently degrade docs quality.

- **Study notes**
  - Treat as historical visual evidence, not current truth.
  - Pair with README benchmark text and rerun benchmarks for current performance conclusions.

---

### FILE: `sources/base-system/zstd/contrib/pzstd/images/Dspeed.png`

- **Purpose**
  - Static benchmark chart image used in `pzstd` README to show **decompression speed** comparisons.

- **Important symbols/configuration**
  - No code symbols (binary PNG asset).
  - Referenced from README alt/title: `"Decompression Speed"`.
  - File characteristics: PNG RGBA, `752x452`, ~`26K`.

- **Dependencies**
  - Depends on Markdown rendering in `sources/base-system/zstd/contrib/pzstd/README.md`.
  - Depends on relative path correctness: `images/Dspeed.png`.

- **Integration role**
  - Documentation-only artifact paired with `Cspeed.png` in the benchmark comparison table.

- **Risks**
  - Same staleness/provenance risk as `Cspeed.png`.
  - Could be misinterpreted without README context (thread count, corpus, commands, pigz limitation note).

- **Study notes**
  - Use together with README benchmark procedure text.
  - If doing source research on performance claims, prioritize reproducible command logs over image-only conclusions.

