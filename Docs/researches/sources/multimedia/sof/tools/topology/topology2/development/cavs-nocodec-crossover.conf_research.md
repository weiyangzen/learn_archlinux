# Research: sources/multimedia/sof/tools/topology/topology2/development/cavs-nocodec-crossover.conf

Source group: `group-026195-666f2d618b1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/development/CMakeLists.txt`
- **Purpose**: Build orchestrator for `development/` topologies in topology2; loads target lists and creates one custom target per topology plus aggregate target `topology2_dev`.
- **Important symbols/config**:
  - `include(tplg-targets.cmake)` and `include(tplg-targets-bench.cmake)` populate `TPLGS`.
  - Loop over `TPLGS` entries (`input;output;defines?`), extracts optional 3rd field as preprocessor defines.
  - Calls `add_alsatplg2_command(... abi.conf ... input output ... defines)`.
  - Creates `topology2_dev_<output>` and adds dependency to `topology2_dev`.
- **Dependencies**: CMake function/macro `add_alsatplg2_command`; `abi.conf`; the included `tplg-targets*.cmake` files.
- **Integration role**: Execution bridge from declarative topology inventory (`TPLGS`) to generated `.tplg` artifacts.
- **Risks**:
  - Relies on strict `TPLGS` item shape; malformed list entries silently skip defines.
  - String/list quoting issues can break defines parsing.
- **Study notes**: Track where `add_alsatplg2_command` is defined to understand output paths, preprocessing, and ABI handling.

---

### `sources/multimedia/sof/tools/topology/topology2/development/cavs-nocodec-crossover.conf`
- **Purpose**: Development/test IPC4 topology for no-codec SSP with a **crossover** effect splitting playback to SSP0 and SSP2; captures from both SSPs.
- **Important symbols/config**:
  - `Define`: `MCLK=24576000`, `PLATFORM`, PCM names/IDs.
  - `IncludeByKey.PLATFORM`: platform override includes (`tgl/adl/mtl/lnl`).
  - `Object.Dai.SSP`: two duplex DAIs (`NoCodec-0`, `NoCodec-2`) with 32-bit paths and `lbm_mode`.
  - `Object.Widget.crossover`: `num_output_pins 2`; bytes control selected by `EFX_CROSSOVER_PARAMS` (`2way/3way/4way` coefficients).
  - Routes: host playback -> crossover -> both SSP playback DAIs; both SSP captures -> host captures.
- **Dependencies**: shared include fragments (`*.conf`), `crossover.conf`, bytes control definitions, coefficient files under `include/components/crossover/`.
- **Integration role**: Referenced by `tplg-targets.cmake` as `development/cavs-nocodec-crossover` for generated topology `sof-tgl-nocodec-crossover-2way`.
- **Risks**:
  - Duplicate `<manifest.conf>` include appears twice (potentially harmless but noisy).
  - TODO on `Object.Base.link_config` indicates temporary workaround tied to `alsatplg` behavior.
  - Format rigidity (mostly 32-bit internal) may mismatch external test assumptions.
- **Study notes**: Verify runtime control path for `crossover.1.1_bytes_control` and confirm coefficient switching behavior in UCM/tests.

---

### `sources/multimedia/sof/tools/topology/topology2/development/cavs-nocodec-rtcaec.conf`
- **Purpose**: Development/test topology for **Google RTC AEC** with two SSP captures feeding AEC and single processed capture to host.
- **Important symbols/config**:
  - Same platform/clock pattern as crossover file; SSP0 and SSP2 DAIs configured duplex.
  - Playback: PCM0->SSP0 and PCM2->SSP2 (16-bit host-side).
  - Capture: SSP0 + SSP2 capture streams routed into `Object.Widget.google-rtc-aec` (`google-rtc-aec.7.1`), then to host-copier.0 capture.
  - PCM exposure: PCM0 duplex, PCM2 playback-only.
- **Dependencies**: `google-rtc-aec.conf`, core include fragments, route/pipeline helpers.
- **Integration role**: Targeted by `tplg-targets.cmake` entry `development/cavs-nocodec-rtcaec -> sof-tgl-nocodec-rtcaec`.
- **Risks**:
  - AEC assumes specific reference/capture routing; route mistakes can degrade/disable echo cancellation.
  - Bit-depth conversions (32-bit DAI to 16-bit host formats) can hide quality/debug issues.
  - Same temporary `link_config` TODO dependency on `alsatplg` changes.
