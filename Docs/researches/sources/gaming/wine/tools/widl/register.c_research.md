# Research: sources/gaming/wine/tools/widl/register.c

Source group: `group-020493-6ca733d9f14f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/tools/widl/parser.y`

- **Purpose**: Core WIDL parser (Bison grammar + semantic actions) that builds the IDL AST/type graph, validates attributes/type usage, manages namespaces/imports, and triggers all downstream generators (`write_header`, `write_proxies`, `write_server`, `write_regscript`, typelib outputs, etc.) from the `input` rule.
- **Important symbols/configuration**:
  - Parser setup: `%define api.pure full`, `%locations`, custom `YYLLOC_DEFAULT`, large `%union` for AST payloads.
  - Global state: `global_namespace`, `current_namespace`, `parameters_namespace`, `parameterized_type_stmts`, `current_typelib`.
  - Type/const registries: `reg_type/find_type`, `reg_const/find_const`, hash-based lookup.
  - Declarator/type construction: `make_decl_spec`, `append_chain_type`, `append_chain_callconv`, `declare_var`, `set_var_types`.
  - Semantic validation: `check_statements`, `check_functions`, `check_remoting_args`, `check_runtimeclass`, `check_async_uuid`, `check_all_user_types`.
  - WinRT-specific grammar/validation: `runtimeclass`, `apicontract`, `namespace`, `activatable/composable/static/contract` attrs, parameterized interfaces/types.
- **Dependencies**: Heavy coupling to `typegen`, `typetree`, `expr`, `typelib`, `header`, and parser-wide globals from `widl.h/parser.h`; semantic checks rely on helpers like `typegen_detect_type`, `expr_resolve_type`, `get_attr*`.
- **Integration role**: Central orchestrator. It transforms tokens into typed statements and enforces correctness before codegen. Most other modules consume the statement/type structures produced here.
- **Risks**:
  - Extensive mutable global state makes reentrancy/thread-safety difficult despite pure parser mode.
  - Semantic side effects in grammar actions can make behavior fragile when extending grammar.
  - Namespace/parameterized-type specialization paths are complex and easy to regress.
  - Error handling is distributed (`error_loc/error_at/warning_at`) with many conditional branches.
- **Study notes**:
  - Trace lifecycle: token → grammar action → `type_t/var_t/statement_t` creation → `check_*` → generator calls in `input`.
  - Focus on `declare_var` and `check_field_common` for marshaling correctness logic.
  - For WinRT behavior, read `check_runtimeclass`, `check_activation_interface`, `check_composition_interface` together with runtimeclass grammar rules.

---

### `sources/gaming/wine/tools/widl/proxy.c`

- **Purpose**: Generates client proxy and server stub C code for COM/RPC interfaces, including vtables, format offset tables, thunk tables, and `ExtendedProxyFileInfo`.
- **Important symbols/configuration**:
  - Output control: `proxy` file handle, `indent`, `print_proxy`.
  - Core generators: `gen_proxy`, `gen_stub`, `gen_stub_thunk`, `write_proxy`.
  - Selection logic: `need_proxy`, `need_stub`, `need_inline_stubs`, `need_proxy_file`, `need_stub_files`.
  - Delegation handling: `need_delegation`, `get_delegation_indirect`, base IID list generation.
  - Interpreted vs inline mode: many branches keyed by `interpreted_mode`.
  - Metadata assembly: sorted interface lists by UUID (`sort_interfaces`, `cmp_iid`) for binary-search IID lookup.
- **Dependencies**: Depends on parser/type metadata (`type_iface_get_*`, attrs, proc offsets), and typegen emitters (`write_remoting_arguments`, format string writers, expr eval/user marshal routines).
- **Integration role**: Consumes parsed interface/type model and emits the proxy/stub translation unit used by RPC runtime; bridges WIDL semantic model to generated marshalling code.
- **Risks**:
  - Mode- and attribute-heavy branching (`callas`, `local`, interpreted/non-interpreted, delegation) increases edge-case surface.
  - Offset bookkeeping (`proc_offset`, per-method `procstring_offset`) must stay consistent with generated format strings.
  - Memory cleanup/error paths in generated code are delicate (`RpcTryFinally`, full pointer handling, out-arg cleanup).
