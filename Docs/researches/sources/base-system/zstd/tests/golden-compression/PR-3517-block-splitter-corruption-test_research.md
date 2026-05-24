# Research: sources/base-system/zstd/tests/golden-compression/PR-3517-block-splitter-corruption-test

Source group: `group-009626-cf78b6914dd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/tests/golden-compression/PR-3517-block-splitter-corruption-test`

- **Purpose**
  - Golden regression input for PR #3517: block-splitter repeat-offset history corruption.
  - It is a fixed corpus file used to ensure compression+decompression stays correct for a known tricky sequence pattern.

- **Important symbols / configuration**
  - The file itself is data-only (no in-file symbols).
  - Upstream generation/test intent is documented in [fuzzer.c](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/fuzzer.c:1782)–[fuzzer.c](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/fuzzer.c:1815):
    - scenario targets repeat-offset confusion in block splitter,
    - stress settings include `compressionLevel=19`, `minMatch=7`, `splitAfterSequences=enable`.
  - CLI golden regression explicitly references this issue in [golden.sh](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/cli-tests/compression/golden.sh:14) and runs with `-19 --zstd=mml=7`.

- **Dependencies**
  - Consumed by recursive golden-compression test flows:
    - [playTests.sh](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/playTests.sh:1291)
    - [cli-tests/compression/golden.sh](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/cli-tests/compression/golden.sh:5)
  - Depends on `zstd` CLI behavior across high-compression/block-splitting paths.

- **Integration role**
  - Acts as a fixture in repo-wide golden corpus.
  - Validates that current compressor output remains decompressible/correct, especially under the high-level and `mml=7` path tied to the original bug.

- **Observed file characteristics**
  - Size: `262144` bytes (256 KiB).
  - SHA-256: `1ca04564ed658653f314ac6847c511a259d3b58d6315a7f7daf0f697a1514942`.
  - Classified as long-line text by `file`, but operationally it should be treated as opaque fixture bytes.

- **Risks**
  - Any whitespace/newline/encoding normalization can silently invalidate regression value.
  - Regenerating via data generators may drift; fixture is intentionally frozen to avoid datagen evolution effects (see [fuzzer.c](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/tests/fuzzer.c:1802)).

- **Study notes**
  - For future audits, verify fixture integrity by hash before/after tooling changes.
  - If this test ever fails, first reproduce with the same stress settings (`-19`, `mml=7`, block-splitter enabled path) before broader bisecting.

