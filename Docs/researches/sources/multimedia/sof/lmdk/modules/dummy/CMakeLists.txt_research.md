# Research: sources/multimedia/sof/lmdk/modules/dummy/CMakeLists.txt

Source group: `group-025697-dac5ab3f6f26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/lmdk/modules/dummy/CMakeLists.txt`

**Purpose**
- Registers `dummy.c` as the source for the `dummy` module target.
- Attaches a module-specific target property: `HPSRAM_ADDR = 0xa06a1000`.

**Important symbols / configuration**
- `target_sources(dummy PRIVATE dummy.c)`: binds implementation file to target.
- `set_target_properties(... HPSRAM_ADDR ...)`: likely used by the SOF/LMDK build or packaging flow to place/load module data/code in a specific memory region.

**Dependencies**
- Depends on a pre-existing CMake target named `dummy`.
- Implicit dependency on higher-level CMake logic that interprets `HPSRAM_ADDR`.

**Integration role**
- Build-system glue for the dummy loadable module; without this file, `dummy.c` would not be compiled into the module target and module memory placement metadata would be absent.

**Risks**
- If `dummy` target is renamed or not defined upstream, this file breaks configure/generate.
- Hardcoded `HPSRAM_ADDR` can become invalid for different platforms/memory maps.

**Study notes**
- Trace where `HPSRAM_ADDR` is consumed in the repo to confirm whether it affects linker script generation, manifest packaging, or runtime loader placement.

---

## `sources/multimedia/sof/lmdk/modules/dummy/dummy.c`

**Purpose**
- Minimal/example loadable SOF module implementation with:
  - API version declaration.
  - Entry point function.
  - Static module manifest in `.module` section.

**Important symbols / configuration**
- `DECLARE_LOADABLE_MODULE_API_VERSION(dummy);`
  - Exposes module API compatibility metadata.
- `void *dummyPackageEntryPoint(...)`
  - Nominal module entry function; currently returns constant pointer `0x12345678` (stub behavior).
- `dummy_module_manifest` (`const struct sof_man_module_manifest`, section `.module`)
  - `.name = "DUMMY"`
  - Fixed UUID: `01234567-89AB-CDEF-0102-030405060708`
  - `.entry_point = (uint32_t)dummyPackageEntryPoint`
  - `.type.load_type = SOF_MAN_MOD_TYPE_MODULE`
  - `.type.domain_ll = 1`
  - `.affinity_mask = 3`

**Dependencies**
- `<rimage/sof/user/manifest.h>` for manifest structures/constants.
- `<module/api_ver.h>` for loadable module API version macro.
- Toolchain/link flow must preserve `.module` section for discovery by loader/packager.

**Integration role**
- Provides metadata and entrypoint required for module packaging/loading in SOF.
- Acts as a skeleton/testing module rather than functional DSP processing logic.

**Risks**
- Entry point is non-functional placeholder; returning a magic pointer can crash or fail if invoked by real loader logic expecting valid interface.
- Cast to `uint32_t` for function pointer may be problematic on non-32-bit-pointer builds.
- Static UUID/name collisions possible if copied without modification in other modules.
- `affinity_mask = 3` and `domain_ll = 1` are hardcoded; may not match all target topologies/domains.

**Study notes**
- Compare with a real module’s entrypoint contract to identify expected returned interface type and lifecycle hooks.
- Verify how manifest fields (`domain_ll`, `affinity_mask`, `load_type`) map to runtime scheduler/core assignment behavior in this codebase.

