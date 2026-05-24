# Research: sources/graphics/mesa/src/util/rust/bytestream/mod.rs

Source group: `group-021785-5a77fc2b35bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/util/rust/bytestream/mod.rs`

### Purpose
Small binary I/O utility layer over in-memory byte slices:
- `Reader<'slice>` for sequential parsing/peeking from `&[u8]`
- `Writer<'slice>` for sequential emission into `&mut [u8]`

It standardizes EOF-style error handling and zerocopy object serialization/deserialization.

### Important symbols and behavior
- `Reader::new(data: &[u8])`
- `Reader::read_obj<T: FromBytes>() -> Result<T>`
  - Uses `zerocopy::FromBytes::read_from_prefix(...)`
  - Consumes `size_of::<T>()` on success
- `Reader::peek_obj<T: FromBytes>() -> Result<T>`
  - Same parse path, no consumption
- `Reader::read_exact(&mut self, buf: &mut [u8])`
  - Delegates to `Read` impl for `&[u8]`, advancing cursor
- `Reader::consume(amt)`
  - Delegates to `BufRead::consume`; over-consume clamps to end
- `Reader::available_bytes()`
  - Remaining unread length
- `Writer::new(data: &mut [u8])`
- `Writer::write_obj<T: FromBytes + IntoBytes + Immutable>(val: T)`
  - Writes raw object bytes (`val.as_bytes()`)
- `Writer::write_all(buf)`
  - Bounded copy into internal buffer, tracks `index`
  - Returns `UnexpectedEof` if insufficient space
- `Writer::bytes_written()`
  - Total emitted bytes

### Dependencies
- `std::io::{Read, BufRead, Result, Error, ErrorKind}` for cursor-like slice ops and error type
- `std::mem::size_of`
- `zerocopy::{FromBytes, IntoBytes, Immutable}` for safe byte/object conversion

### Integration role
Core shared helper for binary formats/protocols in Mesa Rust utilities:
- Reader side: parse typed records from packet/blob prefixes
- Writer side: emit typed records into preallocated buffers
- Keeps callsites simple while relying on zerocopy trait bounds for representation safety.

### Risks / caveats
- Parse failures are mapped to `UnexpectedEof`, which may blur malformed-data vs true truncation diagnostics.
- Endianness is not handled here; callers must ensure type/layout/endian expectations match wire/storage format.
- `write_obj` serializes exact in-memory representation allowed by zerocopy traits; interoperability depends on explicit type design.
- `Writer` has fixed-capacity semantics (no growth), so callers must pre-size output buffers correctly.

### Study notes
- Good example of using `&[u8]` as a mutable cursor via `Read`/`BufRead` trait impls.
- `read_from_prefix` + explicit consume gives predictable forward-only parsing.
- Trait bounds on `write_obj` encode serialization safety constraints at compile time.

