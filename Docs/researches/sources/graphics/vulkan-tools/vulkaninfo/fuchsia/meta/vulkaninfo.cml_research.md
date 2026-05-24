# Research: sources/graphics/vulkan-tools/vulkaninfo/fuchsia/meta/vulkaninfo.cml

Source group: `group-021977-05d3f4222c71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-tools/vulkaninfo/fuchsia/meta/vulkaninfo.cml`

### Purpose
Defines the Fuchsia component manifest for `vulkaninfo`, configuring how the binary is launched in test-oriented/component-runtime context and which capability shards it includes.

### Important Symbols / Configuration
- `include`:
  - `sys/testing/elf_test_runner.shard.cml`: runs the component via ELF test runner (suggests use in test execution flows).
  - `syslog/client.shard.cml`: grants logging client capabilities.
  - `vulkan/client.shard.cml`: grants Vulkan client capabilities needed to query GPU/driver info.
- `program.binary: "bin/vulkaninfo"`:
  - Entry binary path inside the component package.

### Dependencies
- Fuchsia component framework (`.cml` format and shard composition).
- Runtime capability providers implied by included shards:
  - test runner infrastructure,
  - syslog service,
  - Vulkan service/capabilities.

### Integration Role
Acts as the Fuchsia packaging/runtime glue for upstream `vulkaninfo`: it does not implement functionality itself, but ensures the executable has the minimal environment and capabilities to run and report Vulkan state on Fuchsia.

### Risks / Constraints
- Capability mismatch risk: if `vulkan/client.shard.cml` evolves or required capabilities change, `vulkaninfo` may fail at runtime.
- Test-runner coupling: using `elf_test_runner` may limit behavior assumptions versus a production component runner.
- Hardcoded binary path (`bin/vulkaninfo`) must stay aligned with build/package outputs.

### Study Notes
- This manifest is intentionally minimal; behavior is mostly inherited from included shards.
- To debug runtime failures, inspect shard definitions first (capability routing and runner semantics), then verify package layout contains `bin/vulkaninfo`.

