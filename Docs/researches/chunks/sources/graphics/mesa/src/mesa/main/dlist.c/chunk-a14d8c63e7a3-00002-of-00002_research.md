## `sources/graphics/mesa/src/mesa/main/dlist.c` (chunk `00002-of-00002`)

- **Purpose:** Implements the back half of Mesa display-list machinery: many `save_*` compile-time stubs, the main `execute_list` opcode interpreter, list lifecycle APIs (`IsList`, `GenLists`, `NewList`, `EndList`, `CallList[s]`), debug printer, and GL-thread-side list replay heuristics.
- **Chunk scope note:** This is a partial view; it starts mid-save path and covers most execution/lifecycle logic.

- **Important symbols/configuration:**
- `Node` + `OpCode` + `InstSize` are the core bytecode format for compiled display lists.
- `alloc_instruction`, `save_pointer`, `get_pointer`, `unpack_image`, `copy_data` are the data-capture primitives for deferred execution.
- `ctx->CompileFlag` / `ctx->ExecuteFlag` drive compile-only vs compile-and-execute behavior.
- `OPCODE_CONTINUE` links blocks for long lists; `OPCODE_END_OF_LIST` terminates.
- `MAX_LIST_NESTING` limits recursive `CallList`/`CallLists`.
- `ctx->Unpack` is temporarily replaced with `ctx->DefaultPacking` during replay of image/pixel opcodes.
- `replace_op_vertex_list_recursively` rewrites `OPCODE_VERTEX_LIST*` to `OPCODE_VERTEX_LIST_LOOPBACK` when needed.
- Small-list optimization in `_mesa_EndList`: stores short lists in `ctx->Shared->small_dlist_store` (with `util_idalloc`) for better locality.

- **Dependencies:**
- GL dispatch layer (`CALL_*` macros, `ctx->Dispatch.Exec/Save`).
- VBO save/playback helpers (`vbo_save_*`, `vbo_print_vertex_list`).
- Shared list hash/locking (`_mesa_HashLockMutex`, `_mesa_lookup_list`, `_mesa_HashInsertLocked`, `_mesa_HashFindFreeKeyBlock`).
- Context/error utilities (`_mesa_error`, `_mesa_problem`, `_mesa_flush`, state-flush macros).
- GL-thread helpers (`_mesa_glthread_*`) for limited client-state mirroring.

- **Integration role:**
- This file is the compatibility-profile display-list backend bridging API calls to deferred opcode streams, then replaying them through normal exec dispatch.
- It is also where list visibility across shared contexts is finalized (`_mesa_EndList` install + optional flush).
- It coordinates legacy immediate-mode/VBO save integration and determines whether a list needs GL-thread execution tracking (`execute_glthread`).

- **Risks and edge cases:**
- Giant `execute_list` switch must stay opcode-synchronized with all `save_*` emitters; drift causes silent replay corruption.
- Heavy manual packing/unpacking of doubles/int64 via unions and raw `Node` slots is fragile and easy to break with layout/type changes.
- Pointer-owned payloads (images/program strings/data blobs) require strict lifetime/free discipline across list deletion.
- Recursive list walking in `replace_op_vertex_list_recursively` and `execute_list` depends on valid list references and depth limits; malformed/cyclic content is risky.
- Likely copy/paste hazard area: `OPCODE_PROGRAM_UNIFORM_1UI64` calls `CALL_ProgramUniform1i64ARB` (signed entrypoint name) despite unsigned payload; worth verification against API macro definitions.

- **Study notes:**
- Read this chunk as three pipelines: `save_*` emitters -> `execute_list` interpreter -> list management (`NewList/EndList/CallList`).
- Build a mental mapping table of `OPCODE_*` to emitter and replay case; this file relies on strict positional operand conventions.
- Pay attention to lock boundaries: list hash is locked for execution, but temporarily unlocked around `CALL_CallLists` to avoid lock recursion issues.

