## `sources/gaming/wine/dlls/opengl32/thunks.c` (chunk `e4e57072a1f5-00007-of-00007`)

- **Purpose**
  - This chunk is the tail of a very large `extension_registry` table plus the name-lookup helpers.
  - The table maps OpenGL/WGL symbol names (strings) to function pointers and metadata used for resolving callable entry points.

- **Important symbols / configuration**
  - `extension_registry[]` entries follow a uniform struct literal pattern:
    - `"functionName"`
    - function pointer symbol (e.g., `glProgramUniform*`, `glVertexAttrib*`, `wgl*`)
    - two integer fields (commonly `0,0`, `1,3`, `4,5`, etc.; likely version/profile gating metadata)
    - extension requirement list terminated by `GL_EXTENSION_COUNT`
  - This chunk includes many families:
    - Core/ARB/EXT/NV/AMD variants for uniforms, vertex attribs, DSA texture/buffer/framebuffer calls
    - Legacy/fixed-point/OES compatibility calls
    - WGL extension functions at the end
  - `registry_entry_cmp(const void *a, const void *b)` compares a lookup name to `entry->name` via `strcmp`.
  - `get_function_entry(const char *name)` performs `bsearch()` on `extension_registry` using `ARRAYSIZE`.

- **Dependencies**
  - C library: `strcmp`, `bsearch`.
  - Project macros/types defined elsewhere: `ARRAYSIZE`, `struct registry_entry`, `extension_registry`.
  - Large enum namespace of `GL_*`/`WGL_*` extension identifiers and sentinel `GL_EXTENSION_COUNT`.

- **Integration role**
  - Provides fast symbol-to-registry resolution for OpenGL thunk/proc-address paths.
  - Centralizes feature gating metadata so higher-level dispatch logic can decide whether an entry is exposed/usable in the current context.

- **Risks**
  - `bsearch` requires strict lexical sort by `name`; any out-of-order insertion can silently break lookups.
  - Duplicate or near-duplicate aliases (`ARB`/`EXT`/vendor variants) increase maintenance error risk.
  - Incorrect extension/version metadata in an entry can expose unsupported functions or hide valid ones.
  - Very large manual table is brittle for edits and review.

- **Study notes**
  - This chunk starts mid-table and ends with lookup helpers; struct definition and gating semantics are outside this chunk.
  - Field semantics for the two integer columns are inferred from patterns, not directly proven here.
  - Practical validation targets: sort-order checks, duplicate-name detection, and extension-list consistency tests.
