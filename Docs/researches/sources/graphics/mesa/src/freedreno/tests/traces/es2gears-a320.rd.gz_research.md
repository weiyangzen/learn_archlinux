# Research: sources/graphics/mesa/src/freedreno/tests/traces/es2gears-a320.rd.gz

Source group: `group-020952-a992a4d34fb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/tests/traces/es2gears-a320.rd.gz`

- **Purpose**
  - Compressed freedreno `.rd` command-stream trace used as a replay/decode regression fixture for `cffdump` unit tests.
  - Path and test wiring show it is compared against a checked-in reference decode log, not compiled as source.

- **Important symbols/configuration**
  - Gzip metadata: original embedded name `es2gears-gallium.rd`, mtime `2013-12-05 23:17:25`, compressed size `210,325`, uncompressed size `1,751,564`.
  - Meson test entry: `['es2gears-a320', ['--frame', '0', '--once']]` and command `cffdump --unit-test ... ../tests/traces/es2gears-a320.rd.gz` (decode/meson.build:229-230,246).
  - Reference log starts with `gpu_id: 330`, `cmd: es2gears/628: fence=276`; tail shows fences through `339` (tests/reference/es2gears-a320.log).

- **Dependencies**
  - Consumed by `cffdump` test pipeline (`decode/meson.build`).
  - `.rd/.rd.gz` handling is supported by freedreno decode tooling (`pgmdump2.c` extension check).

- **Integration role**
  - Golden replay artifact for Adreno 330-era GLES workload (`es2gears`) to detect decode/regression changes by log diff.

- **Risks**
  - Binary fixture is opaque in review; accidental corruption is hard to detect without running decode tests.
  - Large trace (~1.75 MB uncompressed) can make updates noisy and expensive in CI/storage.
  - Any intentional decode-format change requires coordinated refresh of the matching reference log.

- **Study notes**
  - Treat as immutable test data; inspect via `gzip -dc ... | strings` or replay tools, not plain-text reading.
  - Best context is the paired reference log and meson args (`--frame 0 --once`) that define expected decode scope.

---

## `sources/graphics/mesa/src/freedreno/tests/traces/fd-clouds.rd.gz`

- **Purpose**
  - Smaller freedreno replay fixture for `cffdump` unit tests, paired with `fd-clouds.log` as a golden decode output.

- **Important symbols/configuration**
  - Gzip metadata: original embedded name `foo`, mtime `2020-02-12 18:37:44`, compressed size `9,131`, uncompressed size `54,960`.
  - Meson test entry: `['fd-clouds', ['--frame', '0', '--once']]` with input `../tests/traces/fd-clouds.rd.gz` (decode/meson.build:229,246).
  - Reference log starts with `gpu_id: 630`, `cmd: null_platform_t/2995: fence=1855`; later fences `1856`, `1857` (tests/reference/fd-clouds.log).
  - First decoded op in reference includes `CP_EVENT_WRITE` with `CACHE_INVALIDATE`.

- **Dependencies**
  - Same freedreno decode test path (`cffdump` + diff against reference).
  - Requires `.rd.gz` decode support in tooling.

- **Integration role**
  - Regression sentinel for a different GPU/workload profile (`gpu_id: 630`, null platform capture), broadening coverage beyond `es2gears`.

- **Risks**
  - Embedded original filename `foo` is non-descriptive; provenance/context can be unclear without meson/reference links.
  - As binary data, semantic review is indirect and relies on decode output diffs.
  - Cross-arch/environment decode drift can cause fragile golden-log mismatches if tooling behavior changes.

- **Study notes**
  - Use this together with `tests/reference/fd-clouds.log` to understand expected packet/event structure.
  - Its small size makes it useful for fast iteration when debugging decode pipeline behavior.

