# Research: sources/multimedia/sof/app/compr/all_codecs.conf

Source group: `group-025677-1d8099c24999`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/app/compr/README.txt`

- **Purpose**: Defines how to enable Cadence codec support in SOF firmware builds using Kconfig overlay files in this directory.
- **Important symbols/config**: Documents overlay intents (`cadence.conf`, `mp3.conf`, `aac.conf`, `vorbis.conf`, `all_codecs.conf`) and build invocation via `scripts/xtensa-build-zephyr.py -o ...`.
- **Dependencies**: Requires external prebuilt Cadence libraries at `sof/../cadence_libs/` (relative to SOF project root).
- **Integration role**: Serves as operator-facing build guidance; overlays are composed at build time (including multiple `-o` flags).
- **Risks**:
  - Relative-path dependency is fragile if repo layout differs.
  - No validation guidance for missing `.a` libraries; likely build-time failures only.
  - “All codecs” list is static and can drift if new codec overlays are added later.
- **Study notes**: This README is the control-plane doc for codec feature gating. Pair it with Kconfig definitions of `CONFIG_CADENCE_CODEC*` and build script overlay merge behavior.

---

## `sources/multimedia/sof/app/compr/aac.conf`

- **Purpose**: Enables Cadence AAC decoder support.
- **Important symbols/config**:
  - `CONFIG_CADENCE_CODEC=y` (base Cadence module)
  - `CONFIG_CADENCE_CODEC_AAC_DEC=y`
  - `CONFIG_CADENCE_CODEC_AAC_DEC_LIB="../cadence_libs/xa_aac_dec.a"`
- **Dependencies**: External static library `xa_aac_dec.a`.
- **Integration role**: Drop-in overlay for AAC decode capability, combinable with other overlays via repeated `-o`.
- **Risks**:
  - Hardcoded relative lib path.
  - Decoder-only; no AAC encoder option here.
- **Study notes**: Confirms per-codec pattern: feature toggle + explicit library path.

---

## `sources/multimedia/sof/app/compr/all_codecs.conf`

- **Purpose**: Enables the full documented Cadence codec set in one overlay.
- **Important symbols/config**:
  - Base: `CONFIG_CADENCE_CODEC=y`
  - MP3: `*_MP3_DEC`, `*_MP3_ENC` and corresponding `*_LIB` paths
  - AAC: `*_AAC_DEC` + lib path
  - Vorbis: `*_VORBIS_DEC` + lib path
- **Dependencies**: `xa_mp3_dec.a`, `xa_mp3_enc.a`, `xa_aac_dec.a`, `xa_vorbis_dec.a` in `../cadence_libs/`.
- **Integration role**: Convenience aggregate overlay to avoid stacking multiple codec-specific overlays.
- **Risks**:
  - Broad enablement may increase firmware footprint versus minimal overlays.
  - Single missing library can break the entire “all codecs” build variant.
- **Study notes**: Useful as canonical list of currently supported Cadence codec artifacts in this subtree.

---

## `sources/multimedia/sof/app/compr/cadence.conf`

- **Purpose**: Enables only base Cadence codec module support.
- **Important symbols/config**: `CONFIG_CADENCE_CODEC=y`.
- **Dependencies**: No codec-specific library path declared here.
- **Integration role**: Baseline overlay for platforms/builds needing framework/module enablement without selecting individual codecs.
- **Risks**: Ambiguity for users expecting functional codecs from base enable alone.
- **Study notes**: Minimal toggle; good reference for separating module enablement from codec selection overlays.

---

## `sources/multimedia/sof/app/compr/mp3.conf`

- **Purpose**: Enables Cadence MP3 decode and encode.
- **Important symbols/config**:
  - `CONFIG_CADENCE_CODEC=y`
  - `CONFIG_CADENCE_CODEC_MP3_DEC=y`
  - `CONFIG_CADENCE_CODEC_MP3_DEC_LIB="../cadence_libs/xa_mp3_dec.a"`
  - `CONFIG_CADENCE_CODEC_MP3_ENC=y`
  - `CONFIG_CADENCE_CODEC_MP3_ENC_LIB="../cadence_libs/xa_mp3_enc.a"`
- **Dependencies**: MP3 decoder and encoder static libraries.
- **Integration role**: Targeted overlay for MP3 full path (decode + encode).
- **Risks**:
  - Build breakage if one MP3 artifact is missing.
  - Coupled enablement (both dec+enc) may be more than some use-cases require.
- **Study notes**: Demonstrates multi-feature overlay structure within one codec family.

---

## `sources/multimedia/sof/app/compr/vorbis.conf`

- **Purpose**: Enables Cadence Vorbis decoder support.
- **Important symbols/config**:
  - `CONFIG_CADENCE_CODEC=y`
  - `CONFIG_CADENCE_CODEC_VORBIS_DEC=y`
  - `CONFIG_CADENCE_CODEC_VORBIS_DEC_LIB="../cadence_libs/xa_vorbis_dec.a"`
- **Dependencies**: `xa_vorbis_dec.a` external library.
- **Integration role**: Decoder-specific overlay for Vorbis capability.
- **Risks**:
  - Relative library path coupling to expected workspace layout.
  - No encoder counterpart indicated in this subtree.
- **Study notes**: Follows same per-codec convention as AAC: base module + decoder toggle + fixed `.a` path.

