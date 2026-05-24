### Chunk `chunk-21a71ae1bb4d-00003-of-00004` (`sol.hpp`, partial)

**Purpose**
- This chunk is the core of sol2’s Lua interop engine: stack push/pop/get/set, function binding/calling, protected call handling, proxy/result wrappers, and generic container-to-usertype bridging.
- It turns C++ values/functions/member pointers into Lua-visible callable/table-like objects and marshals values both directions.

**Important symbols / configuration**
- Stack marshaling:
  - `unqualified_pusher<...>` specializations for `std::pair`, optional, variant, bytecode, function wrappers, constructors/destructors, policies, container wrappers.
  - `stack::call`, `call_into_lua`, `call_lua`, `call_from_top`.
  - `field_getter/field_setter/probe_field_getter` for global/table/raw access.
- Function/result handling:
  - `protected_function_result`, `unsafe_function_result` (RAII stack cleanup + typed access).
  - `basic_function`, `basic_protected_function` (direct vs `lua_pcall` path, error handler support, dump/bytecode).
  - `call_detail::lua_call_wrapper` and overload matching (`overload_match_arity`) drive most binding dispatch.
- Object/proxy layer:
  - `make_reference`, `basic_object[_base]`, `proxy_base`, `stack_proxy`, `stack_iterator`.
- Container binding:
  - `usertype_container_default` and `u_c_launch` provide default `__index/__newindex/__len/__pairs` behavior for STL-like and array types.
- Key macros controlling behavior:
  - `SOL_LUA_VERSION_I_` (API branching for 5.2/5.3+ calls),
  - `SOL_STD_VARIANT`,
  - `SOL_USE_LUAJIT_EXCEPTION_TRAMPOLINE`,
  - `SOL_SAFE_*` (`SAFE_REFERENCES`, `SAFE_USERTYPE`, `SAFE_STACK_CHECK`, `SAFE_PROXIES`),
  - `SOL_EXCEPTIONS`, `SOL_PROPAGATE_EXCEPTIONS`, `SOL_EXCEPTIONS_CATCH_ALL`,
  - `SOL_GET_FUNCTION_POINTER_UNSAFE`,
  - `SOL_CONTAINER_START_INDEX_I_`.

**Dependencies**
- Heavy Lua C API usage (`lua_gettable`, `lua_settable`, `lua_pcall`, `lua_dump`, metatable APIs, upvalues, refs, etc.).
- C++ STL/meta: `tuple`, `pair`, `optional`, `variant`, `function`, iterators, traits, SFINAE, index sequences.
- Internal sol2 meta/type traits and reference types (not fully shown in this chunk).

**Integration role**
- This is a foundational internal layer: higher-level `state`, `table`, `usertype` APIs depend on these templates for correctness/performance.
- In a project like gamescope, this code enables embedding Lua scripts and binding C++ objects/containers/functions with policy and safety controls.

**Risks / sharp edges**
- **Stack discipline is critical**: many branches manually push/pop; misuse can corrupt stack state.
- **Lifetime hazards**: result/proxy types are move-only by design; misuse after moves/abandon can invalidate assumptions.
- **Unsafe paths**:
  - Upvalue serialization (`memcpy`/reinterpret) for function/member pointer storage is ABI-sensitive.
  - Function-pointer extraction requires `SOL_GET_FUNCTION_POINTER_UNSAFE`.
- **Exception boundary complexity**: behavior changes significantly with exception macros; C++ exceptions through Lua/C trampolines are fragile.
- **Version/feature matrix complexity**: Lua 5.1/5.2/5.3+, LuaJIT, compiler-specific branches increase regression surface.

**Study notes**
- Read this chunk alongside earlier/later parts defining core `reference`, `stack::get/check`, and meta traits to resolve template flow.
- For debugging bindings, focus on:
  1. `call_detail::lua_call_wrapper` specialization chosen for your bound type,
  2. `stack::call_into_lua` argument/return marshaling,
  3. `protected_function_result` status/error path,
  4. `usertype_container_default` method selected by trait detection.
