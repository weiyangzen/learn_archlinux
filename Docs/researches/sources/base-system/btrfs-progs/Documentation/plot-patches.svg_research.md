# Research: sources/base-system/btrfs-progs/Documentation/plot-patches.svg

## Purpose
SVG chart of patch volume trend over time with a smoothing overlay.

## Important symbols/config
- Gnuplot-generated SVG (`GNUPLOT 6.0 patchlevel 4`).
- Two plotted series: `Patches` and `Avg 2y`.
- Timeline x-axis versions `2.6.30`..`7.0`; y-axis ticked in ~50-step increments up to ~300.
- Includes dense vector path data for both raw and averaged series.

## Dependencies
- Static asset dependency only; underlying data/pipeline is external to this file.

## Integration role
- Provides quick visual trend of patch activity in documentation.

## Risks
- No embedded method/data lineage beyond labels.
- Large coordinate blocks create noisy diffs and are easy to accidentally corrupt.

## Study notes
- Keep generation scripts/data under version control for reproducibility.
- For reviewability, accompany chart updates with summarized numeric deltas.
