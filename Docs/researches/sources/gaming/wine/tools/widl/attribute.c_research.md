# Research: sources/gaming/wine/tools/widl/attribute.c

Source group: `group-020491-2c0e2f5c9a31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/tools/widl/Makefile.in`
- **Purpose**: Build/install recipe for the `widl` tool in Wine’s `tools/widl` subtree.
- **Important symbols/configuration**:
  - `PROGRAMS = widl`
  - `PARENTSRC = ../wrc` (shares parent source context with `wrc` tooling)
  - `SOURCES = ...` lists lexer/parser (`*.l`, `*.y`) and codegen/AST modules.
  - `widl_EXTRADEFS` injects compile-time paths: `INCLUDEDIR`, `BINDIR`, `LIBDIR`.
  - `INSTALL_DEV = $(PROGRAMS)` marks `widl` for developer install set.
- **Dependencies**: Autotools-style Wine build system; generated parser/lexer sources from `parser.y/.l`, `ppy.y`, `ppl.l`.
- **Integration role**: Central assembly point wiring all WIDL modules into one executable.
- **Risks**: Missing source entry or wrong macro define silently skews generated outputs/paths.
- **Study notes**: Use this file first to map module boundaries and parse/codegen pipeline entry points.

---

### `sources/gaming/wine/tools/widl/attribute.c`
- **Purpose**: Attribute object creation, list operations, and semantic validation for where attributes are legal in IDL.
- **Important symbols/configuration**:
  - `attr_int`, `attr_ptr`: constructors for attribute payload forms.
  - `is_attr`, `get_attrv`, `get_attrp`: core lookup helpers.
  - `is_ptrchain_attr`, `is_aliaschain_attr`, `get_aliaschain_attrp`: attribute resolution across alias/pointer chains.
  - `allowed_attr[]`: policy table (multiplicity + allowed targets + display names).
  - `append_attr` handles duplicate semantics (warn, keep last, MIDL-compatible).
  - `check_*_attrs` family enforces placement rules for interface/function/type/etc.
  - `check_runtimeclass_attrs` requires contract/version presence.
- **Dependencies**: `widl.h`, `typetree.h`, parser token enum (`parser.tab.h`), list macros/utilities, global `winrt_mode`.
- **Integration role**: Semantic gatekeeper between parser output and codegen; ensures AST attribute metadata is valid and normalized.
- **Risks**:
  - `allowed_attr` is a large fragile matrix; enum/table drift would misvalidate attributes.
  - Chain-walking logic relies on correct alias/pointer termination; malformed types could surface subtle validation errors.
- **Study notes**: When adding a new attribute, update enum + `allowed_attr[]` + relevant `check_*` behavior together.

---

### `sources/gaming/wine/tools/widl/client.c`
- **Purpose**: Emits RPC client stub C code for interfaces/functions and NDR serialization helpers.
- **Important symbols/configuration**:
  - Output state: `static FILE *client`, `indent`.
  - `write_function_stub`: main stub body generation (`RpcTryFinally`, bind handle resolution, marshal/send/unmarshal/free).
  - Handle modes: `FC_BIND_PRIMITIVE`, `FC_BIND_GENERIC`, `FC_BIND_CONTEXT`, implicit/auto handle paths.
  - `write_serialize_function(s)` emits `NdrMesType*` wrappers for `[encode]/[decode]`.
  - `write_stubdescriptor` / `write_clientinterfacedecl`: emits `MIDL_STUB_DESC`, `RPC_CLIENT_INTERFACE`.
  - Honors globals/flags such as `interpreted_mode`, `old_names`, `pointer_size`, `do_client`, `do_everything`.
- **Dependencies**: `header.h` and `typegen.h` APIs for type/proc format generation, expression eval routines, handle/user marshal lists.
- **Integration role**: Primary client-side code generator consumed by WIDL end-to-end compilation.
- **Risks**:
  - Codegen correctness is tightly coupled to NDR format offsets (`proc_offset`, type/proc format strings).
  - Platform guards (`__RPC_WIN32__/__RPC_WIN64__`) and callconv assumptions can break cross-arch builds.
  - Error handling/free paths must stay symmetrical to avoid leaks/invalid unbind.
- **Study notes**: Trace one generated method from `write_function_stub` through `write_remoting_arguments` phases to understand marshalling lifecycle.

---

### `sources/gaming/wine/tools/widl/expr.c`
- **Purpose**: Expression AST construction, constant folding, type resolution/validation, emission, and structural comparison.
- **Important symbols/configuration**:
  - Constructors: `make_expr*` (`make_exprl/d/s/t/1/2/3`).
  - Constant folding in unary/binary/ternary constructors (including divide/mod by zero diagnostics).
  - Type classifiers: `is_integer_type`, `is_signed_integer_type`, `is_float_type`.
  - `resolve_expression` + `expr_resolve_type`: semantic type checks per expression operator.
  - `write_expr`: C expression pretty-printer with context-aware identifier prefixing.
  - `compare_expr`: AST comparator used for optimization/equivalence checks.
- **Dependencies**: `typetree.h`, `typegen.h`, `header.h`, symbol lookup via `find_const`, error helpers.
- **Integration role**: Shared semantic engine used by attribute expressions, enum values, declarations, and generated code text.
- **Risks**:
  - Cast folding uses bit math on `unsigned int`; wider integer semantics may be lossy.
  - Type compatibility checks are intentionally simplified in places (`FIXME` comments), so some edge cases are conservative or imprecise.
- **Study notes**: Pay attention to `cont_type` behavior; member/index identifier resolution is context-sensitive and drives many diagnostics.

---

