## CHUNK Notes — `sources/gaming/wine/dlls/opengl32/thunks.c` (bytes 524288–786432)

### Purpose
This chunk is a large, repetitive dispatch layer of `opengl32` thunk wrappers: each `gl*` Win32 entrypoint packs arguments into a `struct <func>_params`, sets `.teb = NtCurrentTeb()`, then forwards via `UNIX_CALL(<func>, &args)`. It logs via `TRACE(...)` and warns on nonzero `NTSTATUS`.

### Important Symbols / Patterns
- Core call pattern:
  - `struct <name>_params args = { ... }`
  - `NTSTATUS status;`
  - `if ((status = UNIX_CALL(<name>, &args))) WARN(...)`
- Return-value thunks use `return args.ret;` (e.g., `glIs*`, `glGet*Index`, `glMap*`).
- Frequent alias coverage for extension variants: `ARB`, `EXT`, `NV`, `SGIS`, `OES`, `APPLE`, etc., mapping many API names to the same bridging mechanism.
- Notable special-case validation:
  - `glGetSynciv` / `glIsSync` call `get_sync_from_handle(...)`; on invalid sync, set GL error or return false early.
- Debug formatting helpers appear for 64-bit values:
  - `wine_dbgstr_longlong(...)` in traces for handles/offsets/sizes.

### Dependencies
- Wine/Nt runtime: `NtCurrentTeb()`, `NTSTATUS`.
- Wine logging macros: `TRACE`, `WARN`.
- Thunk transport macro/mechanism: `UNIX_CALL`.
- Per-function generated param structs (defined elsewhere in file/build output).
- GL helper hooks used in a few wrappers: `get_sync_from_handle`, `set_gl_error`.

### Integration Role
- Sits between Windows OpenGL API consumers and Wine’s Unix-side GL implementation.
- Normalizes ABI crossing and marshaling for a very broad API surface (core + many legacy/vendor extensions).
- Ensures each exported entrypoint has a stable wrapper with uniform error/log behavior.

### Risks / Maintenance Concerns
- High-volume generated code: easy to miss subtle per-function mismatches (type/signature/format-string drift).
- Error handling is mostly “warn-only”; failures depend on downstream semantics and may be silent to apps unless GL state is explicitly set (as done for sync special cases).
- Pointer-heavy calls (`void*`, `const void**`, mapped buffer returns) make ABI correctness critical across the thunk boundary.
- Extension duplication increases regression surface when updating generator logic.

### Study Notes
- Treat this as generator output rather than hand-maintained logic; review upstream generation scripts/macros for real behavior changes.
- For bug triage, compare:
  1. wrapper signature,
  2. `*_params` struct layout,
  3. unix-side handler signature,
  4. special-case prechecks (sync/object handle translation).
- This chunk spans mostly `glGet*`, `glIs*`, `glMap*`, `glMulti*`, `glNamed*`, and `glMultiTex*` families, illustrating the uniform thunk template.