- **Study notes**:
  - Read in order: `write_proxy_routines` → `write_proxy_stmts` → `write_proxy` → `gen_proxy/gen_stub`.
  - Validate method ordering assumptions via `count_methods` and inheritance recursion.
  - Track how local/callas methods map to real generated entry points (`get_callas_source`, thunk emission).

---

### `sources/gaming/wine/tools/widl/register.c`

- **Purpose**: Generates registry scripts/resources for COM registration and typelib registration, including WinRT activation entries.
- **Important symbols/configuration**:
  - Formatting helpers: `format_uuid`, `put_str`-based buffered output.
  - COM registry emitters: `write_interfaces`, `write_coclasses`, `write_progids`.
  - Typelib registry emitters: `write_typelib_interfaces`, `output_typelib_regscript`.
  - WinRT path: `write_runtimeclasses_registry` under `winrt_mode` to `HKLM\Software\Microsoft\WindowsRuntime\ActivatableClassId`.
  - Resource/file output split: direct file write vs `.res` resource embedding (`add_output_to_resources`, `flush_output_resources`).
- **Dependencies**: Uses parsed statements/types, attrs (`UUID`, `THREADING`, `PROGID`, `HELPSTRING`, version/LCID), and typelib creation (`create_msft_typelib`/`create_sltg_typelib`).
- **Integration role**: Post-parse artifact generator; complements C proxy/server outputs with deployment/registration metadata required by COM/typelib consumers.
- **Risks**:
  - Silent skips when required attrs missing (e.g., no UUID/threading/progid) can produce partial registration.
  - Typelib multi-library constraints (`Cannot store multiple typelibs into ...` unless `.res`) are easy to hit in aggregated builds.
  - Static buffer in `format_uuid` is not thread-safe.
- **Study notes**:
  - Follow `write_regscript` top-level branch (`winrt_mode` vs classic COM) first.
  - Then study `output_typelib_regscript` for typelib-specific keys and version/flags behavior.

---

### `sources/gaming/wine/tools/widl/server.c`

- **Purpose**: Generates RPC server-side stubs (`__RPC_STUB` entrypoints), server interface descriptors, dispatch tables, and per-interface `MIDL_STUB_DESC`.
- **Important symbols/configuration**:
  - Output control: `server` handle, `print_server`, indentation.
  - Stub generation core: `write_function_stub`, `write_function_stubs`.
  - Descriptor/table generation: `write_serverinterfacedecl`, `write_stubdescriptor`, `write_dispatchtable`, `write_routinetable`, `write_serverinfo`.
  - Runtime behavior knobs: `interpreted_mode`, context-handle support (`RundownRoutines`, `is_context_handle` paths), platform checks (`__RPC_WIN32__/__RPC_WIN64__`).
- **Dependencies**: Consumes parser/type model and shared emitters (`write_remoting_arguments`, format/type/proc string emitters, expr eval routines, user marshal list), plus RPC runtime conventions.
- **Integration role**: Produces server companion to proxy output; together they provide full RPC marshalling/unmarshalling and dispatch glue generated from IDL.
- **Risks**:
  - Exception/memory handling correctness in generated code is critical (`RpcTryFinally`, cleanup, full pointer free).
  - Procedure format offsets must match proxy/type format strings exactly.
  - Context-handle marshalling paths are subtle (direct vs pointer semantics via alias-chain attrs).
- **Study notes**:
  - Start with `write_server_routines` orchestration, then inspect one generated method path in `write_function_stub`.
  - Compare server unmarshalling/marshalling phases with proxy equivalents to verify symmetry.

