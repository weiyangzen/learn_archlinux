# Research: sources/gaming/wine/dlls/d3drm/meshbuilder.c

Source group: `group-018643-ec5e77fbb19b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/d3drm/frame.c`
- **Purpose:** Core implementation of `IDirect3DRMFrame` v1/v2/v3 plus helper array COM objects (`FrameArray`, `VisualArray`, `LightArray`) and `IDirect3DRMAnimation` v1/v2 in the same translation unit.
- **Important symbols/configuration:**  
  `identity` matrix constant; affine math helpers (`d3drm_matrix_multiply_affine`, `d3drm_matrix_set_rotation`, `d3drm_vector_transform_affine`); frame tree/state mutators (`AddChild`, `DeleteChild`, `AddLight`, `AddVisual`, transform/scene background/traversal options); animation key storage + search helpers (`d3drm_animation_lookup_key`, range/insert helpers).
- **Dependencies:** `d3drm_private.h`, Wine COM/debug macros, `d3drm_object_*` lifecycle helpers, `d3drm_set_color`, `d3drm_array_reserve`, Direct3DRM interfaces and math types.
- **Integration role:** Owns scene graph node behavior (hierarchy, transforms, attached visuals/lights), exposes compatibility across Frame interface generations, and provides animation object/key container used by higher-level scene loading/render code.
- **Risks / limitations:** Large surface is still `E_NOTIMPL`; several calls ignore reference-frame semantics (`GetTransform` logs and ignores `reference`); loose typing (`AddVisual` casts `IUnknown*` without `QueryInterface`); ownership patterns appear risky (`AddChild`/`DeleteChild` v2 wrappers release caller-passed `IDirect3DRMFrame*`; `d3drm_frame_create` releases `parent_frame` parameter).
- **Study notes:** This file is the behavior center for D3DRM scene nodes; map implemented methods first, then stub clusters by feature (movement/orientation/fog/material/texture/picking) to prioritize completeness work.

### `sources/gaming/wine/dlls/d3drm/light.c`
- **Purpose:** Implementation of `IDirect3DRMLight` object state and COM plumbing.
- **Important symbols/configuration:** Light state setters/getters for type, ARGB color, range, umbra/penumbra, constant/linear/quadratic attenuation; object ctor `d3drm_light_create`.
- **Dependencies:** `d3drm_object_*` metadata/callback support, `d3drm_set_color`, `IDirect3DRM` lifetime management.
- **Integration role:** Provides attachable light objects consumed by frame nodes (`frame.c` stores/references `IDirect3DRMLight*`).
- **Risks / limitations:** `Clone`, enable-frame APIs are stubbed (`E_NOTIMPL`); no validation/clamping on ranges/attenuation values.
- **Study notes:** Mostly a thin state container; correctness mainly depends on caller usage and renderer consumption of stored parameters.

### `sources/gaming/wine/dlls/d3drm/material.c`
- **Purpose:** Implementation of `IDirect3DRMMaterial2` (also serves `IDirect3DRMMaterial` via `QueryInterface`).
- **Important symbols/configuration:** Material channels (`ambient`, `specular`, `emissive`) and `power`; ctor defaults specular to white `(1,1,1)`.
- **Dependencies:** `d3drm_object_*`, `IDirect3DRM` refcount ownership.
- **Integration role:** Material objects are created/filled by mesh loading (`meshbuilder.c`) and bound to mesh groups for rendering properties.
- **Risks / limitations:** `Clone` unimplemented; getter APIs assume non-null output pointers (no defensive null checks).
- **Study notes:** Straightforward data holder; useful as a baseline when debugging material import from `.x` files.

### `sources/gaming/wine/dlls/d3drm/math.c`
- **Purpose:** Exported D3DRM math/color utility functions (color packing/unpacking, quaternion ops, vector ops).
- **Important symbols/configuration:** `D3DRMCreateColorRGB/A`, `D3DRMQuaternionMultiply`, `D3DRMMatrixFromQuaternion`, `D3DRMQuaternionSlerp`, vector arithmetic/cross/dot/modulus/normalize/reflect/rotate/scale.
- **Dependencies:** Standard math (`sin/cos/acos/sqrt/rand`) and macros/helpers from `d3drm_private.h` (`d3drm_set_color`, `RGBA_GET*`).
- **Integration role:** Low-level math primitives reused by scene/mesh code (e.g., normal generation, transform-related operations).
- **Risks / limitations:** Some APIs mutate input vectors (`VectorNormalize`, `QuaternionFromRotation` axis path); `VectorRotate` normalizes output, which can discard original magnitude.
- **Study notes:** Good reference for expected numeric conventions; watch in-place mutation behavior when auditing call sites.

### `sources/gaming/wine/dlls/d3drm/meshbuilder.c`
- **Purpose:** Implements `IDirect3DRMMeshBuilder2/3`, `IDirect3DRMMesh`, and `IDirect3DRMWrap`; includes `.x` template definitions and mesh import path.
- **Important symbols/configuration:**  
  `templates[]` (registered X-file templates); shared allocator `d3drm_array_reserve`; mesh load pipeline (`d3drm_mesh_builder3_Load` → `load_mesh_data`); mesh emission (`CreateMesh` builds groups/material/texture bindings); cleanup helper `clean_mesh_builder_data`.
- **Dependencies:** DirectXFile APIs (`DirectXFileCreate`, `IDirectXFile*`), material/texture creators, `d3drm_object_*`, vector math functions for generated normals, COM cross-interface calls.
- **Integration role:** Main bridge from serialized mesh data to runtime D3DRM mesh objects; also supports incremental builder operations (add vertex/normal, set texture coords, color/material/texture assignment).
- **Risks / limitations:** Many mutator/query APIs are still stubbed; several suspicious interface/refcount mismatches (e.g., `SetMaterial` uses texture interface AddRef/Release on material pointer; mesh group material getter uses texture QI path); texture set/get paths appear to query/store inconsistent interface versions; parser robustness relies on manual buffer walking with limited structural validation.
- **Study notes:** Highest-complexity file in this group. For further study, trace only the implemented “happy path”: `.x` header validation → mesh block parse → normals/materials/UV handling → `CreateMesh` group construction.

