# Research: sources/virtualization-containers/qemu/rust/qemu-macros/src/migration_state.rs

Source group: `group-036605-53f2b5a55079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/qemu/rust/qemu-macros/src/bits.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/rust/qemu-macros/src/bits.rs)
- **Purpose**: Internal parser/rewriter for `bits_const_internal!` that converts bitmask boolean expressions into chained const-method calls (`union`, `intersection`, `difference`, `symmetric_difference`, `invert`).
- **Important symbols/config**:
  - `BitsConstInternal { typ }`: carries the captured type prefix.
  - `parse_primary`, `parse_sub`, `parse_and`, `parse_xor`, `parse_or`: precedence ladder for recursive-descent parsing.
  - `parse()`: consumes `TYPE @ (expr)` token pattern; errors if invoked directly with malformed input.
- **Dependencies**: `proc_macro2` token primitives and `syn::Error` diagnostics.
- **Integration role**: Backend parser used by macro entrypoint in `lib.rs` (`bits_const_internal`), enabling const-evaluable bitset expressions in higher-level macros.
- **Risks**:
  - Grammar comments contain small mismatches/typos (e.g., xor comment text), which can mislead maintainers.
  - Contract is token-structure-sensitive (`@` separator + parenthesized expression); unexpected macro invocation shape fails hard.
- **Study notes**:
  - Track operator precedence by reading `parse_or -> parse_xor -> parse_and -> parse_sub -> parse_primary`.
  - Output style is method chaining on a typed value wrapped in extra parentheses for clippy/rustc compatibility.

### [sources/virtualization-containers/qemu/rust/qemu-macros/src/lib.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/rust/qemu-macros/src/lib.rs)
- **Purpose**: Main proc-macro crate entrypoint for QEMU Rust derives and helper macros: `Object`, `Device`, `Wrapper`, `TryInto`, `ToMigrationState`, plus `bits_const_internal`.
- **Important symbols/config**:
  - Validation helpers: `get_fields`, `get_unnamed_field`, `is_c_repr`, `is_transparent_repr`, `get_repr_uN`, `get_variants`.
  - `derive_device_or_error`: parses `#[property(...)]` (`rename`, `bit`, `default`) and emits `DevicePropertiesImpl::PROPERTIES`.
  - `derive_tryinto_or_error`: generates `into_bits`, `from_bits`, and `TryFrom<repr>` for unit enums.
  - `derive_object_or_error`: emits parent-field assertion and QOM type registration module init.
- **Dependencies**:
  - Macro stack: `proc_macro`, `syn`, `quote`, `proc_macro2`.
  - Attribute parser DSL: `attrs` crate.
  - Generated code references QEMU Rust crates/modules (`common`, `qom`, `util`, `hwcore`, `migration`).
- **Integration role**: Central macro surface consumed by Rust code in QEMU to enforce layout/ABI constraints and generate boilerplate trait impls.
- **Risks**:
  - `#[derive(Object)]` assumes first named field is parent; ordering mistakes become compile-time failures via generated assertion.
  - `ToMigrationState` generated struct is `#[derive(Default)]`, so migrated field types must be `Default`.
  - `from_bits` panics on invalid discriminants; safe `TryFrom` exists but callers may still choose panic path.
- **Study notes**:
  - Good map of “policy at compile time”: ABI attrs (`repr`) + property schema + migration conversion semantics.
  - `bits_const_internal` is explicitly internal and guarded by error text discouraging direct use.

### [sources/virtualization-containers/qemu/rust/qemu-macros/src/migration_state.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/rust/qemu-macros/src/migration_state.rs)
- **Purpose**: Implements `ToMigrationState` derive expansion logic and attribute semantics.
- **Important symbols/config**:
  - `ConversionMode`: `None`, `Omit`, `Into(Type)`, `TryInto(Type)`, `ToMigrationState` (default recursive behavior).
  - `ContainerAttrs`: supports `#[migration_state(rename = ...)]`.
  - `FieldAttrs`: supports `omit`, `into(T)`, `try_into(T)`, `clone`, with explicit incompatibility checks.
  - `MigrationStateDerive`: parse/process/generate pipeline, including migration struct + snapshot/restore impl methods.
- **Dependencies**: `syn`, `quote`, `proc_macro2`, and `get_fields` from `lib.rs`.
- **Integration role**: Backing implementation invoked by `#[proc_macro_derive(ToMigrationState)]` in `lib.rs`.
- **Risks**:
  - Uses `attrs[0].span()` in error branches; assumes at least one relevant attribute exists in those paths.
  - `try_into` conversion erases concrete error into `migration::InvalidError`, reducing diagnosability by design.
  - Omitted fields are filtered early; any later logic assumes they never reappear (`unreachable!` branches).
- **Study notes**:
  - Snapshot/restore symmetry is explicit and easy to audit per `ConversionMode`.
  - Recursive mode delegates to trait methods, making nested migration behavior compositional.

### [sources/virtualization-containers/qemu/rust/qemu-macros/src/tests.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/rust/qemu-macros/src/tests.rs)
- **Purpose**: Macro expansion unit tests validating both success-token output and compile-error diagnostics.
- **Important symbols/config**:
  - Test helpers: `derive_compile_fail!` and `derive_compile!` compare normalized token strings.
  - Coverage areas: `Device`, `Object`, `TryInto`, `ToMigrationState`.
  - Validates duplicate-attribute rejection, required `repr` attributes, property rename/bit/default behavior, and migration attr compatibility.
- **Dependencies**: `quote`, `syn` parsing, internal derive functions/modules.
- **Integration role**: Regression safety net for proc-macro behavior and diagnostic stability.
- **Risks**:
  - Stringified token comparisons are brittle to formatting/tokenization changes.
  - Error message assertions are exact; minor wording changes in dependencies can break tests.
- **Study notes**:
  - Tests document intended macro contract almost as executable spec.
  - Useful starting point for understanding expected generated code shapes before touching derive logic.

