### CHUNK: `sources/graphics/mesa/docs/drivers/freedreno/subsampled_final.jpg` (chunk-531fe7223f2c-00008-of-00008)

- **Purpose**
  - Binary tail of a rendered documentation image used in Freedreno `fdm.rst` to illustrate the **final sampled result** after coordinate transform for subsampled images.
  - Embedded at [fdm.rst:174](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/drivers/freedreno/fdm.rst:174), with explanatory context at [fdm.rst:171](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/drivers/freedreno/fdm.rst:171).

- **Important symbols/configuration (from adjacent docs that this image explains)**
  - The image corresponds to transform logic involving `b_o`, aligned `b_o'`, `b_s`, `b_cs`, `tile_align_*`, and apron/slop-space behavior described at [fdm.rst:153](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/drivers/freedreno/fdm.rst:153) onward.
  - It is paired with `subsampled_annotated.jpg` to show before/after interpretation.

- **File/format facts confirmed from repo**
  - JPEG, progressive, 1804x1804, 3 components, size `2,038,976` bytes.
  - Tail bytes in this chunk include JPEG EOI marker `FF D9` (file appears complete/non-truncated).
  - EXIF indicates `software=GIMP 2.10.38` and timestamp metadata.

- **Dependencies**
  - Consumed by Sphinx/reStructuredText figure directive in `fdm.rst`.
  - Rendered output depends on doc build tooling’s image handling; no code/runtime dependency for driver behavior itself.

- **Integration role**
  - Visual evidence for the prose claim: after sampling-space transform, shifted bins produce a coherent final image.
  - Supports understanding of subsampled-space vs rendering-space mapping and custom resolve behavior (`VK_EXT_custom_resolve`) discussed immediately after.

- **Risks**
  - **Doc drift risk**: if equations/algorithm text changes and image is not regenerated, explanation can become misleading.
  - **Large asset risk**: ~2 MB image can slow doc builds/preview and increase repo weight.
  - **Metadata reproducibility risk**: embedded EXIF/tool timestamps may cause noisy diffs if image is re-exported.

- **Study notes**
  - Treat this chunk as opaque binary; semantic value comes from its placement and surrounding narrative, not byte-level inspection.
  - For research, read this image together with [fdm.rst:165-180](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/drivers/freedreno/fdm.rst:165) and compare with `subsampled_annotated.jpg` to map narrative “shifted bins” to final visual outcome.