### `sources/gaming/wine/tools/widl/expr.h`
- **Purpose**: Public interface for expression building/resolution/printing.
- **Important symbols/configuration**:
  - `struct expr_loc { const var_t *v; const char *attr; }` carries diagnostic context.
  - Exposes constructors, `expr_resolve_type`, `compare_expr`, `write_expr`.
- **Dependencies**: Relies on core WIDL types (`expr_t`, `var_t`, `type_t`) declared elsewhere.
- **Integration role**: Contract between parser/semantic/codegen modules and expression subsystem.
- **Risks**: API stability is crucial; caller assumptions about const-folding or formatting can break if signatures/semantics drift.
- **Study notes**: `expr_loc` is key for useful error messages; supply it whenever evaluating attribute expressions.

---

### `sources/gaming/wine/tools/widl/hash.c`
- **Purpose**: Implements two hashing facilities used by WIDL-related metadata paths:
  - `lhash_val_of_name_sys` (OLE Automation locale/system-dependent name hash)
  - SHA-1 (`sha1_init/update/finalize`)
- **Important symbols/configuration**:
  - Large static lookup tables (`Lookup_16`, `Lookup_32`, ... `Lookup_224`) drive locale-specific character normalization in lhash.
  - `lhash_val_of_name_sys` computes high-word from language/system offset and low-word from rolling hash mod `65599`.
  - SHA-1 core macros (`R0`-`R4`, `blk0/blk1`, etc.) and `sha1_transform` implement block compression.
  - Endianness handled by `DWORD2BE` + `WORDS_BIGENDIAN`.
- **Dependencies**: Windows language/syskind macros (`windef.h`, `winbase.h`, `winnls.h`), `widltypes.h`, `hash.h`.
- **Integration role**: Utility backend likely used where typelib/name hashing and deterministic digesting are required.
- **Risks**:
  - Table-driven locale behavior is opaque and hard to verify; edits are high-risk.
  - SHA-1 is cryptographically weak (acceptable only for compatibility/non-security uses).
  - Byte/encoding assumptions (`char*` input, high-bit indexing rules) can cause subtle cross-locale mismatches.
- **Study notes**: Treat lookup tables as compatibility data, not algorithmic logic to “simplify.”

---

### `sources/gaming/wine/tools/widl/hash.h`
- **Purpose**: Declarations for hash helpers and SHA-1 context API.
- **Important symbols/configuration**:
  - `lhash_val_of_name_sys(syskind_t, int lcid, const char *)`
  - `struct sha1_context { state[5], count[2], buffer[64] }`
  - `sha1_init/update/finalize`
- **Dependencies**: `syskind_t` and `size_t` from surrounding includes in users.
- **Integration role**: Shared interface consumed by modules needing lhash/SHA1.
- **Risks**: Raw context struct is public; ABI/layout changes would ripple.
- **Study notes**: Call pattern is standard streaming hash lifecycle; `finalize` resets state via `sha1_init`.

---

### `sources/gaming/wine/tools/widl/header.c`
- **Purpose**: Major header-file generator for WIDL output, covering COM interfaces, RPC interfaces, typedefs, records, WinRT constructs, and auxiliary prototypes.
- **Important symbols/configuration**:
  - Global generation state/lists: `indentation`, `is_object_interface`, `user_type_list`, `context_handle_list`, `generic_handle_list`.
  - Naming transforms: `get_name` maps property/event attrs to `get_/put_/add_/remove_` forms.
  - Type emission pipeline: `write_type_definition_left`, `write_type_v`, `write_type`, `write_typedef`, `write_fields`, `write_enums`.
  - Interface generation:
    - COM path: `write_com_interface_start/end`, C++/C dual forms, vtbls, COBJMACROS, inline wrappers.
    - RPC path: `write_rpc_interface_start/end`, client/server prototype emission.
  - Handle/user-marshal discovery: `check_for_additional_prototype_types`, plus output routines for bind/unbind/rundown/user marshal prototypes.
  - WinRT/apicontract support: namespace emission, contract-version guards/macros, runtimeclass constants, parameterized type scaffolding.
  - Final orchestration: `write_header`.
- **Dependencies**: Broadly on parser AST types, expression/type emitters, typelib metadata, attribute checks, and global options (`winrt_mode`, prefixes, names).
- **Integration role**: Core outward-facing artifact generator; defines ABI-visible headers consumed by client/server code and downstream builds.
- **Risks**:
  - High complexity and many mode switches (COM vs RPC, C vs C++, WinRT, old naming).
  - Statefulness (`type->written`, global lists/indentation) can cause order-dependent behavior if not reset/managed.
  - Namespace and alias handling has many compatibility branches; regressions likely if refactoring aggressively.
- **Study notes**: Start reading from `write_header`, then follow `write_header_stmts`; this gives the best top-down map of all generation paths.

---

### `sources/gaming/wine/tools/widl/header.h`
- **Purpose**: Public declarations and inline helpers for header/codegen-related type/handle logic.
- **Important symbols/configuration**:
  - Exposes generation helpers (`write_type_*`, `write_args`, stub/proxy need checks, handle lookup helpers).
  - Inline type predicates: `is_ptr`, `is_array`, `is_func`, `is_void`, `is_declptr`, `is_conformant_array`, `last_ptr`, `last_array`.
  - Higher-level helpers: `is_string_type`, `is_context_handle`.
- **Dependencies**: `typetree.h` and attribute/type utilities.
- **Integration role**: Shared utility surface for `client.c`, `server/proxy` generators, and semantic checks.
- **Risks**: Inline helper semantics are reused widely; small changes can cascade into marshalling/type-classification bugs.
- **Study notes**: `is_string_type` and `is_context_handle` encode cross-module conventions; confirm these before changing pointer/alias behavior.

