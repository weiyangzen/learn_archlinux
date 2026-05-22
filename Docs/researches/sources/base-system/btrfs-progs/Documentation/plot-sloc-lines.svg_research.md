# Research: sources/base-system/btrfs-progs/Documentation/plot-sloc-lines.svg

## Purpose
SVG chart showing source lines-of-code trajectory, including a secondary line metric, across kernel timeline.

## Important symbols/config
- Gnuplot metadata indicates `GNUPLOT 6.0 patchlevel 4` output.
- Two series labels: `SLOC` and `RawL`.
- Axis spans kernel versions `2.6.30`..`7.0`; y-axis labels from ~20k to ~180k.
- Encoded as extensive vector `<path>` data for trend curves and grid.

## Dependencies
- Used as static doc image; true data source and plotting script are external.

## Integration role
- Long-range complexity/growth visualization for project documentation.

## Risks
- Regeneration method is not self-contained in-repo from this file alone.
- Manual edits are impractical and error-prone due to high coordinate density.

## Study notes
- Maintain plotting provenance (raw metrics + gnuplot script) beside the asset if long-term updates are expected.
- Use semantic changelog notes when updating this figure to aid reviewers.
