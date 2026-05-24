### `sources/graphics/vulkan-tools/vulkaninfo/generated/.clang-format`

**Purpose**
- Local formatting override for the `generated/` subtree.
- Explicitly prevents `clang-format` from rewriting generated source output.

**Important Symbols / Configuration**
- `DisableFormat: true`: turns off formatting in this scope.
- `SortIncludes: false`: prevents include reordering (even if formatting were otherwise applied).
- YAML document markers (`---`, `...`) indicate a complete clang-format config fragment.

**Dependencies**
- Consumed by tooling compatible with `.clang-format` (primarily `clang-format`).
- No runtime dependency; build/maintenance tooling concern only.

**Integration Role**
- Protects machine-generated Vulkan info sources from stylistic mutation.
- Helps keep generated artifacts stable for diffs/regeneration workflows.

**Risks**
- If contributors run global formatters that ignore directory-local config, generated files may still be altered.
- Disabling formatting can hide readability issues in generated output, but this is usually an intentional tradeoff.

**Study Notes**
- Presence under `vulkaninfo/generated` strongly signals “do not hand-edit” and “preserve generator output exactly.”
- `SortIncludes: false` is a secondary safeguard for deterministic generated file content.
