# Research: sources/gaming/wine/dlls/d3dx9_36/tests/mesh.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3dx9_36/tests/mesh.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3dx9_36/tests/mesh.c/chunk-c388366ea497-00001-of-00002_research.md` |
| 2 | 262144-457663 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3dx9_36/tests/mesh.c/chunk-c388366ea497-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c388366ea497-00001-of-00002`

## `sources/gaming/wine/dlls/d3dx9_36/tests/mesh.c` (Chunk `00001/00002`)

### Purpose
Large Wine conformance test file for `d3dx9_36` mesh/math APIs. It validates behavior against native D3DX9 across:
- bounds/intersection math,
- FVF/declaration conversion,
- mesh creation/loading/generation,
- text-to-mesh generation,
- skinning and adjacency/point-rep conversions.

This chunk includes most test infrastructure plus many full test groups, ending mid-function at `check_vertex_components()`.

### Important symbols / configuration
- Tolerance & compare helpers:
  - `admitted_error`, `compare()`, `compare_vec*()`, `check_floats_()`.
- Context/resource scaffolding:
  - `struct test_context`, `new_test_context()`, `free_test_context()`.
  - `struct mesh`, `new_mesh()`, `free_mesh()`, `compare_mesh()`.
- Debug controls:
  - `TRACECALLBACK` gated by `WINETEST_DEBUG > 1`.
- Core validation helpers:
  - buffer checks (`check_vertex_buffer_`, `check_index_buffer_`),
  - material/effect/adjacency checks,
  - declaration/FVF roundtrip testers (`test_decl_to_fvf`, `test_fvf_to_decl`).
- Hierarchy loading callbacks:
  - `ID3DXAllocateHierarchyImpl_*`,
  - `ID3DXLoadUserData` test implementation and capture structs.
- Geometry reference builders:
  - `compute_box/polygon/sphere/cylinder/torus`,
  - text outline and mesh builders (`create_outline`, `compute_text_mesh`).

### Dependencies
- Direct3D9 / D3DX9 COM APIs (`d3dx9.h`, `ID3DXMesh`, `ID3DXSkinInfo`, etc.).
- Wine test harness (`wine/test.h`: `ok`, `skip`, `todo_wine`, context push/pop).
- X-file template GUID headers (`rmxftmpl.h`, `rmxfguid.h`).
- Win32 GDI for glyph outlines (`GetGlyphOutline`, `OUTLINETEXTMETRICA`, font selection).
- C runtime math/memory (`sinf`, `cosf`, `sqrt`, `malloc`, `memcmp`, etc.).

### Integration role
Acts as a behavioral contract for Wine’s D3DX mesh implementation:
- locks down return codes (`D3D_OK`, `D3DERR_INVALIDCALL`, `E_FAIL`),
- locks down data layout/vertex semantics and generated topology,
- catches native quirks (ignored flags/usages, edge-case acceptance/rejection),
- supports regression tracking (`todo_wine` marks known gaps).

### Risks / fragility points
- Heavy floating-point exactness pressure (some checks are strict, some epsilon-based).
- Complex reference mesh generators can encode assumptions about winding/order.
- Some tests intentionally mirror native oddities (including acceptance of “invalid” declarations), which can be counterintuitive.
- Text mesh tests depend on font/GDI behavior; environment differences can affect stability.
- Callback/container deep-copy logic is intricate; memory ownership mistakes would be easy to introduce.

### Study notes
- Read this file as layered:
  1. generic comparators/context setup,
  2. declarator/FVF and primitive tests,
  3. X-loader/hierarchy/material/effect handling,
  4. procedural geometry baselines,
  5. text tessellation reconstruction,
  6. skinning + adjacency/point-rep conversions.
- For implementation work, the most specification-dense areas in this chunk are:
  - `test_fvf_decl_conversion()`,
  - `D3DXLoadMeshTest()`,
  - `test_update_semantics()`,
  - `test_create_skin_info()`,
  - `test_convert_*adjacency*` and `test_convert_*point_reps*`.
- Chunk ends before completion of low-level vertex-component validation helpers (`check_vertex_components`), so type-conversion coverage likely continues in chunk 2.

### Chunk 2: `chunk-c388366ea497-00002-of-00002`

## CHUNK Notes: `sources/gaming/wine/dlls/d3dx9_36/tests/mesh.c` (chunk-c388366ea497-00002-of-00002)

### Purpose
This chunk is the heavy conformance matrix for Wine’s D3DX9 mesh behavior. It validates:
- Vertex welding semantics (`D3DXWeldVertices`) across many declaration types and epsilon/flag combinations.
- Mesh declaration/type conversion via `ID3DXMesh::CloneMesh`.
- Mesh validity, face/vertex optimization, normal generation, frame lookup, skin mesh loading from X-file data, and inplace optimize behavior.

It acts as regression protection for native-D3DX-compatible edge cases, including many historically inconsistent behaviors (`todo_wine` markers).

### Important symbols and configuration
- `check_vertex_components(...)`: central comparator for vertex payloads by `D3DVERTEXELEMENT9` type; supports float, packed, normalized, color, half, DEC3N/UDEC3, etc.
- `test_weld_vertices()`:
  - Uses ~30 table-driven cases (`tc[]`) with different vertex formats, flags, epsilons, usage indices, and 16/32-bit index buffers.
  - Key flags: `D3DXWELDEPSILONS_WELDALL`, `WELDPARTIALMATCHES`, `DONOTREMOVEVERTICES`, `DONOTSPLIT`.
  - Explicitly probes type-specific epsilon interpretation (e.g., D3DCOLOR vs UBYTE4 vs normalized formats).
- `test_clone_mesh()`:
  - Large conversion matrix from one declaration to another.
  - Verifies declaration equality/length/vertex size and converted vertex contents.
  - Tests `D3DXMESH_VB_SHARE` compatibility and invalid-call behavior when declaration changes.
- `test_compute_normals()`:
  - Abstracts two implementations: `D3DXComputeNormals` and `D3DXComputeTangentFrameEx(...CALCULATE_NORMALS...)`.
  - Validates behavior with/without adjacency, weighting modes (`WEIGHT_BY_AREA`, `WEIGHT_EQUAL`), and unusual declarations for position/normal.
- Other targeted tests:
  - `test_valid_mesh()`, `test_optimize_faces()`, `test_optimize_vertices()`
  - `test_D3DXFrameFind()` traversal and case sensitivity behavior.
  - `test_load_skin_mesh_from_xof()` minimal and empty mesh paths.
  - `test_mesh_optimize()` checks `OptimizeInplace` adjacency and remap output.
- Entrypoint `START_TEST(mesh)` includes this chunk’s tests in overall suite order.

### Dependencies
- Direct3D9 / D3DX9 COM interfaces and helpers:
  - `ID3DXMesh`, `ID3DXBuffer`, `ID3DXSkinInfo`, `ID3DXAnimationController`, `ID3DXKeyframedAnimationSet`, `ID3DXFile*`.
  - APIs such as `D3DXWeldVertices`, `D3DXComputeTangentFrameEx`, `D3DXLoadSkinMeshFromXof`, `D3DXOptimizeFaces`, `D3DXOptimizeVertices`.
- Local test infrastructure:
  - `new_test_context()`, `free_test_context()`, `init_test_mesh()`, assertion macros `ok()/ok_()/skip()/todo_wine`.
  - Utility conversion helpers (`dword_to_udec3`, `init_dec3n_dword`, etc.) from earlier file content.
- Windows runtime primitives (`CreateWindowA`, D3D device creation) for certain load/skin tests.

### Integration role
- This is a compatibility contract layer for Wine’s `d3dx9_36` mesh implementation.
- Dense table-driven expectations make behavior drift visible when changing vertex declaration handling, weld epsilon logic, normal computation, or optimization.
- Serves as de facto executable spec for format conversion defaults (fill zeros/ones, clamping, normalization, truncation/wrapping quirks).

### Risks and fragility
- Extremely sensitive numeric expectations (half-float rounding, normalized conversions, float epsilons).
- Some cases intentionally reflect native oddities or undefined-ish behavior; `todo_wine` indicates known divergence risk.
- Manual cleanup paths are complex (lock/unlock/release in many branches); future edits can introduce leaks or double-unlock bugs.
- Copy/paste hazards in large case tables (example typo/comment mismatch risk in numbered tests).
- Behavioral assumptions around usage-index capping and color handling are subtle and easy to regress.

### Study notes
- Read this chunk as grouped suites:
  - Welding semantics matrix.
  - Clone/declaration conversion matrix.
  - Normal generation parity (two algorithms).
  - Misc mesh utility/loader behaviors.
- For implementation work, use a “single test case isolate” workflow: pick one `tc[i]`, replicate declaration + expected vectors, then compare native/Wine.
- Track type conversion rules separately by source/target declaration type; this chunk encodes canonical expected outputs.
- Treat `todo_wine` assertions as active compatibility backlog, not noise.
