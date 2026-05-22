# Research: sources/base-system/btrfs-progs/Documentation/plot-contribs.svg

## Purpose
SVG chart (Gnuplot-generated) visualizing Btrfs contribution trend over kernel-version timeline.

## Important symbols/config
- Metadata: XML SVG, title `Gnuplot`, descriptor `GNUPLOT 6.0 patchlevel 4`.
- Series label: `Contribs`.
- Axes indicate kernel milestones (`2.6.30` through `7.0`) and contribution scale (0..40-like tick labels).
- Rendering primitives are path-heavy (`<path>` polyline with dense coordinates).

## Dependencies
- Consumed as static documentation asset; generated externally by gnuplot from upstream data source (not present in file).

## Integration role
- Historical project-health visualization in docs context.

## Risks
- Source dataset/provenance not embedded; hard to regenerate or validate.
- Large inline path data is difficult to diff meaningfully in code review.

## Study notes
- If maintainability matters, store plotting script and raw data adjacent to SVG.
- Prefer regenerating from source rather than manual SVG edits.
