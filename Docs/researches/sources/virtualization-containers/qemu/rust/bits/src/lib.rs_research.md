# Research: sources/virtualization-containers/qemu/rust/bits/src/lib.rs

Source group: `group-036585-3b4497964472`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/rust/bits/src/lib.rs`

### Purpose
Defines the `bits!` macro that generates strongly-typed bitfield wrapper structs (newtype over integer), constants, bit operations, formatting, and conversions.  
It also supports compile-time expression evaluation mode (`bits! { Type: EXPR }`) via `bits_const_internal`.

### Important Symbols / Configuration
- `bits! { struct Name(type) { ... } }`: primary codegen entrypoint.
- Optional trailing `_ = mask`: extends `VALID__` beyond explicitly named constants.
- Generated associated consts/functions:
  - `VALID__`, `empty()`, `all()`, `valid_bits()`, `valid(val)`.
  - mutation/query helpers: `set`, `clear`, `toggle`, `any_set`, `all_set`, `none_set`.
  - set algebra: `intersection`, `difference`, `symmetric_difference`, `union`, `invert`.
  - conversion helpers: `from_bits`, `into_bits`.
- Trait impls include:
  - bit ops (`BitAnd/Or/Xor/Sub/Not` + assign variants),
  - formatting (`Display`, `Debug`, `Binary`, `Octal`, `LowerHex`, `UpperHex`),
  - conversion (`From<inner> for wrapper`, `From<wrapper> for inner`),
  - `PartialEq<inner>`.

### Dependencies
- Standard library traits (`std::ops`, `std::fmt`, `std::cmp`, `From`).
- `qemu_macros::bits_const_internal` (re-exported hidden) for expression evaluation branch of `bits!`.

### Integration Role
Acts as shared infrastructure for QEMU Rust code to represent register masks/flags safely and consistently, while preserving ergonomic bitwise operations and readable formatting.  
`From<inner>` masks with `VALID__`, enforcing allowed-bit constraints at conversion boundaries.

### Risks / Edge Cases
- `SubAssign` implementation uses arithmetic subtraction (`self.0 - rhs.0`) instead of bit-clear (`self.0 & !rhs.0`), which is semantically inconsistent with `Sub` and can underflow/panic in debug builds.
- `Binary` formatter computes width with `Self::VALID__.ilog2() + 1`; if `VALID__ == 0`, `ilog2()` is invalid and may panic.
- `Display` decomposes only power-of-two constants; combined constants print as residual hex.
- `Display` subtracts matched bits from `left` based on `self` checks; duplicate power-of-two aliases could cause repeated subtraction behavior.

### Study Notes
- Distinguish `from_bits` (no masking) vs `From<inner>` (masks to `VALID__`).
- `_ = mask` changes validity/conversion behavior without changing `all()`.
- `Not` is bounded inversion (`^ VALID__`), not full integer inversion.
- Tests exercise core algebra (`!`, `&`, `|`, `^`) on `InterruptMask` and const-expression composition (`E`, `MS`).

