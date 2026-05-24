### CHUNK Notes: [sources/gaming/wine/dlls/d3d9/tests/visual.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/d3d9/tests/visual.c)

- **Scope of this chunk**
  - Tail of texture-transform validation logic, then full `test_lighting_matrices()`, `test_generated_texcoords()`, `test_blit_format_conversion()`, and `START_TEST(visual)` registration block.

- **Purpose**
  - Verifies nuanced D3D9 visual behavior against native expectations:
  - Texture coordinate generation/transform behavior across FFP and shader combinations.
  - Lighting dependence on view/world transforms and cache invalidation on view changes.
  - Generated texcoords for `D3DTSS_TCI_*` modes.
  - `StretchRect` format-conversion correctness across integer/float render-target formats.
  - Central test entrypoint wires this and many other visual tests into one suite.

- **Important symbols / configuration**
  - Texture transform path:
  - `D3DTSS_TEXTURETRANSFORMFLAGS`, `D3DTSS_TEXCOORDINDEX`, `D3DTTFF_COUNT2..4`, `D3DTTFF_PROJECTED`.
  - `VS_MODE_*` and `PS_MODE_*` permutation loops; special-case skip for known native oddities.
  - Expected values computed with wrapping behavior (`modff`) and projected divide rules.
  - Lighting matrix test:
  - `D3DLIGHT9` spot light at index `123`, `D3DRS_SPECULARENABLE=TRUE`, material power `1.0f`.
  - Explicit `D3DTS_WORLD` then later `D3DTS_VIEW` update to confirm lighting response.
  - Generated texcoords test:
  - Pixel shader 1.1 passes `t0` to output.
  - `D3DTSS_TCI_CAMERASPACEPOSITION`, `...NORMAL`, `...REFLECTIONVECTOR`, `...SPHEREMAP`.
  - Format conversion test:
  - Texture RT pairs with formats including `A8R8G8B8`, `X8R8G8B8`, `R5G6B5`, `A32B32G32R32F`.
  - Uses nontrivial clear `RECT` to avoid optimization masking conversion path.

- **Dependencies**
  - Direct3D9 COM APIs (`IDirect3DDevice9`, textures/surfaces/shaders/vertex declarations).
  - Wine test infrastructure: `ok`, `skip`, `trace`, `winetest_push_context/pop_context`, readback helpers (`get_rt_readback`, `get_readback_color`, `get_readback_vec4`, `release_surface_readback`), `color_match`, `compare_vec4`.
  - Standard math/memory utilities (`fabsf`, `modff`, `memcpy`, `memset`, `memcmp`).

- **Integration role**
  - Acts as regression guardrail for `wined3d`/D3D9 correctness in visually observed pipeline behavior.
  - `START_TEST(visual)` exposes these cases as part of a very broad visual conformance run and logs adapter identity to contextualize failures.

- **Risks / fragility**
  - Hardcoded pixel expectations can be sensitive to driver/runtime variation.
  - Multiple comments acknowledge native quirks/bugs; some cases are skipped or `todo_wine`.
  - Tolerance-based checks and neighbor-texel sampling caveat indicate precision/sampling instability risk.
  - Large monolithic test entrypoint can make failures noisy without context filtering.

- **Study notes**
  - Focus on how expected texcoords are derived per mode; this encodes native D3D9 behavior assumptions.
  - Lighting test is a good reference for matrix-space semantics: light affected by view, not world.
  - Format-conversion test cases provide concrete byte/float expected outputs useful for backend conversion debugging.
  - `START_TEST(visual)` call list is useful for mapping adjacent coverage areas when triaging regressions.
