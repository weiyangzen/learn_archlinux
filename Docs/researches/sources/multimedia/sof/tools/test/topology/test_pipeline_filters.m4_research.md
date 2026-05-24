# Research: sources/multimedia/sof/tools/test/topology/test_pipeline_filters.m4

Source group: `group-026171-71f647a212bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/test/topology/CMakeLists.txt`
- **Purpose**: Defines CMake test targets that generate SOF topology test artifacts by invoking `tplg-build.sh`, plus a cleanup target.
- **Important symbols/config**:
  - `TPLG_DEPS`: glob of `.m4` dependencies under `../../topology/...`; changes there retrigger `tests`.
  - `find_program(XARGS ...)` + `USE_XARGS`: enables/disables parallel batch mode in shell script; can be forced off unless env `USE_XARGS=yes`.
  - `tests` target: sets `SOF_TPLG_BUILD_OUTPUT` and `USE_XARGS` env, runs `./tplg-build.sh`.
  - `tests-clean`: deletes generated `*.conf`/`*.tplg` in build dir.
- **Dependencies**: CMake, shell script, `xargs` availability in PATH, topology macro trees.
- **Integration role**: Entry point from build system to topology test generation.
- **Risks**:
  - `file(GLOB ...)` can miss dependency tracking edge cases vs explicit lists.
  - `rm -f` cleanup assumes expected output path patterns only.
- **Study notes**: Behavior pivots on env-driven `USE_XARGS`; inspect script for parallel execution details.

### `sources/multimedia/sof/tools/test/topology/test-all.m4`
- **Purpose**: Duplex (playback+capture) pass-through topology template: `PCM0 <-> component pipeline <-> DAI`.
- **Important symbols/config**:
  - Includes core macro libraries (`utils.m4`, `pipeline.m4`, `dai.m4`, `ssp.m4`, tokens/tlv/platform).
  - `PIPELINE_PCM_ADD` creates playback pipeline 1 and capture pipeline 2.
  - `ifelse(TEST_PIPE_NAME, src, ...)` sets `TEST_DAI_PERIODS` (3 for SRC, else 2).
  - `DAI_ADD` for both directions; `PCM_DUPLEX_ADD(Passthrough, ...)`.
  - `DAI_CONFIG(...)` with `SSP_CONFIG(...)` and `ifelse(index(TEST_DAI_LINK_NAME, NoCodec), ...)` to choose BE index.
- **Dependencies**: M4 macro ecosystem and runtime `-DTEST_*` defines from build script.
- **Integration role**: One of the base templates instantiated many times by `tplg-build.sh`.
- **Risks**:
  - Heavy reliance on external `TEST_*` defines; missing/invalid values produce broken configs.
  - BE index selection via link-name substring is brittle naming-coupled logic.
- **Study notes**: Good reference for full-duplex baseline and SSP clock/TDM wiring pattern.

### `sources/multimedia/sof/tools/test/topology/test-capture.m4`
- **Purpose**: Capture-only topology template (`SSP/DMIC -> pipeline -> PCM capture`).
- **Important symbols/config**:
  - Includes `test_pipeline_filters.m4` to inject algorithm/filter blobs by `TEST_PIPE_NAME`.
  - Single `PIPELINE_PCM_ADD(...capture...)`, one `DAI_ADD(...capture...)`, and `PCM_CAPTURE_ADD`.
  - `DAI_CONFIG` branches on `TEST_DAI_TYPE`:
    - `SSP`: `SSP_CONFIG(...)`.
    - `DMIC`: `DMIC_CONFIG(...)` with DMIC/PDM parameters and `DMIC_WORD_LENGTH(TEST_DAI_FORMAT)`.
- **Dependencies**: Same M4 macro libs plus DMIC-related macro definitions when `TEST_DAI_TYPE=DMIC`.
- **Integration role**: Used for capture algorithm and interface validation permutations.
- **Risks**:
  - DMIC path requires many define inputs; parameter mismatch risk is high.
  - Empty default branch (`''`) can silently yield incomplete DAI config if type is unexpected.
- **Study notes**: Key template for comparing SSP vs DMIC configuration surfaces in same topology skeleton.

### `sources/multimedia/sof/tools/test/topology/test-playback.m4`
- **Purpose**: Playback topology template supporting 1-to-4 pipeline fan-out (notably crossover-style multi-endpoint tests).
- **Important symbols/config**:
  - Defines `upcase` macro and dynamic `PIPELINE_JUNCTION` (`PIPELINE_<PIPE_NAME>_1`).
  - `TEST_PIPE_AMOUNT` controls `TEST_HAS_PIPE2/3/4` feature flags.
  - Base pipeline via `PIPELINE_PCM_ADD(sof/pipe-TEST_PIPE_NAME-playback.m4, ...)`.
  - Optional extra pipelines via `PIPELINE_PCM_ADD(sof/pipe-dai-endpoint.m4, ...)` + `SectionGraph` links to junction.
  - DAI setup: primary `DAI_ADD`, extra endpoints via `DAI_ADD_SCHED` tied to `PIPELINE_PLAYBACK_SCHED_COMP_1`.
  - Multiple `DAI_CONFIG` blocks generated conditionally for each enabled pipe.
