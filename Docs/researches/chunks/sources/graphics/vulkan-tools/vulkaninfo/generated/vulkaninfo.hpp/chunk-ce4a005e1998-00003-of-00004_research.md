## Chunk Notes: `sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp` (bytes `524288-786432`)

### Purpose
This chunk is generated VulkanInfo plumbing for `pNext`-chain management and printing of:
- `VkPhysicalDeviceProperties2` extension/property structs
- `VkPhysicalDeviceMemoryProperties2` extension/property structs
- `VkPhysicalDeviceFeatures2` extension/feature structs

It builds query chains conditionally by extension/API version, then iterates returned structs and dispatches to `DumpVk*` printers.

### Important Symbols / Configuration
- Chain builders:
  - `phys_device_props2_chain::initialize_chain(...)`
  - `phys_device_mem_props2_chain::initialize_chain(...)`
  - `phys_device_features2_chain::initialize_chain(...)`
- Setup helpers:
  - `setup_phys_device_props2_chain(...)`
  - `setup_phys_device_mem_props2_chain(...)`
  - `setup_phys_device_features2_chain(...)`
- Iterators/printers:
  - `chain_iterator_phys_device_props2(...)`
  - `chain_iterator_phys_device_features2(...)` (partial in this chunk)
- Two-call vector prep:
  - `prepare_phys_device_props2_twocall_chain_vectors(...)`
  - `prepare_phys_device_mem_props2_twocall_chain_vectors(...)`
- Gating knobs:
  - `gpu.CheckPhysicalDeviceExtensionIncluded(...)`
  - `inst.CheckExtensionEnabled(...)`
  - `gpu.api_version` checks vs `VK_API_VERSION_1_1..1_4`
  - `show_promoted_structs` (prints/queries promoted + legacy names)
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS` for portability subset paths
  - JSON special-case skip for portability subset printing (`p.Type() != OutputType::json`)

### Dependencies
- Vulkan core/extension types and `VK_STRUCTURE_TYPE_*` constants.
- Local integration types: `AppGpu`, `AppInstance`, `Printer`.
- Generated dump functions: `DumpVkPhysicalDevice*`.
- STL + C runtime: `std::vector`, `std::unique_ptr`, `strcmp`, `reinterpret_cast`.

### Integration Role
This is the generated compatibility layer between runtime device capability discovery and user-facing output:
1. Build `pNext` chains from enabled extensions/promotions.
2. Query Vulkan with those chains (outside this chunk).
3. Traverse returned chain and print normalized or alias names (KHR/EXT/NV/QCOM/ARM, promoted core names).
4. Handle two-call array-backed fields for structs with count+pointer members.

### Risks / Maintenance Hotspots
- High drift risk: every new extension needs updates in multiple places (member, `sType`, chain include condition, iterator dispatch, naming aliases, optional two-call vectors).
- Alias/promotion complexity can cause duplicate/missing output if conditions are inconsistent.
- `pNext` ordering is generated but fragile if manual edits occur.
- Two-call vector sizing must be synchronized with count fields before second query call.
- `prepare_phys_device_mem_props2_twocall_chain_vectors()` returns `false` (currently no vector-backed payload there); callers must not assume `true`.
- Chunk ends mid-function (`...VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_UNIF...`), so full iterator coverage is not visible here.

### Study Notes
- Repeating pattern to learn:
  1. Declare struct field in chain container.
  2. Set `sType`.
  3. Conditionally append to `chain_members`.
  4. Link `pNext`.
  5. In iterator: `sType` match, choose display name based on promotion/alias, call `DumpVk...`, optionally print promoted/legacy alias when `show_promoted_structs`.
- Useful mental model: this file is generated “capability matrix glue,” not business logic.
