## `sources/gaming/gamescope/thirdparty/sol/sol.hpp` (chunk `21a71ae1bb4d-00004-of-00004`)

**Purpose**
- Final portion of bundled `sol2` single-header implementation.
- Implements core Lua/C++ binding runtime: usertype registration/storage, table/proxy access, iteration, state/environment/script execution, coroutine wrappers, and variadic argument/result adapters.

**Important Symbols / Configuration**
- Usertype internals: `u_detail::usertype_storage_base`, `u_detail::usertype_storage<T>`, `register_usertype`, `clear_usertype_storage`, `change_indexing`, `self_index_call`.
- Binding dispatch: `u_detail::binding<K,Fq,T>`, `index_call_storage`, `new_index_call_storage`, `string_for_each_metatable_func`.
- Table APIs: `basic_table_core`, `table_proxy`, `usertype_proxy`, `basic_table_iterator`, `pairs_iterator`.
- Metatable/usertype APIs: `basic_metatable`, `basic_usertype`, `new_usertype`, `unregister`.
- Runtime/state APIs: `set_default_state`, `state_view`, `state`, `load_result`, `basic_environment`.
- Coroutine/thread APIs: `basic_coroutine`, `basic_thread`, `lua_thread_state`.
- Variadic helpers: `variadic_args`, `variadic_results`, `as_args`, `as_returns`, `lua_value`.
- Key compile-time switches in this chunk: `SOL_SAFE_REFERENCES`, `SOL_SAFE_FUNCTION_OBJECTS`, `SOL_EXCEPTIONS`, `SOL_PRINT_ERRORS`, `SOL_LUA_VERSION_I_`, `SOL_USE_LUAJIT`, `SOL_USE_UNSAFE_BASE_LOOKUP`.

**Dependencies**
- Heavy Lua C API usage (`luaL_newmetatable`, `lua_getfield`, `lua_next`, `lua_resume`, `lua_gc`, `luaL_load*`, etc.).
- Relies on earlier sol2 internals in same header: `stack::*`, `reference` types, `protected_function`, `meta` traits, trampoline/call wrappers.
- STL usage includes `optional`, `vector`, `unordered_map`, `bitset`, `memory`, `iterator`.

**Integration Role**
- This chunk is the operational core for registering C++ types into Lua and routing `__index`/`__newindex`/metamethod behavior.
- Provides high-level public entry points used by embedding code (`state`, `state_view::script`, `new_usertype`, table accessors) while preserving Lua stack and registry invariants.
- Acts as the bridge layer likely consumed by the host project’s scripting integration rather than game-specific logic itself.

**Risks / Gotchas**
- Stack correctness is critical; many types (`load_result`, iterators, coroutine results) own stack cleanup in destructors.
- Runtime metatable mutation (`new_index` paths, `change_indexing`) is complex and easy to misuse if extending internals.
- `SOL_USE_UNSAFE_BASE_LOOKUP` can trade safety for speed in base-class usertype lookup.
- Mixed behavior across Lua versions/JIT is gated by macros; behavior differs for environments, libraries, GC modes, and coroutine resume signatures.
- `unregister` clears storage/registry links; misuse can invalidate existing references/proxies.

**Study Notes**
- Trace flow from `basic_table_core::new_usertype` -> `u_detail::register_usertype` -> `usertype_storage_base::set` to understand registration lifecycle.
- Review iterator semantics (`pairs_iterator` vs `basic_table_iterator`) to avoid stack leaks in custom iteration patterns.
- Compare `safe_script*` vs `unsafe_script*` paths in `state_view` before using in production error handling.
- Keep macro matrix handy when auditing behavior across Lua 5.1/5.2+/5.4 and LuaJIT builds.
