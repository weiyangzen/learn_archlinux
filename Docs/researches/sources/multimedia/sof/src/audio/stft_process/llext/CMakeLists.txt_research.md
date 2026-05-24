# Research: sources/multimedia/sof/src/audio/stft_process/llext/CMakeLists.txt

Source group: `group-025812-8214b103640f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/stft_process/llext/CMakeLists.txt`

**Purpose**
- Defines the LLEXT build target for the `stft_process` module in SOF.

**Important symbols / configuration**
- `sof_llext_build("stft_process" ...)`: central build macro invocation.
- `SOURCES`:
  - `../stft_process.c`
  - `../stft_process_setup.c`
  - `../stft_process_common.c`
  - `../stft_process-generic.c`
  - `../stft_process-ipc4.c`
- `LIB openmodules`: links against `openmodules`.

**Dependencies**
- Build-system macro `sof_llext_build` (defined elsewhere in SOF CMake infrastructure).
- The listed STFT process source files from parent directory.
- `openmodules` library target.

**Integration role**
- Acts as the LLEXT packaging/build entry for STFT processing code, including both generic and IPC4-specific implementation units.
- Connects source implementation to the external module build pipeline via `sof_llext_build`.

**Risks**
- Relative paths (`../...`) are fragile to directory restructuring.
- Tight coupling to `openmodules`; missing/renamed library target would break build.
- Inclusion of both generic and IPC4 source units may hide conditional-compile assumptions not visible here.

**Study notes**
- Follow up in SOF CMake files to inspect `sof_llext_build` behavior (flags, output artifact type, install path).
- Inspect the listed `.c` files for runtime entry points and IPC4 dispatch boundaries.

---

## FILE: `sources/multimedia/sof/src/audio/stft_process/llext/llext.toml.h`

**Purpose**
- Preprocessed TOML header used to generate module metadata/config for LLEXT/rimage flow.

**Important symbols / configuration**
- `#include <tools/rimage/config/platform.toml>`: imports platform-level TOML defaults/config.
- `#define LOAD_TYPE "2"`: sets module load type before including module TOML.
- `#include "../stft_process.toml"`: pulls module-specific TOML content.
- `[module]`
  - `count = __COUNTER__`: assigns module count using preprocessor counter value.

**Dependencies**
- `platform.toml` from rimage config toolchain.
- `../stft_process.toml` for STFT-specific metadata.
- C preprocessor support for `__COUNTER__`.

**Integration role**
- Bridges platform config + module config into a single generated TOML input for firmware/module image tooling.
- `LOAD_TYPE` likely parameterizes behavior in included TOML templates.

**Risks**
- `LOAD_TYPE "2"` is a magic constant without local explanation.
- `__COUNTER__` depends on expansion order; changes in include structure could alter `count`.
- Relative include to `../stft_process.toml` is layout-sensitive.

**Study notes**
- Check `stft_process.toml` to confirm how `LOAD_TYPE` is consumed.
- Verify how rimage interprets `[module].count` and whether deterministic value stability is required across builds.

