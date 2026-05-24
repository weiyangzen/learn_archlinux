# Research: sources/multimedia/sof/src/samples/audio/smart_amp_test_llext/CMakeLists.txt

Source group: `group-026088-554c5f28d0ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/samples/audio/smart_amp_test_llext/CMakeLists.txt`

**Purpose**
- Defines build instructions for a SOF loadable extension sample named `smart_amp_test`.

**Important symbols/configuration**
- `sof_llext_build("smart_amp_test" ...)`: SOF CMake helper to build an LLEXT module.
- `SOURCES ../smart_amp_test_ipc4.c`: reuses IPC4 sample source from parent directory.
- `LIB openmodules`: links against the `openmodules` library set.

**Dependencies**
- SOF build system must provide `sof_llext_build`.
- Source dependency on `smart_amp_test_ipc4.c`.
- Link-time dependency on `openmodules`.

**Integration role**
- Bridges an existing smart amp test implementation into the LLEXT pipeline instead of building it only as a regular in-tree component.
- Indicates this sample is intended for dynamic/module-style loading workflows.

**Risks**
- Relative source path (`../...`) is fragile if directory structure changes.
- Implicit reliance on `openmodules` availability can break in minimal/custom builds.
- No local compile options shown; behavior depends on inherited global/toolchain settings.

**Study notes**
- Locate the definition of `sof_llext_build` to understand produced artifacts and packaging steps.
- Inspect `smart_amp_test_ipc4.c` for IPC assumptions and runtime requirements.

---

## FILE: `sources/multimedia/sof/src/samples/audio/smart_amp_test_llext/llext.toml.h`

**Purpose**
- Composes LLEXT module metadata/config by including platform defaults and sample-specific TOML, then defining module count metadata.

**Important symbols/configuration**
- `#include <tools/rimage/config/platform.toml>`: injects platform-level rimage config.
- `#define LOAD_TYPE "2"`: sets a load type before including sample TOML (likely consumed there).
- `#include "../smart_amp_test.toml"`: imports shared smart amp test module config.
- `[module]` + `count = __COUNTER__`: emits module count using preprocessor counter expansion.

**Dependencies**
- Requires rimage config include path and preprocessing flow that supports `.toml.h`.
- Depends on `smart_amp_test.toml` semantics and any `LOAD_TYPE` usage inside it.
- Depends on `__COUNTER__` behavior from the C preprocessor toolchain.

**Integration role**
- Acts as a thin overlay to adapt generic smart amp TOML config for LLEXT packaging/loading context.
- Provides final module table/count data expected by image/signing tooling.

**Risks**
- `LOAD_TYPE "2"` is magic-value style; meaning is opaque without referenced schema/docs.
- `__COUNTER__` use can be sensitive to include order and extra macro expansions.
- Tight coupling to relative include path can break with refactors.

**Study notes**
- Check `smart_amp_test.toml` to confirm how `LOAD_TYPE` affects output.
- Verify downstream rimage parser expectations for `[module].count` and generated module ordering.

