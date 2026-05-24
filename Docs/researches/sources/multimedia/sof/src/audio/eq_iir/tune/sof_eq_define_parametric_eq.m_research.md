# Research: sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_define_parametric_eq.m

Source group: `group-025756-16d7ea017235`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/SOF_GUI_README.md`
- Purpose: Documents a known GUI/Octave plotting limitation with impulse response when many poles/zeros overlap.
- Key symbols/config: Problem pattern is 5+ peaking filters at same cutoff/Q, mostly 0 dB, then one slight gain change.
- Dependencies: Octave transfer/response internals (`zp2tf`/response computation behavior).
- Integration role: User guidance for interpreting GUI plots vs actual filter intent.
- Risks: “Haywire” impulse graph can be mistaken for DSP failure; it is often a numerical/plotting artifact.
- Study notes: Treat this as a diagnostic caveat; spread center frequencies/Q to avoid pole-zero pileup during tuning.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/mls_play_config.txt`
- Purpose: Playback-side config for MLS measurement workflow.
- Key symbols/config: `play.ssh`, `play.user`, `play.dir`, `play.dev`, `play.nch`.
- Dependencies: Consumed by `sof_mls_freq_resp.m` config loader.
- Integration role: Controls local/remote playback transport and ALSA device targeting.
- Risks: Wrong device/channel count invalidates measurement matrix and channel labels.
- Study notes: Keep `play.nch` aligned with actual playback path under test.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/mls_rec_config.txt`
- Purpose: Capture-side config for MLS measurement workflow.
- Key symbols/config: `rec.ssh`, `rec.user`, `rec.dir`, `rec.dev`, `rec.nch`, `rec.cal`.
- Dependencies: Consumed by `sof_mls_freq_resp.m`, including optional mic calibration parser.
- Integration role: Defines capture transport, ALSA format context, and calibration correction source.
- Risks: Bad `rec.cal` format/path aborts run or distorts corrected response.
- Study notes: Calibration file expects `<Hz> <dB>` pairs with quoted-comment lines supported.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_cmocka_data_eq_fir.m`
- Purpose: Generates FIR cmocka test assets: chirp input, FIR coefficient blob header, and reference filtered output.
- Key symbols/config: `fs=48e3`, `t=100e-3`, `scale=2^31`, `test_response()`, `scale_saturate()`, `get_chirp()`.
- Dependencies: `sof_eq_paths`, `sof_eq_blob_plot`, FIR blob quant/merge/pack helpers, C header exporters.
- Integration role: Bridges MATLAB/Octave EQ design into reproducible C test vectors for SOF unit tests.
- Risks: Hardcoded relative paths; saturation behavior is intentional and must match firmware fixed-point behavior.
- Study notes: `test_response()` loads FIR from `tools/ctl/ipc3/eq_fir_loudness.txt`, then exports packed IPC blob.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_cmocka_data_eq_iir.m`
- Purpose: Generates IIR cmocka assets similarly to FIR script.
- Key symbols/config: Built-in PEQ chain (`HP2`, `LS2`, `PN2`, `LP2`), `iir_norm_type='peak'`, `iir_norm_offs_db=1`.
- Dependencies: `sof_eq_defaults`, `sof_eq_compute`, `sof_eq_plot`, IIR blob quant/merge/pack, C exporters.
- Integration role: Produces deterministic IIR coeff/reference fixtures for test coverage of runtime IIR EQ path.
- Risks: Same path rigidity; repeated `zp2tf` call is redundant but harmless.
- Study notes: Good entry point to understand end-to-end IIR design + quantize + export pipeline.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_align.m`
- Purpose: Applies dB offset so a response crosses a target point (`f_align`, `m_align`).
- Key symbols/config: `p = find(f < f_align, 'last')+1`, `offs = m_align - m(p)`.
- Dependencies: Used by compute/plot flow.
- Integration role: Normalizes comparisons and combined response alignment.
- Risks: If `f` does not bracket `f_align`, index assumptions can fail.
- Study notes: Alignment is additive in dB domain only; no phase/group-delay adjustment.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_blob_plot.m`
- Purpose: Reads FIR/IIR blob and computes/optionally plots amplitude and group delay per channel assignment.
- Key symbols/config: Auto `eqtype`, default `fs=48k`, log frequency grid, `doplot`.
- Dependencies: `sof_eq_blob_read`, FIR/IIR blob decoders, `freqz`, `grpdelay`.
- Integration role: Main blob validation/inspection tool before deployment.
- Risks: Octave `grpdelay` disabled due known issues; single-frequency input is duplicated then trimmed.
- Study notes: Uses `assign_response` mapping from blob header, so it reflects per-channel preset routing.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_blob_read.m`
- Purpose: Unified reader for `.bin`, `.txt`, and topology `.m4` blob formats.
- Key symbols/config: `fntype` by suffix; `.m4` path adds synthetic TLV header.
- Dependencies: `get_parse_m4` parser, downstream decoders expect uint32 words.
- Integration role: Canonical ingestion point for blob analysis tools.
- Risks: M4 parsing assumes specific text structure/byte ordering; malformed files may silently parse wrong.
- Study notes: TLV shim for `.m4` is compatibility glue for shared decode pipeline.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_coef_quant.m`
- Purpose: Generic fixed-point quantizer with saturation and warnings.
- Key symbols/config: `bits`, `qf`, scale `2^qf`, int64 rounding, clamp to signed range.
- Dependencies: Used by FIR/IIR quantization routines.
- Integration role: Central coefficient numeric safety gate before blob packing.
- Risks: Saturation can materially alter designed response; warnings are non-fatal.
- Study notes: Preserve warning output in CI logs when tuning near headroom limits.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_compute.m`
- Purpose: Core EQ synthesis pipeline (measurement preprocessing, target/error creation, IIR/FIR design, normalization).
- Key symbols/config: `enable_iir`, `enable_fir`, smoothing (`logsmooth_*`), `fir_autoband`, `fir_minph`, biquad max checks.
- Dependencies: `sof_eq_define_parametric_eq`, `sof_eq_compute_response`, `sof_eq_compute_tot_response`, `sof_eq_norm`, interpolation/smoothing helpers.
- Integration role: Heart of all example scripts and GUI/export paths.
- Risks: Many assumptions on input vector shape and frequency coverage; numerical complexity in minimum-phase FIR root handling.
- Study notes: Read helper sequence in order: preprocess -> target/error -> IIR -> FIR -> total response -> normalize.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_compute_response.m`
- Purpose: Convenience response calculator for FIR (`b`) or IIR (`z,p,k`).
- Key symbols/config: Overloaded arg count (`3` vs `5` args), returns magnitude/phase/group delay.
- Dependencies: `freqz`, `grpdelay`, `zp2tf`.
- Integration role: Shared primitive used throughout compute/plot/validate.
- Risks: Octave group delay intentionally replaced with NaNs; callers must tolerate that.
- Study notes: Two call signatures are heavily used; misuse triggers generic parameter error.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_compute_tot_response.m`
- Purpose: Combines FIR and IIR responses and simulates equalized output curves.
- Key symbols/config: `tot_eq_db`, `tot_eq_gd`, aligned `m_eqd`, computed `m_eq_loss`.
- Dependencies: `sof_eq_compute_response`, `sof_eq_align`.
- Integration role: Produces final “achieved vs target” data for plots and export decisions.
- Risks: Alignment point selection directly affects reported loss/absolute level.
- Study notes: Keep in sync with normalization stage, which re-invokes this after gain scaling.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_defaults.m`
- Purpose: Defines default EQ design struct and PEQ type IDs.
- Key symbols/config: IDs `PEQ_*`, filter constraints, normalization modes, default grids and flags.
- Dependencies: Used by nearly every script/function in this directory.
- Integration role: Shared contract for fields expected by compute/plot/export routines.
- Risks: Changing defaults can silently alter all example outputs.
- Study notes: Best quick map of configurable tuning knobs.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_define_parametric_eq.m`
- Purpose: Converts PEQ table rows into aggregate digital filter zeros/poles/gain.
- Key symbols/config: Supports 17 PEQ types, including “Google/CRAS” variants and explicit edge-case guards.
- Dependencies: `butter`, custom biquad formulas, `tf2zp`, bilinear transform wrapper.
- Integration role: Parametric authoring frontend for both GUI and scripted designs.
- Risks: Typo’d “reasonance” naming is cosmetic, but edge-case branches at cutoff/Q limits are behavior-critical.
- Study notes: PEQ matrix column order is `[type freq gain Q]`; not all fields used by all types.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_deploy_to_dut.m`
- Purpose: SCP + SSH wrapper to apply generated EQ config on DUT via `sof-eqctl`.
- Key symbols/config: `target.ip/user/device/control`, temp file path, unix/mac command templates.
- Dependencies: external `scp`, `ssh`, `sof-eqctl`.
- Integration role: Deployment bridge from GUI-generated config to live hardware.
- Risks: No robust input validation/quoting; Windows path is TODO.
- Study notes: Expects passwordless SSH setup.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_fir_blob_decode.m`
- Purpose: Decodes FIR EQ blob headers and response-specific coefficient taps.
- Key symbols/config: ABI header skip via `sof_get_abi`, int16 unpacking from uint32 words, `output_shift`.
- Dependencies: `sof_get_abi`, bit operations, signed conversion helper.
- Integration role: Readback verification for FIR blobs used by plotting and debugging.
- Risks: Header layout assumptions are strict; invalid `resp_n` handling only partly guarded.
- Study notes: Pass-through mode uses `resp_n < 0` -> unity filter.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_fir_blob_merge.m`
- Purpose: Creates FIR blob assembly struct from channel mapping and coefficient payload.
- Key symbols/config: `channels_in_config`, `number_of_responses_defined`, `assign_response`, `all_coefficients`.
- Dependencies: Called before FIR pack/export.
- Integration role: Lightweight schema validation and data bundling.
- Risks: Only checks assign vector length; not coefficient content consistency.
- Study notes: Keep channel count consistent with topology component expectations.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_fir_blob_pack.m`
- Purpose: Packs FIR blob struct into byte stream with ABI header.
- Key symbols/config: `ipc_ver` (3/4), `endian`, even channel constraint, coeff-length multiple-of-4 rule.
- Dependencies: `sof_get_abi`, low-level word-to-byte packing.
- Integration role: Final serialization step for FIR runtime consumption.
- Risks: Strict format constraints; odd channel count rejected.
- Study notes: Emits size diagnostics; useful for IPC payload sanity.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_fir_blob_quant.m`
- Purpose: Quantizes FIR taps and formats a per-response FIR block (`length`, `out_shift`, reserved, coeffs).
- Key symbols/config: `bits` default 16, trailing-zero stripping, padding to multiple of 4.
- Dependencies: `sof_eq_fir_quantize`, `sof_eq_coef_quant`.
- Integration role: Converts floating FIR design into SOF-friendly fixed-point payload.
- Risks: All-zero tail scan can underflow index if entire vector is zero-like.
- Study notes: Output shift chosen from max coefficient magnitude to preserve dynamic range.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_iir_blob_decode.m`
- Purpose: Decodes serialized IIR blob to aggregate numerator/denominator transfer function.
- Key symbols/config: response sections (`num_sections`, 7-word section layout), per-section shift/gain reconstruction.
- Dependencies: `sof_get_abi`, signed conversion helper, convolution assembly.
- Integration role: Primary introspection path for deployed IIR presets.
- Risks: Header/section size mismatches can corrupt decode silently; assumes known ABI layout.
- Study notes: `assign_response` is signed; negative values encode pass-through semantics.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_iir_blob_merge.m`
- Purpose: Creates IIR blob assembly struct.
- Key symbols/config: same shape as FIR merge.
- Dependencies: Called by example scripts and GUI push flow.
- Integration role: Pre-pack validation wrapper.
- Risks: Minimal validation beyond assign length.
- Study notes: Keeps response bundle composition explicit and readable.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_iir_blob_pack.m`
- Purpose: Serializes IIR blob struct to ABI-prefixed bytes.
- Key symbols/config: endianness shifts, header words, channel assignment entries, coefficient words.
- Dependencies: `sof_get_abi`, word-to-byte helper.
- Integration role: Final IIR artifact writer for ctl/topology exports.
- Risks: Typo in error text (`endiannes`) is cosmetic; format assumptions are hard-coded.
- Study notes: Supports IPC3/IPC4 via ABI helper argument.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_iir_blob_quant.m`
- Purpose: Converts global IIR `z,p,k` into scaled SOS sections and quantized SOF section records.
- Key symbols/config: Q2.30 coeffs, Q2.14 gains, per-section gain limiting (`scale_max=-6 dB`), final shift/gain in last section.
- Dependencies: `zp2tf`, `freqz`, `sof_eq_coef_quant`.
- Integration role: Critical numeric bridge from design domain to fixed-point runtime domain.
- Risks: Sorting-based pole/zero pairing is heuristic; not equivalent to robust `zp2sos` pairing for all cases.
- Study notes: Comments explain why custom SOS strategy is used (SNR/scaling behavior).

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_load_dsp_ini.m`
- Purpose: Imports CRAS-style `dsp.ini` `[eq2]` settings into GUI control state.
- Key symbols/config: `preamble_offset`, `config_size`, CRAS->SOF filter mapping table, two channels x eight filters.
- Dependencies: GUI control matrix shape from `sof_gui.m`, `sof_eq_defaults` IDs.
- Integration role: Interop path from existing DSP config to interactive SOF GUI editing.
- Risks: Parser assumes exact ini formatting and section naming; unsupported types skipped.
- Study notes: Defers callback execution to reduce UI flicker, then applies callbacks once.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_norm.m`
- Purpose: Normalizes FIR/IIR gain according to configured criterion (`loudness`, `peak`, `1k`) plus offsets.
- Key symbols/config: weighting via `level_norm_fweight`, `g_iir`, `g_fir`, `*_norm_offs_db`.
- Dependencies: `sof_eq_compute_tot_response`, analog prototype weighting via `butter/freqs`.
- Integration role: Final loudness/headroom control stage before quantization/export.
- Risks: Choice of normalization mode strongly changes perceived output and clipping margin.
- Study notes: Recomputes full response after gain adjustment; downstream consumers should use updated fields.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_paths.m`
- Purpose: Adds/removes shared tune-common helper path.
- Key symbols/config: relative `../../../../tools/tune/common`, `enable` boolean.
- Dependencies: Needed by scripts using export/write helpers in common folder.
- Integration role: Environment bootstrap for examples and cmocka generators.
- Risks: Relative path dependency on current working directory.
- Study notes: Most top-level scripts bracket execution with `sof_eq_paths(1)`/`(0)`.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_eq_plot.m`
- Purpose: Multi-figure visualization of raw/target/achieved responses, FIR/IIR internals, impulse, and group delay.
- Key symbols/config: uses `eq.diff_db`, 1 kHz alignment for overlay comparison, conditional plots by enabled stages.
- Dependencies: `zplane`, `zp2sos`, `sosfilt`, standard plotting.
- Integration role: Main analysis dashboard for design quality checks.
- Risks: Uses Octave-guard for group delay due known inaccuracies; many figures can be heavy in batch runs.
- Study notes: Useful for validating filter-target error and spotting unstable/odd impulse behavior.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_example_fir_eq.m`
- Purpose: End-to-end FIR example generator producing multiple preset blobs (loudness/mid/flat/pass) for IPC3 and IPC4.
- Key symbols/config: `fn` path map, `loudness_fir_eq`, `midboost_fir_eq`, `assign_response` preset routing.
- Dependencies: FIR compute/quant/merge/pack and export helpers (`sof_ucm_blob_write`, `sof_tplg_write`, `sof_tplg2_write`).
- Integration role: Canonical recipe for generating deployable FIR configs and topology includes.
- Risks: Hardcoded relative output paths; relies on external helper availability.
- Study notes: `sof_eq_pack_export()` encapsulates dual IPC export pattern.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_example_iir_bandsplit.m`
- Purpose: Builds a 2-way bandsplit IIR config mapped onto 4 output channels.
- Key symbols/config: low/high designs at 2 kHz via `PEQ_HP2`/`PEQ_LP2`, mapping `[0 0 1 1]`.
- Dependencies: IIR compute/quant/merge/pack and export helpers.
- Integration role: Demonstrates crossover-style multichannel response assignment.
- Risks: IPC3-only export paths in this script (unlike newer dual IPC examples).
- Study notes: Good minimal reference for response bundling/mapping semantics.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_example_iir_eq.m`
- Purpose: Comprehensive IIR preset generator (loudness, bass boost, bandpass, flat, pass-through, HP sweeps, bundle).
- Key symbols/config: multiple `fn.*` outputs, looped `fs/fc/gain` high-pass variants, final multi-response bundle.
- Dependencies: full IIR pipeline + dual IPC export helpers.
- Integration role: Primary production/example source for IIR ctl/topology assets.
- Risks: Large combinational export loops; path assumptions and runtime plotting overhead.
- Study notes: Best file to trace real-world preset authoring and packaging conventions.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_example_lr4.m`
- Purpose: Generates Linkwitz-Riley 4th-order crossover filter banks (different channel orders) for IPC4/topology2.
- Key symbols/config: `fc=2kHz`, duplicated 2nd-order LP/HP sections to form LR4, three assignment layouts.
- Dependencies: IIR compute/quant/merge/pack/export.
- Integration role: Specialized crossover preset generator for multiway speaker routing.
- Risks: Fixed crossover/sample-rate assumptions; naming embeds parameters.
- Study notes: Clear example of producing several assignment variants from same response pair.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_example_spk_eq.m`
- Purpose: Designs combined speaker correction EQ (IIR + FIR) from embedded measurement data and exports both components.
- Key symbols/config: measured `raw_f/raw_m_db`, PEQ notch/shelf/cut filters, FIR band limits and min-phase option.
- Dependencies: `sof_eq_compute`, plotting, FIR/IIR quant/pack/export helpers for both IPC versions.
- Integration role: Reference for practical loudspeaker tuning workflow using measured response.
- Risks: Embedded sample data is illustrative, not generic; topology must place IIR before FIR for intended headroom behavior.
- Study notes: Useful template for replacing embedded data with lab measurement imports.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_export_c_eq_uint32t.m`
- Purpose: Exports packed EQ bytes as C `uint32_t` array header, optionally stripping headers for FW-direct use.
- Key symbols/config: drops first 8-byte TLV, optional `justeq`, optional `howto` provenance comment.
- Dependencies: Used by cmocka/test asset generation flows.
- Integration role: Converts tooling blob output into compile-time C fixtures.
- Risks: Assumes specific ABI/TLV lengths when stripping; must match consumer expectations.
- Study notes: Pads to 4-byte alignment before word conversion.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_export_c_int32t.m`
- Purpose: Exports int32 sample matrices (interleaved channels) to C header arrays.
- Key symbols/config: `interleave()` channel-major to frame-interleaved conversion, length macro emission.
- Dependencies: Used by cmocka chirp/reference generation scripts.
- Integration role: Fixture generation for audio sample vectors in tests.
- Risks: Emits `LL` suffix with `int32_t` declaration; usually accepted but stylistically inconsistent.
- Study notes: Input matrix columns become channel-interleaved stream.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_gui.m`
- Purpose: Octave GUI for interactive biquad tuning per channel, live response plotting, dsp.ini import, DUT push.
- Key symbols/config: 2 channels × 8 biquads, PEQ dropdown mapped to `PEQ_*`, callbacks (`enable`, `dropdown`, `slider`, `edit`), remote deploy form.
- Dependencies: `sof_eq_defaults`, `sof_eq_define_parametric_eq`, `sof_eq_compute`, IIR blob pipeline, deploy/load helpers.
- Integration role: Human-in-the-loop tuning frontend on top of same compute/quant/deploy primitives.
- Risks: Heavy callback state passing via userdata copies; known Octave numerical/plot issues with overlapping poles/zeros; potential syntax fragility in long control constructors.
- Study notes: `build_peq` output matches `sof_eq_define_parametric_eq` schema, making GUI and script flows consistent.

## FILE: `sources/multimedia/sof/src/audio/eq_iir/tune/sof_mls_freq_resp.m`
- Purpose: Measures frequency response using MLS stimulus with optional remote playback/capture and mic calibration.
- Key symbols/config: MLS length/amplitude, chirp markers for sync detection, capture thresholds, `selftest` mode.
- Dependencies: test utils (`sync_chirp`, `find_test_signal`, `mls_calc_resp`), config txt files, ALSA tools (`aplay/arecord`), optional SSH/SCP.
- Integration role: Measurement acquisition path feeding EQ design (`raw_f/raw_m_db`) workflows.
- Risks: Uses `eval` on config files (`get_config`), relies on external tools/network timing, and sync/capture thresholds can fail on noisy setups.
- Study notes: `selftest` is valuable for validating measurement pipeline changes without hardware.

