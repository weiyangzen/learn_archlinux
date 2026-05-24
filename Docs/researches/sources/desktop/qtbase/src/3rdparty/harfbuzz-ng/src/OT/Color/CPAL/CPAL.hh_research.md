# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/CPAL/CPAL.hh

Source group: `group-013982-5f9a8467b749`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/CPAL/CPAL.hh](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Color/CPAL/CPAL.hh)

**Purpose**
- Implements HarfBuzz OpenType `CPAL` (Color Palette) table parsing, access, sanitization, and subsetting.
- Supports both CPAL v0 core fields and CPAL v1 tail metadata (palette/color labels and palette flags).

**Important symbols / configuration**
- `HB_OT_TAG_CPAL`: table tag constant.
- `CPALV1Tail`: optional v1 extension with offsets:
  - `paletteFlagsZ`, `paletteLabelsZ`, `colorLabelsZ`
  - APIs: `get_palette_flags`, `get_palette_name_id`, `get_color_name_id`, `collect_name_ids`, `serialize`, `sanitize`.
- `CPAL` main table:
  - Core fields: `version`, `numColors`, `numPalettes`, `numColorRecords`, `colorRecordsZ`, `colorRecordIndicesZ`.
  - Accessors: palette count/color count, palette colors, name/flag lookup.
  - Subset pipeline: `subset()` + internal `serialize()` rewrite color record indices and compact color records.
- Version behavior:
  - `version == 0`: only base structure.
  - `version == 1`: `StructAfter<CPALV1Tail>` is used with barrier checks.

**Dependencies**
- Headers: `hb-open-type.hh`, `hb-ot-color.h`, `hb-ot-name.h`.
- Heavy use of HarfBuzz infra: `hb_array_t`, `hb_map_t`, `hb_set_t`, `hb_vector_t`, `hb_serialize_context_t`, `hb_subset_context_t`, `hb_sanitize_context_t`, offset/sanitize helpers.

**Integration role**
- Feeds color palette data to higher-level OT color APIs (palette colors, labels, flags).
- Participates in subsetting via `hb_subset_context_t` and `c->plan->colr_palettes` (retained color index map), likely coordinated with COLR-layer subsetting so palette records remain aligned with kept layers.

**Risks / edge cases**
- Explicit TODO: offsets in `CPALV1Tail` can be null but are typed as `NNOffset32To`, which is semantically mismatched.
- Size/overflow risk noted by TODO (`limit total final size`); multiplications like `layer_index * population` and `length * population` rely on practical bounds.
- Subsetting fails closed (`false`) when palette data or retained indices are empty; caller behavior must tolerate CPAL omission.
- Correctness depends on synchronization with COLR layer mapping (`first_color_to_layer_index`); mismatch could corrupt palette lookups.

**Study notes**
- Confirm how `hb_color_t` expects BGRA ordering when copied from `BGRAColor`.
- Trace `c->plan->colr_palettes` producer to understand index semantics (`0xFFFF` sentinel handling).
- Cross-read corresponding COLR subsetting code to verify invariants between layer remap and CPAL record remap.


