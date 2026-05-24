# Research: sources/multimedia/sof/zephyr/scripts/clean-expected-release-differences.sh

Source group: `group-026237-713b093c9ec2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/zephyr/scripts/clean-expected-release-differences.sh`

**Purpose**
- Normalizes/removes known non-reproducible build artifacts in one or more build directories so release/staging outputs are easier to diff.
- Focuses on Zephyr/SOF build output under `build-sof-staging`.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- `die()`: formatted stderr exit helper.
- `fix_dir(bd)`: core cleanup routine for one base dir.
  - Validates `"$bd"/build-sof-staging` exists.
  - Deletes path-sensitive configs: `config.gz`, `westconfig.ini`.
  - Decompresses all `*.gz` first (`gunzip`) to avoid timestamp/compression noise.
  - Removes native binaries and scripts noise (`sof-logger*`, `dos2unix` normalization).
  - Removes signature/debug-related artifacts (`*.ri`, `main.mod`, `zephyr.elf`).
  - Attempts partial `zephyr.map` normalization via `sed`, then removes `zephyr.map` entirely due to remaining unreproducible debug paths.
  - Removes `compile_commands.json`.
- `main "$@"`: processes all input dirs.

**Dependencies**
- POSIX shell plus external tools: `find`, `xargs`, `gunzip`, `rm`, `dos2unix`, `sed`, `printf`, `test`.
- Assumes GNU-like behavior for options used (`xargs -r`, `sed -i''` form); portability may vary.

**Integration role**
- Utility script for release-comparison workflows in SOF/Zephyr trees.
- Intended to run before directory/file diffing to reduce expected, irrelevant differences.

**Risks / caveats**
- Destructive: permanently deletes artifacts (`rm -f`, `find ... -exec rm`), including potentially useful diagnostics (`zephyr.map`, `zephyr.elf`).
- `sed -i''` and `xargs -r` are not universally portable across all Unix variants.
- `dos2unix ... || true` masks failures; could hide missing tool/files.
- Broad `find "$bd" -name '*.gz'` may decompress files beyond intended scope if directory contains unrelated archives.

**Study notes**
- The script documents a key reproducibility pain point: debug/path leakage from toolchain artifacts.
- The commented rationale around `zephyr.map` is important: partial normalization exists for local debugging, but default workflow prioritizes deterministic diff outputs.
- If extending, consider a “dry-run” mode and tighter path scoping to reduce accidental data loss.

