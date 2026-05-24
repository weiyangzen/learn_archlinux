# Research: sources/gaming/wine/include/msvcrt/vcruntime_exception.h

Source group: `group-019994-973e13b9f083`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/include/msvcrt/valarray`

- **Purpose**: Header-only libc++ implementation of `std::valarray` plus slice/mask/indirect/gslice proxy types and element-wise math/logic APIs.
- **Important symbols/config**:
  - Core container: `template<class _Tp> class valarray` with raw storage pointers `__begin_`/`__end_`.
  - Expression-template engine: `__val_expr`, `_UnaryOp`, `_BinaryOp`, `__scalar_expr`, `__slice_expr`, `__mask_expr`, `__indirect_expr`, `__shift_expr`, `__cshift_expr`.
  - Proxy mutators: `slice_array`, `gslice_array`, `mask_array`, `indirect_array`.
  - Feature gates/macros: `_LIBCPP_CXX03_LANG`, `_LIBCPP_NO_EXCEPTIONS`, `_LIBCPP_EXTERN_TEMPLATE`, `_LIBCPP_HIDE_FROM_ABI_AFTER_V1`.
- **Dependencies**: libc++ internals (`<__config>`, allocator helpers like `__libcpp_allocate`), STL headers (`<algorithm>`, `<functional>`, `<new>`, `<cmath>`).
- **Integration role**: Provides Wine’s MSVCRT-facing C++ standard header semantics for valarray-heavy code, including lazy expression chaining and ABI-visible behavior.
- **Risks**:
  - Manual lifetime management and pointer arithmetic throughout; correctness depends on destructor/exception paths.
  - No bounds checks in `operator[]` and index-based proxies.
  - Complex shift logic (`__shift_expr`) is bit-manipulation-heavy and hard to audit.
  - Uses legacy `unary_function`/`binary_function` patterns (compatibility-focused, dated style).
- **Study notes**:
  - Follow assignment path: expression (`__val_expr`) -> proxy/container loops -> element writes.
  - Compare const subset access (returns expression) vs non-const (returns proxy mutator).
  - Audit exception-safety around allocation + placement-new + `__clear`.

---

### FILE: `sources/gaming/wine/include/msvcrt/variant`

- **Purpose**: libc++ `std::variant` implementation (C++17+, guarded by `_LIBCPP_STD_VER > 14`) including visitation, comparisons, hashing, and exception handling.
- **Important symbols/config**:
  - Public API: `variant`, `variant_size`, `variant_alternative`, `get`, `get_if`, `holds_alternative`, `visit`, `monostate`, `bad_variant_access`.
  - Internal layers: `__variant_detail::__base/__destructor/__constructor/__assignment/__impl`.
  - Storage/index model: recursive `__union`, index type optimization via `_LIBCPP_ABI_VARIANT_INDEX_TYPE_OPTIMIZATION` and `__variant_index_t`.
  - Visitation machinery: compile-time dispatch matrix/diagonal in `__visitation`.
- **Dependencies**: libc++ internals (`__tuple`, trait utilities), standard headers (`<type_traits>`, `<tuple>`, `<array>`, `<functional>`, `<utility>`, `<limits>`).
- **Integration role**: Core discriminated-union implementation expected by modern C++ code compiled against Wine’s MSVCRT/libc++ headers.
- **Risks**:
  - High template complexity; compile-time and diagnostics can be expensive.
  - `valueless_by_exception` state handling is subtle across assignment/swap/visit.
  - `visit` enforces single return type and exhaustive callable coverage via static assertions.
  - Converting constructor/assignment rely on best-match and unambiguous-index metaprogramming; edge-case overload resolution can be tricky.
- **Study notes**:
  - Start from `variant` public methods, then trace into `__impl`.
  - Inspect `__generic_assign` and `__swap` for strong/weak exception guarantees.
  - Read `__visitation::__base` to understand runtime index -> compile-time callable mapping.

---

### FILE: `sources/gaming/wine/include/msvcrt/vcruntime_exception.h`

- **Purpose**: MSVC-compatible exception base hierarchy (`std::exception`, `bad_exception`, `bad_alloc`, `bad_array_new_length`) for Wine runtime headers.
- **Important symbols/config**:
  - Data carrier: `__std_exception_data { const char* _What; char _DoFree; }`.
  - Runtime hooks: `__std_exception_copy`, `__std_exception_destroy` (`extern "C"`, `__cdecl`).
  - Constructors split owning/non-owning message behavior (notably `exception(const char*, int)` sets pointer directly).
- **Dependencies**: `<eh.h>` and external runtime C functions for copy/destroy semantics.
- **Integration role**: Base exception ABI surface used by other runtime headers (`typeinfo`, allocation failures) and user code expecting MSVC-like behavior.
- **Risks**:
  - Message ownership is externalized via `_DoFree`; misuse can leak or free invalid memory.
  - Mixed legacy `throw()` and `noexcept` signatures for ABI compatibility.
  - Behavior depends on out-of-line helper correctness.
- **Study notes**:
  - Map each constructor to ownership policy (`_DoFree` true/false).
  - Verify copy/assign/destroy invariants in runtime implementation, not just header declarations.

---

### FILE: `sources/gaming/wine/include/msvcrt/vcruntime_new.h`

- **Purpose**: Declares global `operator new/delete` overload set for MSVC-compatible C++ runtime, including aligned and nothrow forms.
- **Important symbols/config**:
  - `std::align_val_t`, `std::nothrow_t`, `std::nothrow`.
  - Scalar/array new-delete, sized delete, aligned new-delete, aligned+nothrow variants.
  - Placement new/delete inline forms.
- **Dependencies**: C++ mode only (`#ifdef __cplusplus`), relies on external runtime definitions for declared operators.
- **Integration role**: Fundamental allocation ABI contract for all C++ objects/arrays in this runtime environment.
- **Risks**:
  - ABI/call-convention mismatches (`__cdecl`) would be catastrophic.
  - Correct pairing of sized/aligned delete overloads is required for compiler-generated calls.
  - Placement new[] signature uses `throw()` legacy form; compatibility-driven but dated.
- **Study notes**:
  - Cross-check declared overload set against compiler expectations for target language mode/flags.
  - Ensure runtime object files define every declared operator.

---

### FILE: `sources/gaming/wine/include/msvcrt/vcruntime_typeinfo.h`

- **Purpose**: MSVC-style RTTI/typeinfo interface and related exceptions (`bad_cast`, `bad_typeid`, `__non_rtti_object`).
- **Important symbols/config**:
  - RTTI payload: `__std_type_info_data` with decorated/undecorated name storage.
  - External helpers: `__std_type_info_compare`, `__std_type_info_hash`, `__std_type_info_name`, and `__type_info_root_node`.
  - `class type_info` in global namespace, then `std::using ::type_info`.
- **Dependencies**: `vcruntime_exception.h` and external C RTTI helper functions.
- **Integration role**: Bridges compiler RTTI (`typeid`, `dynamic_cast` failure paths) with Wine runtime implementations and std exception types.
- **Risks**:
  - Correctness heavily depends on external helper implementations and shared RTTI node state.
  - `mutable __std_type_info_data` suggests lazy/cache behavior via C helper; potential thread-safety concerns live outside header.
  - ABI is MSVC-shaped (global `::type_info` + `std` alias), so accidental divergence would break compatibility.
- **Study notes**:
  - Track how `name()`/`raw_name()` differ (undecorated vs decorated).
  - Validate `bad_cast`/`bad_typeid` factory helpers are used where literal-backed exceptions are required.

