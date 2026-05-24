# Research: sources/gaming/wine/dlls/d3dx9_36/mesh.c

Source group: `group-018689-2a2ce4a13685`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3dx9_36/mesh.c`

- **Purpose**
  - Implements most of Wine’s D3DX9 mesh layer: `ID3DXMesh` COM object, mesh creation/loading from `.x` data, adjacency/point-rep conversion, optimization/welding, normals/tangent-frame subset, intersection/bounds helpers, and procedural mesh builders (`Box`, `Sphere`, `Cylinder`, `Torus`, `Polygon`, `Text`).
  - Acts as compatibility glue between D3DX9 app expectations and `IDirect3DDevice9` buffers/declarations.

- **Important symbols / configuration**
  - Core object: `struct d3dx9_mesh` with VB/IB, declaration cache, attrib buffer/table, face/vertex counts, options/FVF.
  - Vtable: `D3DXMesh_Vtbl` (full `ID3DXMesh` surface, with partial implementations).
  - Declaration/FVF conversion: `D3DXDeclaratorFromFVF`, `D3DXFVFFromDeclarator`, `D3DXGetFVFVertexSize`, `D3DXGetDeclVertexSize`.
  - Clone/convert path: `d3dx9_mesh_CloneMesh`, `convert_vertex_buffer`, `convert_component`, `convert_float4`.
  - Topology helpers: `GenerateAdjacency`, `ConvertPointRepsToAdjacency`, `ConvertAdjacencyToPointReps`.
  - Optimization/welding: `OptimizeInplace`, `compact_mesh`, `remap_faces_for_attrsort`, `D3DXWeldVertices`.
  - X-file loading pipeline: `parse_mesh` + child parsers (`materials`, `normals`, `texcoords`, `vertex colors`, `skin weights`) feeding `D3DXLoadSkinMeshFromXof` and hierarchy loaders.
  - Procedural builders: `D3DXCreateBox/Sphere/Cylinder/Torus/Polygon/TextW`.
  - Flags heavily control behavior: `D3DXMESH_*`, `D3DXMESHOPT_*`, `D3DXWELDEPSILONS_*`, and local `PROVIDE_*`.

- **Dependencies**
  - Direct3D9 COM interfaces (`IDirect3DDevice9`, VB/IB/declaration APIs).
  - D3DX math/util APIs (`D3DXVec*`, `D3DXMatrix*`, float16 conversion, buffers).
  - DXFile parsing (`ID3DXFileData`, template GUIDs from `rmxfguid.h` / `rmxftmpl.h`).
  - Wine infra (`wine/list.h`, debug channels/macros, helper functions from `d3dx9_private.h`).

- **Integration role**
  - Central implementation for `d3dx9_36` mesh APIs used by games/tools importing meshes, generating primitives/text geometry, optimizing vertex/index layout, and deriving adjacency/normals.
  - Bridges file-level assets (`.x`, resources, memory blobs) into runtime D3D9 mesh objects and optionally frame hierarchies.

- **Risks / notable gaps**
  - Multiple explicit stubs or semi-stubs: `D3DXCleanMesh`, `D3DXValidMesh`, `D3DXIntersect`, `D3DXTessellateNPatches`, strip conversion, teapot (returns sphere), partial optimize paths.
  - `OptimizeInplace` lacks `VERTEXCACHE`/`STRIPREORDER`; `D3DXOptimizeFaces` uses reverse-order placeholder, not real cache optimization.
  - `GetAttributeTable` has an in-code FIXME: copies without respecting caller-provided table capacity.
  - Potential correctness risk in mesh concatenation path (`D3DXLoadMeshFromXInMemory`): index offset accumulation appears face-index-based, which is easy to get wrong vs vertex-base offseting.
  - Some declaration-type/usage handling logs `FIXME` and degrades behavior rather than full parity.
  - Text mesh creation does not implement adjacency output (`E_NOTIMPL` when requested).

- **Study notes**
  - Treat this file as several subsystems: COM mesh object lifecycle, declaration/FVF conversion, topology/optimization, X-file import, procedural generation.
  - Windows-behavior compatibility is often driven by tests (comments mention observed behavior); review those expectations before changing edge-case validation.
  - High-regression zones: index width conversions (16/32-bit), attribute remap consistency, and lock/unlock/error cleanup paths.

