### `sources/graphics/mesa/src/virtio/venus-protocol/vn_protocol_driver_device.h` (CHUNK `af6fe...00006`)
**Purpose**
- This chunk is generated marshalling code for Venus protocol device-property structs: `sizeof`, `encode`, and `decode` helpers for many `VkPhysicalDevice*Properties*` chain structs.
- It handles both full serialization and `_partial` serialization paths used for selective/output-oriented transfers.

**Important symbols/configuration**
- Repeated helper families:
  - `vn_sizeof_<Struct>[_partial]`
  - `vn_encode_<Struct>[_partial]`
  - `vn_decode_<Struct>`
  - `..._pnext`, `..._self` split.
- Strict structure checks:
  - `assert(val->sType == expected)` and decoded `stype` equality assertions.
- `VkPhysicalDeviceProperties2` pNext chain dispatcher:
  - Large `switch` on `pnext->sType`.
  - Gated by `vn_cs_renderer_protocol_has_extension(<id>)` and `vn_cs_renderer_protocol_has_api_version(...)`.
  - Supports many property structs (mesh/raytracing/vulkan1.4/host image copy/descriptor heap/etc.).
- “No known/supported struct” default behavior in many `..._pnext` helpers uses `vn_sizeof_simple_pointer(NULL)` / `vn_encode_simple_pointer(NULL)` and decode asserts if unexpected pointer data appears.

**Dependencies**
- Vulkan core/extension struct and enum types (`VkStructureType`, `VkPhysicalDevice*Properties*`, `VkFlags`, `VkDeviceSize`, etc.).
- Venus command stream codec primitives (`vn_cs_encoder`, `vn_cs_decoder`, `vn_encode_*`, `vn_decode_*`, `vn_sizeof_*`).
- Renderer capability checks:
  - `vn_cs_renderer_protocol_has_extension(...)`
  - `vn_cs_renderer_protocol_has_api_version(...)`.

**Integration role**
- This is the protocol boundary glue for physical-device property queries, especially `VkPhysicalDeviceProperties2` chains.
- Ensures only supported extension/API-version property nodes are serialized to/from renderer protocol payloads.
- `_partial` variants appear to carry minimal/request-shape data (often skipping value fields, sometimes keeping out-array count/pointer presence metadata).

**Risks / correctness concerns**
- Assertion-heavy decode path can hard-fail on malformed, out-of-sync, or unexpected stream data.
- Pointer/count handling for out arrays (`pCopySrcLayouts`, `pCopyDstLayouts`) assumes caller-provided storage when non-null data is present; no allocation here.
- Full vs `_partial` code duplication is large; easy to introduce drift if generator/templates change unevenly.
- Unsupported/unknown pNext structs are skipped/ignored in sizing/encoding traversal; behavior depends on chain composition and capability gates.

**Study notes**
- Key pattern to learn: pNext chain serialization is recursive and “first matching node then recurse into `pNext`”.
- Compare full vs `_partial` for structs with arrays (`Vulkan14Properties`, `HostImageCopyProperties`) to understand output-parameter protocol semantics.
- This chunk starts/ends mid-file and ends mid-function (`vn_encode_VkPhysicalDeviceProperties2_pnext_partial`), so final control flow for that function is incomplete in this view.
