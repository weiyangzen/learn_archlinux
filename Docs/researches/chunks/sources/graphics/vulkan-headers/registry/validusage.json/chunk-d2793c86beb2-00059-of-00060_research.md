### CHUNK Notes — `sources/graphics/vulkan-headers/registry/validusage.json` (chunk-d2793c86beb2-00059-of-00060)

**Purpose**
- This chunk is a validation-rule catalog: it maps Vulkan commands/structs/logical rule groups to `core` arrays of VUID constraints (`vuid`, human-readable `text`, spec `page`).
- It primarily covers: physical-device/property structs, format/image capability queries, external object property queries, debugging APIs, and large SPIR-V validity rule blocks (`StandaloneSpirv`, `RuntimeSpirv`).

**Important symbols / configuration**
- Rule object shape is consistent: `"<symbol>": { "core": [ { "vuid", "text", "page" }, ... ] }`.
- Heavy use of:
  - `sType` exact-value requirements (`VK_STRUCTURE_TYPE_*`).
  - `pNext` allowlists + `sType` uniqueness in chains.
  - pointer/count coupling rules (`count != 0` implies valid array pointer).
  - non-zero bitmask requirements for flags/usages.
- Key grouped symbols in this chunk:
  - `VkPhysicalDevice*Properties*` (many extension/vendor variants).
  - Query APIs like `vkGetPhysicalDeviceFormatProperties(2)`, `vkGetPhysicalDeviceImageFormatProperties(2)`, external buffer/semaphore/fence/tensor property queries.
  - Debugging stack: `vkSetDebugUtils*`, `vkCreate/DestroyDebugUtilsMessengerEXT`, debug marker/report commands, checkpoint/fault APIs.
  - SPIR-V rule buckets:
    - `StandaloneSpirv`: compile/module-level invariants.
    - `RuntimeSpirv`: feature/limit-dependent runtime legality.
- Vendor/extension diversity is high (`KHR`, `EXT`, `NV`, `ARM`, `AMD`, `QCOM`, `HUAWEI`, `ANDROID`, `MESA`, `AMDX`), implying wide feature surface.

**Dependencies**
- Depends on Vulkan spec anchors referenced in `text`/`page` (`chapters/limits.html`, `formats.html`, `capabilities.html`, `debugging.html`, `appendices/spirvenv.html`).
- Semantically tied to:
  - enum/value registries (`VkStructureType`, `VkFormat`, `VkImageTiling`, etc.),
  - feature bits and limits (`maintenance5`, `shader*`, `max*` properties),
  - extension enablement and API version behavior.

**Integration role**
- This is machine-readable source input for validation layers/tooling and spec-driven diagnostics.
- `vuid` is the stable key for error reporting; `text` gives user-facing constraint wording; `page` supports traceability back to spec sections.
- The chunk bridges API-object validity and SPIR-V legality, so downstream validators likely combine it with command metadata and feature tables.

**Risks**
- Parser risk: `text` includes embedded HTML and long multiline fragments (lists/divs), not plain prose.
- Version drift risk: stale or mismatched `vuid`/`text` vs spec release can cause false positives/negatives in validation tooling.
- Chain-rule fragility: `pNext` allowlists and feature-conditional constraints are easy to mis-implement.
- Runtime precondition pitfalls: several commands require lost-device state or specific feature states; tooling must evaluate context, not just types.
- This chunk is truncated mid-entry (`OpTypeCooperativeMatrixKHR` rule text), so no assumptions should be made about completion without adjacent chunk(s).

**Study notes**
- Treat `StandaloneSpirv` vs `RuntimeSpirv` as two layers: static module legality vs device-feature/runtime legality.
- For implementation/testing, prioritize reusable validators for recurring patterns:
  - `sType` equality,
  - `pNext` type allowlist + uniqueness,
  - count/pointer coupling,
  - feature-gated enum/value bans.
- Keep a diff workflow against upstream `validusage.json` to detect rule churn per Vulkan header/spec update.
