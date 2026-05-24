# Research: sources/gaming/vkd3d-proton/programs/vkd3d-compiler/meson.build

Source group: `group-018340-4e31ace3ab1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/programs/vkd3d-compiler/main.c`

**Purpose**
- Implements a small CLI utility (`vkd3d-proton-compiler`) that reads a DXBC shader blob from disk, compiles it to SPIR-V via vkd3d-shader, and optionally writes the SPIR-V output file.

**Important symbols / configuration**
- `read_shader(struct vkd3d_shader_code *shader, const char *filename)`
  - Uses `stat` + `fopen` + `fread` to load full file bytes into `shader->code` and `shader->size`.
- `write_shader(const struct vkd3d_shader_code *shader, const char *filename)`
  - Writes the compiled blob to disk with `fwrite`.
- `compiler_options[]`
  - Maps CLI flags to `enum vkd3d_shader_compiler_option`.
  - Currently only `--strip-debug -> VKD3D_SHADER_STRIP_DEBUG`.
- `struct options`
  - Parsed CLI state: input filename, output filename (`-o`), and bitmask of compiler options.
- `parse_command_line(...)`
  - Accepts option flags before the final positional arg (the input DXBC file).
- `main(...)`
  - Flow: parse args -> read DXBC -> `vkd3d_shader_compile_dxbc(...)` -> free DXBC -> optionally write SPIR-V -> free SPIR-V.

**Dependencies**
- C/POSIX runtime: `stat`, stdio, memory allocation.
- vkd3d internal/public headers: `vkd3d_common.h`, `vkd3d_shader.h`.
- Core compile API: `vkd3d_shader_compile_dxbc`, `vkd3d_shader_free_shader_code`.
- Uses `HRESULT`/`FAILED` style error handling.

**Integration role**
- Developer/test utility in the vkd3d-proton tree for direct shader compilation outside the full runtime path.
- Exposes a minimal surface for testing compiler behavior and compiler-option toggles from command line.

**Risks / caveats**
- `write_shader()` prints an error on short write but still returns `true`; caller (`main`) ignores write success/failure entirely.
- `read_shader()` trusts `st.st_size` directly; no explicit size sanity checks for huge files.
- CLI parser is strict and limited: unknown options fail, options must precede final input arg, no help flag handling shown.
- If no `-o` is given, compilation runs but output is discarded (useful for validation, but easy to misuse).

**Study notes**
- Good entry point for tracing DXBC->SPIR-V compile API usage with minimal noise.
- `compiler_options[]` is designed for easy extension when adding new CLI flags.
- Memory lifecycle is straightforward and mostly correct: input freed after compile call, output freed before exit.

---

## `sources/gaming/vkd3d-proton/programs/vkd3d-compiler/meson.build`

**Purpose**
- Defines build/install target for the CLI compiler program.

**Important symbols / configuration**
- `executable('vkd3d-proton-compiler', 'main.c', ...)`
  - Output binary name: `vkd3d-proton-compiler`.
  - Source: `main.c`.
  - `install: true` indicates this tool is installed with the project.

**Dependencies**
- `vkd3d_shader_dep` for shader compile APIs.
- `threads_dep` linked in (likely project-wide requirement pattern even if this file does not directly use pthread APIs).
- `vkd3d_private_includes` include path setup.

**Integration role**
- Registers this program as part of the meson build graph and install artifacts, making the compiler utility available in built distributions/dev environments.

**Risks / caveats**
- Build correctness depends on external Meson variables (`vkd3d_shader_dep`, `threads_dep`, `vkd3d_private_includes`) being defined in parent build files.
- No per-target compile flags/options here; behavior is inherited from broader project configuration.

**Study notes**
- Minimal meson target declaration; useful reference for how tooling binaries are added in this repository.

