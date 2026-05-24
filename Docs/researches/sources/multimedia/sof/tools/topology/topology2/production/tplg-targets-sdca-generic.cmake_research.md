# Research: sources/multimedia/sof/tools/topology/topology2/production/tplg-targets-sdca-generic.cmake

Source group: `group-026223-14602f5c38ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/tools/topology/topology2/production/CMakeLists.txt`
- **Purpose:** Top-level production generator for `topology2`; aggregates all target manifests and emits `.tplg` build targets.
- **Important symbols/config:**
  - `include(tplg-targets-*.cmake)` loads per-platform topology tuples into shared `TPLGS`.
  - `topology2_prod` is the umbrella custom target.
  - Loop expects tuple format: `input;output;[defines]`.
  - Optional `defines` is only read when tuple length is `3`.
  - `add_alsatplg2_command(...)` performs actual topology generation using `abi.conf`.
- **Dependencies:** Relies on `TPLGS` population from included files and on helper macro/function `add_alsatplg2_command` defined elsewhere in the build system.
- **Integration role:** Converts declarative topology inventories into concrete build targets (`topology2_prod_<output>`), then wires them under one CI/build entrypoint.
- **Risks:** Tuple schema is positional/fragile; malformed entries silently shift semantics. `defines` is comma-delimited text, so escaping mistakes can break preprocessing.
- **Study notes:** This file is the control plane; per-platform files are data planes.

## `sources/multimedia/sof/tools/topology/topology2/production/tplg-targets-ace1.cmake`
- **Purpose:** Declares ACE1-era production topology variants (mostly `PLATFORM=mtl`, with ARL reuse) for SDW, SSP, Chromebook, split-function, and feature-specific builds.
- **Important symbols/config:**
  - Massive `list(APPEND TPLGS ...)` of `input;output;defines`.
  - Dominant knobs: `PLATFORM`, `NUM_DMICS`, `PDM*`, `DMIC*_ID`, `HDMI*_ID`, `NUM_SDW_AMP_LINKS`, `SDW_*_STREAM`.
  - Feature toggles: `PREPROCESS_PLUGINS=nhlt`, `NHLT_BIN=...`, `*_ENHANCED_*`, `EFX_*` params, `GOOGLE_RTC_AEC_SUPPORT`, `PLAYBACK_PIPELINE_SRC=dts`, BT/echo/deep-buffer flags.
  - Includes “split topologies” (DMIC-only permutations by ID) and Chromebook-oriented SSP codec combos.
- **Dependencies:** Depends on templates like `cavs-sdw`, `cavs-rt5682`, `cavs-es83x6` and NHLT preprocessing plugin availability.
- **Integration role:** Primary inventory feeding production builds for MTL/ARL class products; maps board codec/link wiring into named deliverable `.tplg` artifacts.
- **Risks:** High maintenance surface (copy-heavy entries); easy to desync output name vs `NHLT_BIN`, HDMI/DMIC IDs, or platform tags.
- **Study notes:** Read by families: `rt711/rt712/rt713/rt722`, `cs42l43/cs35l56`, split DMIC sets, Chromebook SSP sets.

## `sources/multimedia/sof/tools/topology/topology2/production/tplg-targets-ace2.cmake`
- **Purpose:** Defines ACE2/LNL production topologies, structurally similar to ACE1 but with `PLATFORM=lnl`.
- **Important symbols/config:**
  - Recurrent patterns for SDW jack/speaker/dmic combinations and split DMIC permutations (`id2..id5`, `2ch/4ch`).
  - Variants for RT7xx and CS42L43/CS35L56 link mappings.
  - Same processing flags ecosystem: NHLT preprocess, enhanced capture params, stream routing identifiers.
- **Dependencies:** Same generator pipeline and SDW template family (`cavs-sdw`), plus optional NHLT plugin.
- **Integration role:** LNL-specific manifest layer that feeds the shared build loop in `CMakeLists.txt`.
- **Risks:** One visible inconsistency risk: an entry lacking explicit `PLATFORM=lnl` (`sof-lnl-cs42l43-l2-cs35l56x6-l13`) may rely on defaults; verify intent.
- **Study notes:** Compare against ACE1 to detect intended deltas vs accidental carryovers.

## `sources/multimedia/sof/tools/topology/topology2/production/tplg-targets-ace3.cmake`
- **Purpose:** ACE3/PTL (plus WCL split sets) topology catalog including SDW, SSP, BT-offload, HDMI-in, DTS/DAX/CTC feature variants.
- **Important symbols/config:**
  - `PLATFORM=ptl` dominates full-system entries; split DMIC entries also include `PLATFORM=wcl` for WCL.
  - Rich feature flags: `SDW_AMP_PIPELINE_SRC=dts/dax`, `DOLBY_DAX_CORE_ID`, `USE_CTC_SPK`, BT flags (`ADD_BT`, `BT_PCM_ID`, offload), deep-buffer tuning, rate overrides (`JACK_RATE`).
  - Specialized board notes embedded as comments (e.g., RT721 quirks, LG model-specific link map).
