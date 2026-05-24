## CHUNK: `sources/graphics/vulkan-headers/registry/vk.xml` (bytes 0–262144)

### Purpose
This chunk is the opening, schema-rich core of Vulkan’s normative registry XML. It defines platform/vendor metadata and a large portion of canonical API type declarations used to generate headers, reference docs, validation rules, and extension wiring.

### Important symbols and configuration
- `platforms` table maps platform names to preprocessor guards like `VK_USE_PLATFORM_*` and `VK_ENABLE_BETA_EXTENSIONS`.
- `tags` table defines vendor/author suffix namespaces (`KHR`, `EXT`, `NV`, `AMD`, etc.) used by extension/layer naming.
- Version macros and encoding:
  - `VK_MAKE_VERSION`, `VK_MAKE_API_VERSION`
  - `VK_API_VERSION_*`, `VKSC_API_VERSION_1_0`
  - `VK_HEADER_VERSION` / `VK_HEADER_VERSION_COMPLETE` split by `api="vulkan,vulkanbase"` vs `api="vulkansc"`.
- Handle model macros:
  - `VK_DEFINE_HANDLE`, `VK_DEFINE_NON_DISPATCHABLE_HANDLE`, `VK_NULL_HANDLE`
  - 32/64-bit behavior gated by `VK_USE_64_BIT_PTR_DEFINES`.
- Extensive `<type>` declarations:
  - includes / basetypes / bitmasks / enums / handles / function pointers / structs / unions.
  - aliasing patterns (`alias="..."`) for KHR/EXT/NV compatibility.
- Rich metadata attributes that drive tooling/validation:
  - `requires`, `api`, `structextends`, `len`, `optional`, `noautovalidity`, `externsync`, `returnedonly`, `limittype`, `values`.

### Dependencies observed
- Internal dependency on `vk_platform.h` for C integer/base types.
- Platform-native headers and forward-declared native types (X11, Wayland, Win32, XCB, DirectFB, Zircon, GGP, QNX, NvSci, Android/Metal/Apple Objective-C interop).
- Cross-type dependencies via `requires` and enum/bitmask linkage (`Vk*FlagBits` -> `Vk*Flags`).

### Integration role
- Serves as source-of-truth input for Vulkan header/code generation and validity language extraction.
- Encodes ABI/API shape consistency across:
  - core Vulkan + Vulkan SC variants,
  - platform-specific WSI types,
  - extension evolution via aliases and struct extension chains.
- Provides machine-readable constraints that downstream generators and validators rely on for correctness.

### Risks and sharp edges
- High fragility: small XML attribute mistakes (`len`, `optional`, `structextends`, `api`) can silently break generated headers/validation.
- Divergence risk between `vulkan` and `vulkansc` definitions (e.g., macro variants, required/optional fields).
- Alias sprawl can introduce duplicate/conflicting symbol generation if tooling mishandles canonicalization.
- Platform include strategy is intentionally non-self-contained; consumers must honor include-order/macros or face compile issues.
- `noautovalidity` fields shift burden to manual validation logic; easy source of validation gaps.

### Study notes
- Treat this file as a declarative DSL, not just data: attributes are semantics.
- For onboarding, trace one object family end-to-end:
  - enum flag bits -> flags typedef -> struct fields -> pNext extensibility.
- Pay special attention to:
  - handle macro expansion behavior across 32/64-bit and C/C++,
  - `structextends` chains for feature/extension composition,
  - `api`-scoped duplicates (`vulkan` vs `vulkansc`).
- This chunk is partial; commands, many enums/extensions, and later registry sections are not fully visible yet.
