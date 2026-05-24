## Chunk Notes: `sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp` (bytes `0-262144`)

### Purpose
This generated header provides Vulkan/StdVideo value-to-text serialization helpers for `vulkaninfo` output.  
In this chunk, it is mostly enum/bitflag stringification plus `Dump*` wrappers that emit through a `Printer` abstraction.

### Important symbols and configuration
- `to_hex_str<T>(...)` and `to_hex_str(Printer&, ...)`: hex/numeric formatting with output-mode awareness.
- Repeated pattern:
  - `XxxString(enum)` -> canonical token string (with `UNKNOWN_* + numeric` fallback).
  - `DumpXxx(Printer&, name, value)` -> writes key/value via `Printer`.
- For bitmasks:
  - `XxxFlagBitsGetStrings(bits)` collects active flags.
  - `DumpXxxFlags(...)` prints arrays (special handling when value is `0`).
  - `DumpXxxFlagBits(...)` prints first matched symbolic bit.
- Strong output-mode branching by `OutputType`:
  - `json`: usually prefixes values with `VK_`.
  - `vkconfig_output`: special quoting behavior for some helpers.
  - text: raw symbolic tokens.
- Domain coverage in this chunk is broad: StdVideo (H264/H265/AV1/VP9), core Vulkan enums (`VkFormat`, `VkResult`, `VkImageLayout`, etc.), many video encode/decode and extension flags.
- Ends with a long block of forward declarations for `DumpVk*` struct dumpers.

### Dependencies
- Local includes: `vulkaninfo.h`, `outputprinter.h`.
- Uses `Printer`, `OutputType`, `ArrayWrapper`, and many Vulkan/StdVideo types/constants (`Vk*`, `STD_VIDEO_*`).
- Depends on generated API enum completeness from Khronos XML registry.

### Integration role
This file is a central formatting layer between raw queried Vulkan capabilities/properties and final rendered `vulkaninfo` output (human text, JSON, vkconfig-oriented output). Other code can call consistent `Dump*` functions without duplicating formatting logic.

### Risks / caveats
- Generated mega-file complexity: large switch/flag tables increase compile size and make manual edits brittle.
- Regeneration requirement: manual edits are likely overwritten.
- Unknown value behavior is string fallback with numeric suffix; useful for forward compatibility but can hide missing generator updates.
- Zero-bit behavior is inconsistent semantically across enums (`"None"` vs specific default tokens like `VIDEO_*_DEFAULT_KHR`), so consumers must not assume one convention.
- `to_hex_str` uses `std::setw(sizeof(T))` (bytes, not hex digit count), which may under-pad expected fixed-width hex output.

### Study notes
- Treat this as generated infrastructure, not hand-maintained business logic.
- When adding/changing enum output behavior, update generator inputs/templates (Khronos XML-driven pipeline), then regenerate.
- For parser consumers, rely on stable `VK_...` JSON token shape where present, and account for `UNKNOWN_*` fallbacks.
