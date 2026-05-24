## `sources/gaming/gamescope/thirdparty/sol/sol.hpp` (chunk `21a71ae1bb4d-00002-of-00004`)

**Purpose**
- This chunk is the core type-system and stack-interop engine of sol2: it maps C++ types to Lua types, validates stack values, converts values both ways, and manages userdata/reference lifetime and exception boundaries.
- It also contains utility infrastructure for usertype naming/demangling, inheritance casting, and UTF conversion used by string marshaling.

**Important symbols and configuration**
- Type traits and mapping: `lua_type_of`, `lua_size`, `is_lua_primitive`, `is_container`, `is_table_like`, `is_unique_usertype`, `lua_bind_traits`.
- Exception path: `exception_handler_function`, `default_exception_handler`, `call_exception_handler`, `trampoline`, `static_trampoline`, gated by `SOL_EXCEPTIONS`, `SOL_PROPAGATE_EXCEPTIONS`, `SOL_EXCEPTIONS_CATCH_ALL`.
- Usertype metadata: `usertype_traits`, `unique_usertype_traits`, `inheritance<T>`, `automagic_flags`, `automagic_enrollments`.
- Reference wrappers: `stack_reference`, `stateless_reference`, `basic_reference<main_only>`, plus hash/equality helpers.
- Stack API core: `stack::push/check/get/check_get`, `field_getter/setter`, `probe`, `record`, `push_popper` guards, `stack_guard`.
- Memory/layout helpers: `align*`, `usertype_allocate`, `usertype_unique_allocate`, `user_allocate`, and associated destroy functions.
- Unicode conversion: `unicode::utf8_to_code_point`, `utf16_to_code_point`, `code_point_to_utf8/utf16/utf32`.
- Heavy macro feature gates throughout: `SOL_SAFE_STACK_CHECK`, `SOL_USE_INTEROP`, `SOL_ALIGN_MEMORY`, `SOL_STD_VARIANT`, `SOL_GET_FUNCTION_POINTER_UNSAFE`, `SOL_CHAR8_T`, `SOL_LUA_VERSION_I_`.

**Dependencies**
- Lua C API (`lua_*`, `luaL_*`) is central; behavior diverges by Lua version macros.
- C++ STL: `<optional>`, `<variant>`, `<tuple>`, `<memory>`, `<string>`, `<array>`, `<functional>`, `<type_traits>`, `<sstream>`, etc.
- Internal sol meta framework (`meta::*`, ADL extension points like `sol_lua_get/push/check`).

**Integration role**
- This is foundational glue used by essentially all higher-level sol APIs (function binding, table access, userdata registration, overload dispatch).
- In `gamescope`, this third-party header enables C++↔Lua integration with minimal handwritten marshaling.

**Risks / sharp edges**
- Compile-time complexity is very high; template diagnostics and build times can be severe.
- Macro combinations can materially change runtime behavior (exceptions, numeric precision, userdata alignment, unsafe function-pointer extraction).
- Usertype inheritance/unique-pointer casting relies on internal tags and metatable conventions; mismatches can produce subtle runtime failures.
- Manual stack discipline is critical; many paths rely on RAII guards, but misuse around raw Lua calls can still unbalance the stack.
- Unicode conversion routines substitute replacement characters on decode errors, which may hide data-quality issues instead of failing hard.

**Study notes**
- Read this chunk as layers:  
  1) traits/type mapping (`lua_type_of`, primitive/container/arity traits),  
  2) reference/usertype lifetime machinery,  
  3) stack check/get/push pipelines,  
  4) specialized conversions (strings/unicode, variant/optional, containers).
- Track `stack::record` usage to understand multi-value argument consumption.
- For debugging binding issues, focus on `unqualified_checker`, `qualified_checker`, `unqualified_getter`, `unqualified_pusher`, and inheritance cast keys (`class_check`, `class_cast`).
