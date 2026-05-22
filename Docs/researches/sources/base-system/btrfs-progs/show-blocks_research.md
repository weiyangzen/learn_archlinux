# Research: sources/base-system/btrfs-progs/show-blocks

## Purpose
Legacy Python visualization tool that plots Btrfs block distribution (metadata vs data, with metadata grouped by root) into a 2D scatter-style image. Input comes from `btrfs inspect-internal dump-tree -e <device>` or a pre-captured input file.

## Important symbols/config
- Shebang: `#!/usr/bin/env python` (Python 2-era style code).
- Numeric/grid model:
  - `num_cells = 800`, total cells `800*800`.
  - Converts byte offsets to `(x,y)` via `xycalc()` based on `bytes_per_cell`.
- Data ingestion:
  - `loaddata(fh, ...)` parses dump-tree extent lines into `[start, len, owner, root]` records.
  - Updates global counters `total_data` / `total_metadata` by owner threshold (`owner <= 255` => metadata).
  - `run_debug_tree(device)` shells out using `os.popen`.
- Plot behavior:
  - Uses `matplotlib`/`pylab`, `numpy`, backend forced to `Agg`.
  - `plotone()` colors data blocks blue; metadata gets per-root colormap assignment.
  - Legend constructed for first occurrence per class/root.
- CLI options (`OptionParser`):
  - `--device`, `--input-file`, `--output`, `--zoom`, `--data-only`, `--meta-only`.
- Zoom parsing:
  - `parse_zoom()` accepts `start:end` with optional `k/m/g/t` suffix multipliers.

## Dependencies
- Python with `numpy` and `matplotlib` (including pylab API).
- External `btrfs` binary for live device mode (`inspect-internal dump-tree -e`).

## Integration role
- Diagnostic/analysis script for developers/operators to visually inspect block placement characteristics.
- Not core runtime path; acts as an auxiliary tooling script in repository.

## Risks
- Codebase is Python 2-oriented (`print` statements without parentheses, `file(...)`, `dict.has_key`, old matplotlib `rcParams['numerix']`), likely incompatible with modern Python 3 environments.
- Executes shell command with unsanitized string concatenation (`device` argument) via `os.popen`.
- Parsing assumes fixed token positions from dump-tree output format; brittle to output changes.

## Study notes
- Metadata-to-data ratio is printed before image save.
- `randgen.seed(50)` makes metadata color assignment deterministic across runs.
- `Agg` backend allows non-interactive rendering to image file (`blocks.png` default).
