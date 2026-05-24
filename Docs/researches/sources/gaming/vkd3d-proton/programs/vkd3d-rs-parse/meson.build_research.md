# Research: sources/gaming/vkd3d-proton/programs/vkd3d-rs-parse/meson.build

Source group: `group-018342-76afbcaed51d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/programs/vkd3d-rs-parse/main.c`

- Purpose: CLI utility that reads a serialized/root-signature payload file, parses it via vkd3d-shader APIs, prints a compatibility hash, and emits a human-readable dump of root-signature contents.
- Important symbols/config:
- `read_root_signature(...)`: Loads entire input file into `vkd3d_shader_code` (`code` + `size`).
- `rs_flags[]`, `desc_flags[]`, `range_flags[]`: Enum-to-string lookup tables for printing D3D12 root-signature/descriptor/range flags.
- `dump_root_signature(...)`: Core formatter for `vkd3d_root_signature_desc2`; prints parameters, descriptor tables, descriptor flags, and static sampler fields.
- `main(...)`: Enforces `argc == 2`, parses via `vkd3d_shader_parse_root_signature_v_1_2_from_raw_payload`, prints hash, frees resources.
- Dependencies:
- Standard C: `stdio.h`, `stdlib.h`, `stdbool.h`, `inttypes.h`.
- Internal headers: `vkd3d_common.h`, `vkd3d_shader.h`.
- External API surface: vkd3d shader/root-signature data types and free/parse functions.
- Integration role: Developer-facing diagnostic tool in the vkd3d-proton program set; useful for inspecting root-signature payloads and verifying parser behavior/hash compatibility.
- Risks/limitations:
- `fseek/ftell` error paths are not checked; `ftell` negative values are not guarded before assigning to `shader->size`.
- Parse failure path leaks `rs.code` (no `vkd3d_shader_free_shader_code` before early return).
- Switch in descriptor-table case falls through to `default` intentionally/implicitly; harmless here but easy to misread.
- Unknown enum values are mostly skipped; static sampler enums printed as raw hex (`TODO` noted in code).
- Study notes:
- Good reference for expected root-signature structure produced by parser v1.2 path.
- Flag tables provide quick mapping of which D3D12 flags vkd3d currently exposes in this tool.
- Output format can be used as a baseline for regression tests/log comparisons if needed.

### `sources/gaming/vkd3d-proton/programs/vkd3d-rs-parse/meson.build`

- Purpose: Defines build/install target for the `vkd3d-rs-parse` executable.
- Important symbols/config:
- `executable('vkd3d-rs-parse', 'main.c', ...)`
- `dependencies: [ vkd3d_shader_dep ]`
- `include_directories: [ vkd3d_private_includes ]`
- `install: true`
- Dependencies: Relies on Meson variables `vkd3d_shader_dep` and `vkd3d_private_includes` being defined by parent build scripts.
- Integration role: Wires this utility into the project’s build graph and installation set, making it available as a shipped tool.
- Risks/limitations:
- No local compile options or feature guards; behavior depends fully on parent project config.
- If private include layout or shader dependency changes upstream, this target can break.
- Study notes:
- Minimal Meson target; useful as a pattern for small internal tooling binaries in this repository.

