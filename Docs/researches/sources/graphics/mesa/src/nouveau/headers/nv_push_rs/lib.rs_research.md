# Research: sources/graphics/mesa/src/nouveau/headers/nv_push_rs/lib.rs

Source group: `group-021667-28ba48d79e6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/nouveau/headers/nv_push_rs/lib.rs`

### Purpose
Implements a Rust push-buffer builder for NVIDIA method packets: it encodes method headers plus payload dwords into a `Vec<u32>`, with packet type optimization (`NInc`/`ZeroInc`/`OneInc`/`Immd`) and light coalescing of consecutive writes.

### Important symbols / configuration
- `MAX_MTHD_LEN: u16 = 0x1fff`, `MAX_MTHD_ADDR: u16 = 0x7fff`: bitfield limits for header encoding.
- `class_to_subc(class: u16) -> u8`: hardcoded class→subchannel map; unknown classes `panic!`.
- `enum MthdType` (`repr(u8)`): packet opcodes:
  - `NInc=1`, `OneInc=3`, `Immd=4`, `ZeroInc=5`.
- `MthdHeader(u32)` (`repr(transparent)`): bit-level pack/unpack for method header:
  - top bits: type, then 13-bit data/len, 3-bit subc, 13-bit addr/4.
  - mutators: `set_mthd_type`, `set_len`, `add_len`.
- `Push`:
  - `mem: Vec<u32>` stores final command stream.
  - `last_inc: usize` tracks last incrementing header for extension/coalescing.
  - key APIs: `push_method`, `push_array_method`, explicit `*_0inc`/`*_1inc`, `push_inline_data`.
  - `Deref<Target=[u32]>` exposes built stream as slice.

### Dependencies
- External traits from `nvidia_headers`:
  - `Mthd` (`CLASS`, `ADDR`, `to_bits()`).
  - `ArrayMthd` (`CLASS`, `addr(i)`, `to_bits()`).
- Standard library: `Vec`, `TryFrom`, `Deref`.

### Integration role
Acts as the low-level serializer between typed method descriptors (`Mthd`/`ArrayMthd`) and raw GPU pushbuffer words consumed by Nouveau/NVIDIA command submission paths. The coalescing logic reduces header overhead when writing sequential/same-address methods.

### Risks / edge cases
- `class_to_subc` panics for unmapped classes (strict coupling to known class IDs).
- Several invariants are `debug_assert!` only; release builds may not catch malformed usage early.
- `MthdHeader::from_bits_mut` uses `unsafe` pointer cast; relies on transparent layout correctness.
- `add_len` can overflow logical limits if callers append too much (no checked cap before `set_len` except debug assert).
- `push_inline_data` panics unless immediately after a tracked method header.
- `push_mthd_0inc` asserts `to_bits()==0`, enforcing a specific calling contract.

### Study notes
- Coalescing rules in `push_mthd_bits` are central: `NInc` may morph to `ZeroInc`/`OneInc` based on observed address pattern and current length.
- Immediate encoding (`bits <= 0x1fff`) skips payload dword entirely, reducing stream size.
- `last_inc` as stateful cursor is key to understanding when inline data extension is legal and when a new header must be emitted.

