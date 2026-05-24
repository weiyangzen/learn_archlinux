# Research: sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_circular8_100mm_azm180_150_12el0_0_12deg_48khz.m4

Source group: `group-026183-87fdd1a46c38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_circular8_100mm_azm180_150_12el0_0_12deg_16khz.m4`
- **Purpose:** Generated TDFB private blob for an 8-mic circular (100 mm) array, 16 kHz profile, with steering angles encoded in filename (`azm180_150`, `12deg`).
- **Key symbols/config:** `CONTROLBYTES_PRIV(DEF_TDFB_PRIV, bytes "...")`; blob starts with SOF magic (`0x53 0x4f 0x46`), includes repeated filter blocks and terminal routing/index tables.
- **Dependencies:** Relies on SOF topology m4 macros and firmware parser for `DEF_TDFB_PRIV`; not human-meaningful without SOF TDFB struct layout.
- **Integration role:** Selected by topology variant matching this geometry/rate/steering; provides runtime beamformer taps and metadata.
- **Risks/study notes:** Very large literal with many repeated segments; easy to corrupt by manual edits. Validate with binary-structure tooling and confirm this exact 16 kHz file is bound to 16 kHz pipelines.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_circular8_100mm_azm180_150_12el0_0_12deg_48khz.m4`
- **Purpose:** 48 kHz companion of the previous circular8 azimuth preset.
- **Key symbols/config:** Same wrapper/macros and SOF magic; payload is much larger (`0x395c`-class size field in header), with longer FIR sections expected at higher rate.
- **Dependencies:** Same SOF m4 + firmware ABI dependency; paired with 48 kHz topology paths.
- **Integration role:** Supplies high-rate beamforming coefficients for the same physical array and steering family.
- **Risks/study notes:** High duplication increases maintenance risk. Cross-check against 16 kHz variant for intended scaling (length/order), not just filename parity.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_circular8_100mm_pm30deg_16khz.m4`
- **Purpose:** 16 kHz circular8 preset for `pm30deg` steering family (likely ±30° context from naming).
- **Key symbols/config:** Same `DEF_TDFB_PRIV` byte-pack pattern; header indicates 8-element array context and multiple coefficient blocks.
- **Dependencies:** Consumed by SOF TDFB component; depends on exact binary layout expected by firmware.
- **Integration role:** Alternative steering profile for the same circular hardware, chosen by a different topology route/control.
- **Risks/study notes:** Steering intent is only in filename/comments; binary body is opaque. Keep filename/control wiring synchronized.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_circular8_100mm_pm30deg_48khz.m4`
- **Purpose:** 48 kHz variant of circular8 `pm30deg`.
- **Key symbols/config:** Same container pattern; larger payload with many repeated tap sections and ending index/matrix-like metadata tables.
- **Dependencies:** Tied to SOF firmware TDFB parser + topology macro expansion.
- **Integration role:** Enables the `pm30deg` steering behavior in 48 kHz pipelines.
- **Risks/study notes:** Generated data timestamped `28-Jan-2022`; provenance/toolchain is not embedded. Keep regeneration path documented externally.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line2_50mm_azm90_90_13el0_0_13deg_16khz.m4`
- **Purpose:** 16 kHz line-array (2 mics, 50 mm) azimuth preset (`azm90_90`, `13deg`).
- **Key symbols/config:** Header indicates 2-channel/line2 context; contains structured blocks plus explicit offset/index list near tail.
- **Dependencies:** Same SOF `CONTROLBYTES_PRIV`/`DEF_TDFB_PRIV` machinery and TDFB ABI.
- **Integration role:** Beamformer profile for 2-mic geometry in low-rate voice/topology paths.
- **Risks/study notes:** Smaller than circular blobs but still opaque; verify line2 presets are mapped to the correct mixer/control IDs and channel order.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line2_50mm_azm90_90_13el0_0_13deg_48khz.m4`
- **Purpose:** 48 kHz line2 azimuth companion file.
- **Key symbols/config:** Same symbol wrapper; expanded coefficient sections for higher sample rate; retains tail tables/index maps.
- **Dependencies:** SOF topology + firmware ABI compatibility.
- **Integration role:** High-rate counterpart for same 2-mic steering preset.
- **Risks/study notes:** Ensure runtime sample-rate negotiation picks this blob, not 16 kHz, to avoid incorrect beam response.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line2_50mm_pm0_30_90deg_16khz.m4`
- **Purpose:** 16 kHz line2 preset family covering multiple steering directions (`pm0_30_90deg`).
- **Key symbols/config:** Blob includes many zero-heavy sections plus repeated valid filter blocks and compact mapping metadata at end.
- **Dependencies:** Same TDFB macro/ABI path.
- **Integration role:** Likely multiplexed directional options within one coefficient package for 2-mic array controls.
- **Risks/study notes:** Zero-heavy regions may be intentional placeholders; avoid “cleanup” edits. Validate with parser before assuming dead data.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line2_50mm_pm0_30_90deg_48khz.m4`
- **Purpose:** 48 kHz variant for the line2 multi-direction preset family.
- **Key symbols/config:** Similar structure and size class to 16 kHz file in this family, with repeated zero/identity-like areas and end metadata.
- **Dependencies:** SOF TDFB binary schema.
- **Integration role:** Provides same directional option set for 48 kHz line2 pipelines.
- **Risks/study notes:** If 16/48 payloads are near-identical, confirm this is deliberate (not mis-export). Rate mismatch bugs here are subtle.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line2_50mm_pm90deg_16khz.m4`
- **Purpose:** 16 kHz line2 preset for `pm90deg`.
- **Key symbols/config:** Compact blob (`0x029c`-class size), one major coefficient block plus short terminal metadata.
- **Dependencies:** SOF topology macro + firmware TDFB parser.
- **Integration role:** Dedicated fixed-direction profile for 2-mic line array.
- **Risks/study notes:** Minimal metadata means less self-description; correctness depends heavily on external topology routing and naming discipline.

### `sources/multimedia/sof/tools/topology/topology1/m4/tdfb/coef_line2_50mm_pm90deg_48khz.m4`
- **Purpose:** 48 kHz companion for line2 `pm90deg`.
- **Key symbols/config:** Appears structurally very close to 16 kHz variant (same small size class), still wrapped in `DEF_TDFB_PRIV`.
- **Dependencies:** Same SOF m4/ABI path.
- **Integration role:** Used when the pm90 line2 topology runs at 48 kHz.
- **Risks/study notes:** Near-parity with 16 kHz file is a review hotspot; verify export tool actually produced distinct rate-appropriate taps where required.