- **Study notes**: Confirm which stream is treated as near-end/far-end inside `google-rtc-aec` module config and whether channel mapping is explicit elsewhere.

---

### `sources/multimedia/sof/tools/topology/topology2/development/sof-plugin.conf`
- **Purpose**: Development topology for a plugin-style PCM (`PluginPCM`) on SSP1, with selectable playback graph (`passthrough` vs `mix`) and optional capture noise suppression.
- **Important symbols/config**:
  - `IncludeByKey.PLAYBACK_PROCESS`:
    - `passthrough`: simple host-copier <-> SSP1 dai-copier.
    - `mix`: host-copier + gain + mixin -> mixout + gain -> dai-copier.
  - `IncludeByKey.NOISE_SUPPRESSION`:
    - `true`: inserts `ov_ns` between SSP1 capture and host capture.
    - `false`: direct capture route.
  - Fixed 16 kHz / 16-bit formats in capture path and playback blocks.
- **Dependencies**: multiple pipeline templates (`mixout-gain-dai-copier-playback`, `host-copier-gain-mixin-playback`), `gain.conf`, `ov_noise_suppression.conf`, routing fragments.
- **Integration role**: Instantiated by `tplg-targets.cmake` with defines `NOISE_SUPPRESSION=false,PLAYBACK_PROCESS=passthrough` into output `sof-plugin`.
- **Risks**:
  - Conditional route sections must stay consistent with selected pipeline blocks; mismatched keys can produce unresolved widget routes.
  - Plugin behavior is highly compile-time keyed; wrong preprocessor defines produce different graph than expected.
- **Study notes**: Build/test both `PLAYBACK_PROCESS` variants and both NS states to validate all conditional branches still compile and link.

---

### `sources/multimedia/sof/tools/topology/topology2/development/tplg-targets-bench.cmake`
- **Purpose**: Programmatically appends benchmark topology variants into `TPLGS` for multiple modules, sample formats, and bus styles (HDA/SDW).
- **Important symbols/config**:
  - `sampleformats`: `16/24/32`.
  - `components` + `component_parameters` zipped; plus extra `components_s24` (`aria`) and `components_s32` (`micsel_multich`).
  - Hardcoded `plat = mtl`.
  - For each config, creates three targets: HDA, SDW `-sdw0`, SDW `-simplejack`, with defines including `BENCH_MODULE_FORMAT`, `BENCH_CONFIG`, and component-specific params.
- **Dependencies**: Consumed by `development/CMakeLists.txt`; expects benchmark source templates (`cavs-benchmark-hda`, `cavs-benchmark-sdw`) to understand all define keys.
- **Integration role**: Expands benchmark coverage matrix without manual enumeration; merged into global `TPLGS`.
- **Risks**:
  - Ordering/length coupling between `components` and `component_parameters` must stay aligned.
  - Hardcoded `mtl` may limit intended platform coverage.
  - `BENCH_MFCC_PARAMS` appears twice for different configs (`default` and `mel80`), relies on distinct `BENCH_CONFIG` naming for disambiguation.
- **Study notes**: Count expected generated permutations and compare with built artifacts to catch silent drop/mis-zip issues.

---

### `sources/multimedia/sof/tools/topology/topology2/development/tplg-targets.cmake`
- **Purpose**: Master topology manifest (`TPLGS`) mapping input topology templates to output names and optional preprocessor define strings.
- **Important symbols/config**:
  - Entry format: `"input;output;defines"`.
  - Covers large matrix: CAVS SSP/SDW/HDA, PTL/LNL/MTL/ADL/TGL/NVL variants, DMIC rates/channels, deep buffer, AEC, MFCC, BT offload, compressed formats, echo-ref, benchmark, and development test topologies.
  - Includes explicit development entries:
    - `development/cavs-nocodec-crossover`
    - `development/cavs-nocodec-rtcaec`
    - `development/sof-plugin`
- **Dependencies**: Parsed by `development/CMakeLists.txt`; topology source `.conf` files; preprocess plugin flows (notably `PREPROCESS_PLUGINS=nhlt` and `NHLT_BIN=...` patterns).
- **Integration role**: Central configuration contract for topology generation; changing this file directly changes build outputs and SKU/test coverage.
- **Risks**:
  - Very high maintenance surface; typo in long define strings can silently alter behavior.
  - Line-continuation and comma-separated define syntax is fragile.
  - Duplicate/near-duplicate variants can drift semantically over time.
- **Study notes**: Treat as inventory data; automated linting/validation of key names and duplicate outputs would reduce regression risk.

