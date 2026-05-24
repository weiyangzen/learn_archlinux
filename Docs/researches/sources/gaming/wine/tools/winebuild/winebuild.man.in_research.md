# Research: sources/gaming/wine/tools/winebuild/winebuild.man.in

Source group: `group-020501-1b3ca336a559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/tools/winebuild/spec32.c`

**Purpose**
- Core Win32/PE emission backend for `winebuild`: generates assembly for module headers/exports/import thunks/relay thunks, and can also emit full fake/data-only PE binaries directly.
- Handles post-link binary patching helpers (`--builtin`, `--fixup-ctors` workflows).

**Important symbols/config**
- Signatures: `builtin_signature`, `fakedll_signature`.
- Global build toggles/state: `needs_get_pc_thunk`, `spec_extra_ld_symbols`, static `pe` aggregate (sections/directories/exports during PE construction).
- Key entry points:
  - Text/asm generation: `output_spec32_file`, `output_module`, `output_exports`, `output_load_config`, `output_crt_sections`.
  - Direct PE generation: `output_fake_module`, `output_data_module`, `output_pe_file`, `output_pe_exports`, `output_apiset_section`.
  - Post-processing: `make_builtin_files`, `fixup_constructors`.
- Architecture/platform branches are pervasive (`CPU_i386`, `CPU_x86_64`, `CPU_ARM`, `CPU_ARM64`, `CPU_ARM64EC`; `PLATFORM_*`).

**Dependencies**
- Heavy reliance on `build.h` APIs/globals: output primitives (`output*`, `put_*`, buffer funcs), target info (`target`, `is_pe()`, `get_ptr_size()`), spec structures (`DLLSPEC`, `ORDDEF`, `exports`), import/resource helpers.
- Uses C runtime + OS syscalls (`open/read/write/lseek/close`) for binary fixups.

**Integration role**
- Central bridge from parsed `.spec/.def` model to final artifacts:
  - Unix build path: emits assembly stubs + metadata.
  - Data/fake-module path: builds standalone PE layout in-memory then flushes to disk.
- Implements relay-debug metadata/thunks that tie into Wine runtime relay machinery (`__wine_spec_relay_descr`, relay entry tables).

**Risks**
- Global mutable state (`pe`, `needs_get_pc_thunk`) makes sequencing assumptions strict; reentrancy/thread-safety is effectively absent.
- Architecture-specific thunk code is hand-emitted assembly strings; easy to regress calling convention/unwind metadata.
- Fixed-size arrays in `pe` (`sec[8]`, `exp[8]`) imply hard limits that depend on callers not exceeding expected section/export bootstrap usage.
- Binary patch/fixup routines do limited validation and may silently skip partial failure paths (e.g., short reads).

**Study notes**
- Follow call flow: `output_spec32_file()` for asm path vs `output_data_module()/output_fake_module()` for direct PE path.
- Relay behavior pivot points: `needs_relay()`, `build_args_string()`, `output_relay_debug()`.
- PE layout logic lives in `flush_output_to_section()` + `output_pe_file()`; that pair defines RVA/file alignment behavior.


## `sources/gaming/wine/tools/winebuild/utils.c`

**Purpose**
- Shared utility layer for `winebuild`: diagnostics, process spawning/tool discovery, file I/O wrappers, asm naming/section helpers, argument-size/ABI helpers, and binary input/output buffer primitives.

**Important symbols/config**
- Error/reporting: `fatal_error`, `error`, `warning`, `output`.
- Toolchain resolution/execution: `find_binary`, `find_tool`, `find_link_tool`, `get_as_command`, `get_ld_command`, `spawn`, `find_clang_tool`.
- File pipeline: `open_output_file`/`close_output_file` (including auto-assemble when output is `.o`), `assemble_file`.
- ABI/name shaping: `get_abi_name`, `get_link_name`, `asm_name`, `arm64_name`, `remove_stdcall_decoration`.
- Buffer globals: `input_buffer*`, `output_buffer*`, `byte_swapped`; with `get_byte/get_word/get_dword`, `put_pword`.
- Target-sensitive helpers: `get_section_alignment`, `get_args_size`, section/string directive selectors.

**Dependencies**
- Depends on many globals from `build.h` (`target`, command arrays, options like `kill_at`, `safe_seh`, `unwind_tables`, filenames, etc.).
- Uses filesystem/process helpers such as `strarray_*`, `read_file`, `make_temp_file`, `strarray_spawn`.

**Integration role**
- Foundational infrastructure consumed by `spec32.c` and other winebuild modules.
- Encapsulates platform divergence for assembly syntax and tool invocation so higher-level emitters stay mostly declarative.

**Risks**
- Extensive reliance on global process-wide configuration; behavior is highly context-dependent and can be hard to unit test.
- `find_clang_tool()` temporarily redirects `stdout` to capture clang output; fragile if concurrent output or unexpected tool behavior.
- Some error paths return/exit inconsistently across helper layers (fatal vs non-fatal warnings), requiring callers to know semantics.

**Study notes**
- For debugging generated output/toolchain issues, start with `get_as_command()`, `find_tool()`, `open_output_file()` and `asm_name()` behavior on current `target`.
- `get_args_size()` is critical for x86 stdcall decorations and thunk correctness.


## `sources/gaming/wine/tools/winebuild/winebuild.man.in`

**Purpose**
- Authoritative user-facing manpage template describing `winebuild` modes, options, spec syntax, and usage constraints.

**Important symbols/config**
- Mode taxonomy: `--dll`, `--exe`, `--def`, `--implib`, `--staticlib`, `--resources`, `--builtin`, `--fixup-ctors`, `--data-only`, `--fake-module`.
- Documents spec grammar, flags (`-norelay`, `-fastcall`, `-import`, `-arch=...`, etc.), and apiset declarations.

**Dependencies**
- Tied to runtime behavior implemented across winebuild sources (notably `spec32.c` and parsing/build pipeline).
- Uses Autotools substitution marker `@PACKAGE_STRING@`.

**Integration role**
- Serves as contract between CLI implementation and users/build systems.
- Explains when outputs are assembly/object/import libs/direct PE files, matching code paths in generators.

**Risks**
- Potential doc/implementation drift (manpage timestamp is old; options/features may evolve).
- Subtle semantics (calling conventions, import/export behavior, data-only/apiset requirements) are easy for users to misread without examples.

**Study notes**
- Validate unfamiliar behavior against this doc first, then cross-check corresponding implementation path (`--data-only` → PE writer path, `--builtin`/`--fixup-ctors` → binary patch routines).
- The spec syntax section is the fastest map from `.spec` tokens to emitted symbol/link behavior.

