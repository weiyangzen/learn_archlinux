# Research: sources/multimedia/sof/src/audio/tdfb/tune/sof_example_line_0mm36mm146mm182mm.m

Source group: `group-025816-b7f9096b7123`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/tdfb/tune/README.md`
- **Purpose:** Operator guide for generating TDFB tuning blobs (passthrough, single-beam, dual-beam) for topology, `sof-ctl`, and UCM outputs.
- **Important symbols/config:** `./sof_example_all.sh`; direct Octave/Matlab commands; links to TDFB algorithm docs.
- **Dependencies:** Octave or Matlab (+ signal processing package).
- **Integration role:** Entry point documentation tying together all tuning scripts in this directory.
- **Risks:** Runtime is long (~30 min); mixed command examples (`tools/tune/tdfb` vs current path naming) may confuse users.
- **Study notes:** Good map of generation flow and expected artifact classes.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_array_circ.m`
- **Purpose:** Build circular microphone geometry coordinates from mic count and radius.
- **Important symbols/config:** `bf.mic_n`, `bf.mic_r`, wrapped `bf.mic_angle`, derived `bf.mic_x/y/z`, computed `bf.mic_d`.
- **Dependencies:** Matlab/Octave trig helpers (`cosd`, `sind`).
- **Integration role:** Geometry pre-step used by `sof_bf_design` when `bf.array='circular'`.
- **Risks:** Assumes at least two mics for `bf.mic_d` calculation; no explicit validation.
- **Study notes:** Angle wrapping to `[-180,180]` is used for consistent steering semantics.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_array_line.m`
- **Purpose:** Generate centered linear-array coordinates.
- **Important symbols/config:** `bf.mic_n`, `bf.mic_d`; outputs line on Y axis, centered around 0.
- **Dependencies:** `linspace`.
- **Integration role:** Geometry backend for line arrays in `sof_bf_design`.
- **Risks:** No input guards for invalid `mic_n`/`mic_d`.
- **Study notes:** Produces symmetric geometry by construction, useful for ±azimuth beams.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_array_lshape.m`
- **Purpose:** Generate L-shaped array geometry from per-axis mic counts/spacings.
- **Important symbols/config:** `bf.mic_nxy`, `bf.mic_dxy`; shared corner (`sum(...)-1`); centering via mean subtraction; `bf.mic_d=max(bf.mic_dxy)`.
- **Dependencies:** Loop-based coordinate generation.
- **Integration role:** Optional geometry mode (`bf.array='lshape'`) before filter design.
- **Risks:** Header comment says `mic_rxy` but code uses `mic_dxy`; doc/code mismatch can misconfigure runs.
- **Study notes:** Shared-corner convention avoids duplicate mic at origin.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_array_rect.m`
- **Purpose:** Generate rectangular grid mic geometry.
- **Important symbols/config:** `bf.mic_nxy`, `bf.mic_dxy`; indexing formula `n=x+nx*(y-1)`; mean-centering; `bf.mic_d=max(...)`.
- **Dependencies:** Nested loops.
- **Integration role:** Rectangle geometry path in `sof_bf_design`.
- **Risks:** Header comment mentions `mic_rxy` but implementation expects `mic_dxy`.
- **Study notes:** Coordinates are intentionally centered after grid generation.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_array_rot.m`
- **Purpose:** Apply 3D Euler-like rotations (X, then Y, then Z) to mic coordinates.
- **Important symbols/config:** `bf.array_angle` in degrees, converted to radians; in-place updates of `bf.mic_x/y/z`.
- **Dependencies:** Basic trig; rotation matrix equations from Wikipedia.
- **Integration role:** Post-geometry transform in `sof_bf_design`.
- **Risks:** Rotation order is fixed and non-commutative; callers must know convention.
- **Study notes:** Useful for modeling physical device tilt/orientation without redefining array geometry.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_array_xyz.m`
- **Purpose:** Normalize user-provided arbitrary XYZ array coordinates.
- **Important symbols/config:** `bf.mic_n=length(bf.mic_x)`; mean-centering x/y/z.
- **Dependencies:** Requires caller to provide coordinate vectors.
- **Integration role:** `bf.array='xyz'` path for custom/non-uniform arrays.
- **Risks:** No explicit length consistency checks across x/y/z vectors.
- **Study notes:** Centering keeps coordinate system origin at array centroid.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_blob_pack.m`
- **Purpose:** Serialize beamformer config (`bf`) into packed binary blob with ABI header for IPC3/IPC4.
- **Important symbols/config:** Validates `num_filters/output_channels/output_streams`; handles endianness; packs header + FIRs + routing maps + optional beam-off map + steering tuples + mic coordinates (Q4.12).
- **Dependencies:** `sof_get_abi`; internal `w16b` (`w32b` defined but unused).
- **Integration role:** Core binary packer used by export stage.
- **Risks:** Implicit assumption that required fields are set and sizes match; line-array-specific angle enum adjustment is embedded here (cross-layer coupling).
- **Study notes:** Blob layout and field order are critical compatibility surface with firmware ABI.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_defaults.m`
- **Purpose:** Central default-parameter factory for TDFB design/export scripts.
- **Important symbols/config:** Acoustic/design params (`fs`, `c`, `fir_length`, window settings, steering defaults), output paths for topology/ctl/UCM, routing defaults, angle enum defaults.
- **Dependencies:** `fullfile`.
- **Integration role:** Base config for nearly all example and builder functions.
- **Risks:** Many mutable fields; accidental stale defaults can silently affect outputs.
- **Study notes:** Path defaults are relative and assume this script’s working-directory context.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_design.m`
- **Purpose:** Main beamformer design engine: geometry setup, superdirective/delay-sum synthesis, FIR extraction/windowing, response metrics, optional plotting and simulation-data generation.
- **Important symbols/config:** `bf.array`, `bf.type` (`SDB`/`DSB`), `bf.steer_az/el`, `bf.fir_length`, `bf.mu_db`, `bf.type_filt`, `bf.create_simulation_data`; helper functions (`source_xyz`, `delay_from_source`, `rotate_sound_source`, etc.).
- **Dependencies:** `sof_bf_paths`, geometry helpers, signal-processing ops (`svd`, `ifft/fft`, window functions, `freqz`, `grpdelay`, `butter`, `interp`, `audiowrite`/raw writer).
- **Integration role:** Produces `bf.w` and analysis outputs consumed by `sof_bf_export`.
- **Risks:** White-noise gain block computes `wng = num / denom2` (uses prior DI denominator variable instead of `denom`), likely correctness bug; heavy runtime/plot windows for large batches.
- **Study notes:** Supports multi-angle designs by looping single-angle core and stacking filters as 3D tensor.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_export.m`
- **Purpose:** Quantize designed FIRs, append optional beam-off preset, pack IPC3/IPC4 blobs, and write all requested artifact formats.
- **Important symbols/config:** Auto-fills missing routing maps; `sof_eq_fir_blob_quant`; `sof_bf_blob_pack`; writers `sof_alsactl_write`, `sof_tplg_write`, `sof_tplg2_write`, `sof_ucm_blob_write`.
- **Dependencies:** `sof_bf_paths` for common/tool functions.
- **Integration role:** Final artifact emission stage used by example scripts.
- **Risks:** Default `output_channel_mix_beam_off` requires exact channel/filter parity unless explicitly provided.
- **Study notes:** Handles both topology generations (`tplg1`/`tplg2`) and both IPC control formats.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_filenames_helper.m`
- **Purpose:** Deterministically generate output filenames and per-angle simulation/data file names from array parameters and steering angles.
- **Important symbols/config:** Geometry-specific naming (`line/circular/rectangle/lshape/xyz`), `angles_to_str`, `numpm`, optional custom `id`.
- **Dependencies:** `fullfile`.
- **Integration role:** Naming utility used before design/export across examples.
- **Risks:** Naming depends on rounded mm/degree values; close variants can collide.
- **Study notes:** Also prepares human-readable `bf.array_id` labels used in plots/titles.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_line2_two_beams.m`
- **Purpose:** Build and export 2-mic dual-beam stereo configuration by designing two single-beam configs then merging.
- **Important symbols/config:** `prm.add_beam_off`, `prm.type`, channel maps for beam 1 (L) and beam 2 (R), shared input channels `[0 1]`.
- **Dependencies:** `sof_bf_defaults`, `sof_bf_filenames_helper`, `sof_bf_design`, `sof_bf_merge`, `sof_bf_export`.
- **Integration role:** Reusable constructor used by `sof_example_two_beams*`.
- **Risks:** Depends on external `fn` naming struct correctness; typo in comment (`add_beam_beam_off`) vs actual field name.
- **Study notes:** Beam-off map keeps passthrough-like stereo fallback on first beam block.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_line4_two_beams.m`
- **Purpose:** Same pattern as line2 variant for 4-mic arrays.
- **Important symbols/config:** 4-channel input maps; beam-off map `[1 0 0 2]` on first beam, zeros on second.
- **Dependencies:** Same stack as line2 helper.
- **Integration role:** Dual-beam builder for common 4-mic devices.
- **Risks:** Comment inconsistency (“Input two channels” in one 4-element map comment) can mislead.
- **Study notes:** Encodes passive stereo beam-off behavior via edge microphones.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_merge.m`
- **Purpose:** Merge two designed beamformers into one config (filters + routing metadata).
- **Important symbols/config:** Concatenates `w`, `input_channel_select`, `output_channel_mix`, `output_stream_mix`; recomputes `num_filters/output_channels/output_streams`.
- **Dependencies:** Basic Matlab ops (`union`, `log`).
- **Integration role:** Required step for all dual-beam exports.
- **Risks:** `num_output_channels` derived from max bitmask via log2 math assumes valid power-of-two channel masks.
- **Study notes:** Supports both 2D and 3D `w` shapes (single-angle or multi-angle).

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_bf_paths.m`
- **Purpose:** Toggle Matlab/Octave search paths for shared tooling.
- **Important symbols/config:** Adds/removes `tools/tune/common`, `eq_iir/tune`, `test_utils`, `std_utils`.
- **Dependencies:** Relative path layout of SOF repository.
- **Integration role:** Environment bootstrap used around design/export.
- **Risks:** Relative paths assume caller working directory in this tune tree.
- **Study notes:** Keeps path pollution controlled by explicit enable/disable calls.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_example_all.sh`
- **Purpose:** Batch runner to generate all standard TDFB example outputs.
- **Important symbols/config:** `CONFIG_LIST`; chooses Octave (`--no-window-system`) first, then Matlab (`-batch`).
- **Dependencies:** Shell, Octave or Matlab on PATH.
- **Integration role:** Top-level automation entrypoint referenced by README.
- **Risks:** Uses bare script names from current dir; must run in correct directory context.
- **Study notes:** `set -e` ensures fail-fast behavior across long batch runs.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_example_circular_array.m`
- **Purpose:** Generate single-beam circular-array blobs for 16k/48k configurations.
- **Important symbols/config:** `circular_one_beam(fs, r, n, fir_length, az)` with `az=-180:30:150`; n=8, r=100 mm in current calls.
- **Dependencies:** Core defaults/design/export helpers.
- **Integration role:** Example recipe for circular geometry artifacts.
- **Risks:** Header text says “6 microphones and radius 30 mm” but implementation uses 8 mics / 100 mm.
- **Study notes:** Keeps stereo dual-mono output for compatibility with test scripts.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_example_direction_emphasis.m`
- **Purpose:** Design and export IIR emphasis filters used by direction-estimation/cross-correlation path.
- **Important symbols/config:** Calls `tdfb_emphasis` for 48k/16k; HP2+LP2 PEQ chain (800–4000 Hz); exports C headers.
- **Dependencies:** EQ toolchain (`eq_defaults`, `eq_compute`, `eq_iir_blob_*`, `export_c_eq_uint32t`), plus `addpath('../eq')`.
- **Integration role:** Adjacent (not main TDFB FIR beam blob path) utility for related direction-processing filters.
- **Risks:** Function name is `example_direction_emphasis` while file is `sof_example_direction_emphasis.m`; Matlab naming conventions may require care when invoking.
- **Study notes:** Separate pipeline from FIR beamformer export; produces embedded header artifacts.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_example_line_0mm36mm146mm182mm.m`
- **Purpose:** Generate blobs for non-uniform 4-mic linear geometry (positions 0/36/146/182 mm).
- **Important symbols/config:** Uses `bf.array='xyz'` with explicit coordinates; manual angle enum override (`mult=15`, `offs=-90`) to mimic line semantics.
- **Dependencies:** Defaults, filename helper (custom id), design, export.
- **Integration role:** Device-specific bespoke tuning example.
- **Risks:** Custom geometry relies on correct channel order matching physical mic layout.
- **Study notes:** Demonstrates how to handle irregular spacing by bypassing uniform line generator.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_example_line_array.m`
- **Purpose:** Generate broad matrix of one-beam line-array blobs across sample rates, mic counts, spacings, and FIR lengths.
- **Important symbols/config:** `line_one_beam`; azimuth sweep `-90:15:90`; 2-mic and 4-mic presets.
- **Dependencies:** Defaults + filename/design/export helpers.
- **Integration role:** Primary standard catalog generator for line-array single-beam artifacts.
- **Risks:** Large batch could be time-consuming; many outputs increase chance of stale artifact confusion.
- **Study notes:** Beam-off stereo fallback chooses edge mics (`[1 ... 2]`) for passive stereo effect.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_example_pass_config.m`
- **Purpose:** Export passthrough blobs (no beamforming effect) for line2, line4, and line4-to-line2 channel mapping.
- **Important symbols/config:** Minimal FIRs with first tap `1`; explicit routing matrices; `beam_off_defined=0`.
- **Dependencies:** Defaults + export path.
- **Integration role:** Provides baseline/non-processing configs for topologies and control interfaces.
- **Risks:** Manual low-level struct assembly means wrong field combination can silently produce invalid routing.
- **Study notes:** Useful reference for minimum required `bf` fields to export a valid blob.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_example_two_beams.m`
- **Purpose:** Comprehensive dual-beam generator for multiple arrays/rates, including line2/line4/circular/custom-xyz variants.
- **Important symbols/config:** `prm.type='SDB'`; main az set `[5 15 30 90]`; additional forced-processing ±90 exports with `add_beam_off=0`.
- **Dependencies:** `sof_bf_line2_two_beams`, `sof_bf_line4_two_beams`, local `circular_two_beams`, `line_xyz`, plus core design/export stack.
- **Integration role:** Main stereo dual-beam production script used in batch runs.
- **Risks:** Very broad output set; mistakes in one helper propagate to many generated artifacts.
- **Study notes:** Shows practical multi-beam composition pattern: design independently then merge/export.

## `sources/multimedia/sof/src/audio/tdfb/tune/sof_example_two_beams_default.m`
- **Purpose:** Generate generic/default dual-beam blobs (DSB, ±10°) for unknown devices with only mic-count assumption.
- **Important symbols/config:** `prm.type='DSB'`, `prm.add_beam_off=1`; line2 default spacing 50 mm; line4 default spacing 40 mm.
- **Dependencies:** `sof_bf_line2_two_beams`, `sof_bf_line4_two_beams`.
- **Integration role:** Fallback configuration set when bespoke geometry tuning is unavailable.
- **Risks:** “Generic” spacing assumptions may not match real hardware and can reduce beam quality.
- **Study notes:** Explicitly positioned as acceptable user-focused stereo fallback, not precision device tuning.