- **Dependencies:** SDW/SSP templates (`cavs-sdw`, `cavs-es83x6`, `cavs-rt5682`) and NHLT preprocessing.
- **Integration role:** Main PTL-era production matrix; covers both monolithic and composable/split deployment topologies.
- **Risks:** Very high variant count increases collision risk (IDs, rates, pipeline source mismatches). Some 2ch entries use `line4_pass`-style params elsewhere; consistency checks are warranted.
- **Study notes:** Best reviewed in clusters: RT721/722 line, RT712/713 line, CS42L43 aggregator line, SSP utility line, split DMIC/BT utilities.

## `sources/multimedia/sof/tools/topology/topology2/production/tplg-targets-ace4.cmake`
- **Purpose:** ACE4/NVL catalog, largely PTL-pattern reuse with `PLATFORM=nvl`.
- **Important symbols/config:**
  - Contains mockup SDW entries and concrete RT721/RT722/RT712 variants.
  - Includes sample-rate variants (`96k`, `192k`), split DMIC families (`id2..id5`, `2ch/4ch`), BT-enabled builds.
  - Uses same enhanced capture and NHLT preprocess knobs as earlier ACE generations.
- **Dependencies:** Same shared generation macros and SDW templates; NHLT plugin optional but expected for many outputs.
- **Integration role:** NVL-specific manifest feeding the common production build loop.
- **Risks:** Copy-forward from PTL can preserve stale IDs/assumptions; check platform-specific link/HDMI/DMIC numbering validity.
- **Study notes:** Diff against ACE3 to identify intentional NVL deltas versus straight porting.

## `sources/multimedia/sof/tools/topology/topology2/production/tplg-targets-cavs25.cmake`
- **Purpose:** Smaller manifest for CAVS2.5-era IPC4 topologies (TGL/ADL/RPL mixes).
- **Important symbols/config:**
  - Focuses on RT711/RT1316/RT714 and RT1308/RT715 combos, CS42L43/CS35L56 combos, RT712, and ADL 4ch variant.
  - Key knobs: `NUM_SDW_AMP_LINKS`, `SDW_DMIC`, `SDW_*_STREAM`, `SDW_AMP_FEEDBACK`, DMIC IDs/count, NHLT preprocess fields.
- **Dependencies:** `cavs-sdw` template path and NHLT plugin where enabled.
- **Integration role:** Legacy/earlier-generation production set still built through same topology2 pipeline.
- **Risks:** Typo-level risk in comments (`ICP4` vs `IPC4`) and heavy reliance on implicit defaults for platform in many lines.
- **Study notes:** Good baseline file to understand minimal tuple patterns before ACE1+ complexity.

## `sources/multimedia/sof/tools/topology/topology2/production/tplg-targets-hda-generic.cmake`
- **Purpose:** Generic HDA topology matrix across base, CAVS2.5, ACE1/2 (`mtl`), and ACE3 (`ptl`) generations.
- **Important symbols/config:**
  - Input template `sof-hda-generic` with output families: `idisp`, `mix`, `compr`, `dax`, DMIC count variants.
  - Core knobs: `HDA_CONFIG`, `NUM_DMICS`, PDM enables, DAX core IDs, optional NHLT preprocessing.
  - Uses enhanced mic/DMIC processing params (`EFX_*`, `*_ENHANCED_CAPTURE`).
- **Dependencies:** HDA template plus optional NHLT plugin (“if plugins unavailable, blobs not added” per comment).
- **Integration role:** Canonical reusable HDA baseline spanning multiple platform generations.
- **Risks:** Behavior changes when NHLT plugin is absent can produce subtly different artifacts; naming suggests variant parity that may depend on external plugin availability.
- **Study notes:** This file encodes cross-generation naming conventions clearly; useful reference for new HDA variant additions.

## `sources/multimedia/sof/tools/topology/topology2/production/tplg-targets-imx8.cmake`
- **Purpose:** Single-entry manifest for i.MX8MP + WM8960 IPC4 topology.
- **Important symbols/config:**
  - Tuple: `imx8-wm8960 -> sof-imx8mp-wm8960`.
  - Defines `SAI_DAI_INDEX=3`, `STREAM_CODEC_NAME=sai3-wm8960-hifi`.
- **Dependencies:** `imx8-wm8960` input topology template availability.
- **Integration role:** Non-Intel branch integrated into same production generation framework.
- **Risks:** Single-point config; wrong DAI index or codec name breaks this platform entirely.
- **Study notes:** Minimal example of non-SDW/non-HDA target declaration.

## `sources/multimedia/sof/tools/topology/topology2/production/tplg-targets-sdca-generic.cmake`
- **Purpose:** Generic SDCA/SDW functional building blocks (jack/amp/mic/HDMI plus feature overlays like echo-ref and crossover).
- **Important symbols/config:**
  - Base full topology `sof-sdw-generic`.
  - Split function topologies: jack-only, `1..4` amp links, mic-only, HDMI ID variants.
  - Feature overlays: amp/jack echo reference (`*_ECHO_REF*`, `SDW_ECHO_REF_DAI`), crossover DSP (`SDW_AMP_XOVER*`, selector/EQIIR params), feedback variants.
- **Dependencies:** `cavs-sdw` template and associated processing parameter definitions referenced by crossover/echo options.
- **Integration role:** Acts like a composable test/bring-up toolkit and reference topology set, not just product-SKU mapping.
- **Risks:** Composability assumptions can fail if IDs/rates/feature flags conflict when combined in deployment workflows.
- **Study notes:** Useful for isolating subsystem behavior (jack, amp, mic, HDMI) before validating full board topologies.