- **Dependencies**: Same macro stack; assumes existence of named pipeline macros and scheduler component symbols.
- **Integration role**: Main template for playback and multi-pipeline algorithm stress/testing.
- **Risks**:
  - Conditional macro expansion complexity makes naming/symbol mismatch easy.
  - Hardcoded alternate SSP/link derivation logic (0/1, 2/3, 4/5) is platform-assumption-heavy.
- **Study notes**: Most complex test template here; useful to trace M4-generated graph sections for multi-pipe behavior.

### `sources/multimedia/sof/tools/test/topology/test-tone-playback.m4`
- **Purpose**: Tone-generator playback topology (no PCM host path; internal tone pipeline to DAI).
- **Important symbols/config**:
  - Uses `PIPELINE_ADD(sof/pipe-tone.m4, ...)` with fixed 48 kHz (`TONE_SAMPLE_RATE`).
  - One `DAI_ADD` from `PIPELINE_SOURCE_5` to configured DAI.
  - `DAI_CONFIG` SSP clock/TDM block similar to other templates.
  - Includes `byt.m4` (Baytrail-specific config) instead of generic platform include.
- **Dependencies**: Tone pipeline macro, Baytrail platform macro definitions, SSP macros.
- **Integration role**: Specialized generator test for playback path/DAI config without host PCM data flow.
- **Risks**:
  - Platform-specific include (`byt.m4`) may not generalize across targets.
  - Fixed 48 kHz assumptions may hide rate-conversion issues.
- **Study notes**: Good minimal case for validating DAI/clocking independent of duplex/capture logic.

### `sources/multimedia/sof/tools/test/topology/test_pipeline_filters.m4`
- **Purpose**: Central mapping from `TEST_PIPE_NAME` to algorithm coefficient blob macros and, for some cases, pipe-name remapping.
- **Important symbols/config**:
  - Defines `PIPELINE_FILTER1/2` for `eq-iir`, `eq-fir`, `tdfb` variants.
  - For specific tdfb variants, rewrites `TEST_PIPE_NAME` to `tdfb` or `tdfb360` after selecting coefficient file.
- **Dependencies**: Filter coefficient `.m4` files in expected subpaths (e.g., `tdfb/...`).
- **Integration role**: Injected by capture/playback templates to bind algorithm-specific coefficients during M4 preprocessing.
- **Risks**:
  - Silent behavior changes via `TEST_PIPE_NAME` reassignment can confuse downstream macro selection.
  - Missing coefficient files fail generation later; mapping is string-exact.
- **Study notes**: This is effectively a dispatch table; when adding new algorithm modes, update here first.

### `sources/multimedia/sof/tools/test/topology/tplg-build.sh`
- **Purpose**: Orchestrates mass generation of `.conf` and `.tplg` topology test artifacts from M4 templates across many parameter matrices.
- **Important symbols/config**:
  - `set -e`; `M4PATH` exported to topology macro directories.
  - Output dir controlled by `SOF_TPLG_BUILD_OUTPUT`; cleans old `test-*` artifacts first.
  - `simple_test()` is core generator:
    - Builds test filename (`TFILE`) from parameter tuple.
    - For non-xargs path: runs `m4 ... > .conf` then `alsatplg ... -> .tplg` per case.
    - For xargs path: accumulates `M4_STRINGS`/`TEST_STRINGS` for parallel batch m4 and alsatplg.
  - Large test matrices:
    - Baseline nocodec/codec passthrough+volume combinations.
    - APL protocol/SSP/format/mclk permutations.
    - Algorithm tests (`asrc`, `eq-*`, `src`, `tdfb*`, `crossover` with multi-pipe counts).
    - Additional CNL-oriented sets.
  - Parallel mode knobs: `USE_XARGS=yes`, optional `NO_PROCESSORS`, optional `VERBOSE`.
- **Dependencies**: `bash`, `m4`, `alsatplg`, optionally `xargs`, `nproc`; all referenced templates/macros.
- **Integration role**: Primary test-topology artifact factory invoked by CMake `tests` target.
- **Risks**:
  - Very large combinatorial generation can be slow and produce huge output sets.
  - String-packed batch arguments (`-d ',' -n15`) are brittle; delimiter/content assumptions must hold.
  - Minimal validation of tool presence beyond xargs selection; missing `m4`/`alsatplg` fails at runtime.
- **Study notes**: Start from `simple_test()` and two execution modes (serial vs batched parallel); file naming convention encodes most test parameters for traceability.

