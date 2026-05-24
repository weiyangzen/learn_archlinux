### CHUNK: `vn_protocol_driver_device.h` (partial, `VkPhysicalDeviceFeatures2`/`VkDeviceCreateInfo` serialization path)

**Purpose**
- Implements generated wire-format helpers for Vulkan device-feature chains in Venus protocol: `sizeof`, `encode`, and `decode` for `VkPhysicalDeviceFeatures2` `pNext` trees, plus early `VkDeviceGroupDeviceCreateInfo` and `VkDeviceCreateInfo` chain handling.

**Important symbols/configuration**
- Core functions:
  - `vn_encode_VkPhysicalDeviceFeatures2_pnext`, `vn_decode_VkPhysicalDeviceFeatures2_pnext`
  - `vn_sizeof_VkPhysicalDeviceFeatures2_pnext_partial`, `vn_encode_VkPhysicalDeviceFeatures2_pnext_partial`
  - `vn_encode/sizeof/decode_VkPhysicalDeviceFeatures2[_self][_partial]`
- Capability gates:
  - `vn_cs_renderer_protocol_has_extension(<numeric id>)`
  - `vn_cs_renderer_protocol_has_api_version(VK_API_VERSION_1_3/1_4)`
- Chain protocol:
  - Encodes one recognized `pNext` node recursively (`return` after handling), otherwise skips to `pnext->pNext`.
  - Terminates with `vn_encode_simple_pointer(enc, NULL)`.
- `VkDeviceGroupDeviceCreateInfo` notes:
  - Explicitly “no known/supported struct” in its `pNext`.
- `VkDeviceCreateInfo_pnext` (start of section):
  - Accepts many feature structs including `VkPhysicalDeviceFeatures2` and device-group create info.

**Dependencies**
- Vulkan base structs/enums (`VkBaseInStructure`, `VkBaseOutStructure`, `VkStructureType`, many `VK_STRUCTURE_TYPE_*` feature structs).
- Venus codec/runtime helpers (`vn_encode_*`, `vn_decode_*`, `vn_sizeof_*`, `vn_cs_encoder`, `vn_cs_decoder`).
- Renderer capability database via extension/API checks.

**Integration role**
- This is the compatibility/filter boundary between guest Vulkan feature requests and what the renderer protocol can safely transport/understand during device creation and feature negotiation.

**Risks**
- Large duplicated switch tables across `sizeof`/`encode`/`decode` and `_partial` variants increase drift risk when adding/removing Vulkan features.
- `decode` is stricter than `encode`: unknown `sType` hits `assert(false)` in default, while encode/sizeof tend to skip unsupported structs.
- In decode path, matching incoming `stype` scans caller-provided output chain; if missing, behavior relies on assertions and can be fragile in non-assert builds.
- Hardcoded numeric extension IDs are maintenance-sensitive if mappings are wrong/outdated.

**Study notes**
- Treat this file as generated protocol glue, not hand-optimized logic.
- When debugging feature-loss issues, check three places in lockstep: gate condition, encode/sizeof entry, decode entry.
- Verify alias handling (`EXT`/`KHR` dual checks) and API-version gates, since they directly decide whether a feature struct is serialized.
