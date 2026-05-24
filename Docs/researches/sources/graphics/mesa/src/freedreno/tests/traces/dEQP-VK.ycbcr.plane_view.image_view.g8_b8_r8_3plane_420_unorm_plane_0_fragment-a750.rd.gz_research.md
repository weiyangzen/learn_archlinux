# Research: sources/graphics/mesa/src/freedreno/tests/traces/dEQP-VK.ycbcr.plane_view.image_view.g8_b8_r8_3plane_420_unorm_plane_0_fragment-a750.rd.gz

Source group: `group-020951-37711b0c7413`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/freedreno/tests/traces/dEQP-VK.ycbcr.plane_view.image_view.g8_b8_r8_3plane_420_unorm_plane_0_fragment-a750.rd.gz`

**Purpose**
- Binary freedreno replay/capture artifact for a Vulkan dEQP YCbCr plane-view test case (`...plane_0_fragment...`) on A750-class hardware.
- Used as regression input for decode tooling, not as source code.

**Important symbols/configuration**
- Filename encodes scenario and target variant:
  - `dEQP-VK.ycbcr.plane_view.image_view.g8_b8_r8_3plane_420_unorm_plane_0_fragment`
  - `-a750` suffix indicates GPU generation target in this capture set.
- Gzip metadata confirms embedded original member name:
  - `blob_dEQP-VK.ycbcr.plane_view.image_view.g8_b8_r8_3plane_420_unorm_plane_0_fragment.rd`
- Size/profile observed:
  - compressed `245124` bytes, uncompressed `258043` bytes.

**Dependencies**
- Consumed by `cffdump` test pipeline in decode tooling:
  - [`decode/meson.build`]( /home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/meson.build:235 ) and [`decode/meson.build`]( /home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/meson.build:246 )
- Test-specific args for this file are pinned to `--draw 5`:
  - [`decode/meson.build`]( /home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/meson.build:236 )
- Decoder CLI supports this filtering and reproducible mode:
  - `--draw` and `--unit-test` in [`cffdump.c`]( /home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/cffdump.c:67 ) and [`cffdump.c`]( /home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/cffdump.c:92 )
- Runtime parse path uses `io_open(...)` + `parse_rd_section(...)`:
  - [`cffdump.c`]( /home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/cffdump.c:250 ) and [`cffdump.c`]( /home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/decode/cffdump.c:262 )

**Integration role**
- Part of `with_tests` decode unit tests (`cffdump-*`) where output is diffed against a checked-in reference log.
- Works as a fixed replay corpus to catch decode/disassembly/reg-state regression for this specific Vulkan YCbCr plane-view path.

**Risks**
- Opaque binary artifact: code review cannot inspect semantic changes directly.
- Test fragility: fixed `--draw 5` and golden log diffs can fail from benign formatter/decoder output changes.
- Hardware-coupled capture (`a750`) may age as parser assumptions or GPU-specific decode logic evolves.

**Study notes**
- Practical inspection commands:
  - `file <trace.rd.gz>`
  - `gzip -l <trace.rd.gz>`
  - `zcat <trace.rd.gz> | xxd -g 1 -l 64`
- To reproduce unit-test behavior, mirror meson invocation: `cffdump --unit-test --draw 5 <trace.rd.gz>`, then compare with the corresponding reference log.

