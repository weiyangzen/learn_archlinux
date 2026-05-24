# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/simplifiedchinese/all.go

Source group: `group-035886-4262f1d2d06b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/simplifiedchinese/all.go`
- **Purpose:** Package-level registry of all Simplified Chinese encodings exposed by this module.
- **Important symbols/config:**
  - `var All = []encoding.Encoding{GB18030, GBK, HZGB2312}`: canonical list used by callers that need enumeration/discovery.
- **Dependencies:** Only `golang.org/x/text/encoding` for the `Encoding` interface type.
- **Integration role:** Acts as the package entry point for “list all supported encodings” behavior; ties together implementations from sibling files.
- **Risks:** Minimal logic risk; main risk is maintenance drift if new encodings are added to package but not appended to `All`.
- **Study notes:** Verify where `All` is consumed (auto-registration, tests, CLI options) to assess impact of ordering/completeness.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/simplifiedchinese/gbk.go`
- **Purpose:** Implements streaming decoder/encoder for both `GBK` and `GB18030`.
- **Important symbols/config:**
  - Public exports: `GB18030`, `GBK`.
  - Internal wiring:
    - `gbk` and `gbk18030` are `internal.Encoding` values with distinct `Name`/`MIB`.
    - Shared transformer types with mode flag: `gbkDecoder{gb18030 bool}`, `gbkEncoder{gb18030 bool}`.
  - Special-case behavior:
    - `0x80 <-> U+20AC` handling (Code Page 936 / WHATWG compatibility path for GBK mode).
  - Multibyte handling:
    - 2-byte mapping via `decode` table.
    - 4-byte GB18030 sequence path with binary search over `gb18030` range table.
  - Validation guard: `init()` panics if `numEncodeTables != 5`.
- **Dependencies:**
  - `unicode/utf8` for rune decoding/encoding.
  - `golang.org/x/text/encoding`, `.../internal`, `.../internal/identifier`, `golang.org/x/text/transform`.
  - Package-local tables/constants not shown here: `decode`, `gb18030`, `encode0..encode4`, range bounds, `numEncodeTables`.
- **Integration role:** Core charset conversion engine for Chinese text I/O in vendored `x/text`; likely used wherever Podman stack needs robust legacy-encoding transforms.
- **Risks:**
  - Correctness depends heavily on external mapping tables and their ordering invariants (binary search + `i-1` indexing assumptions).
  - Error semantics are replacement-based (`ErrASCIIReplacement`, `RuneError`) and may silently degrade data if caller ignores errors.
  - Streaming boundary handling (`ErrShortSrc`/`ErrShortDst`) requires correct caller retry loops.
- **Study notes:**
  - Inspect table-generation source and tests to validate edge mappings, especially 4-byte GB18030 ranges and euro-sign compatibility.
  - Confirm whether caller paths propagate transform errors or treat output as best-effort.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/encoding/simplifiedchinese/hzgb2312.go`
- **Purpose:** Implements stateful `HZ-GB2312` decoder/encoder (escape-sequence based ASCII/GB mode switching).
- **Important symbols/config:**
  - Public export: `HZGB2312`.
  - Encoding descriptor: `hzGB2312` with `internal.FuncEncoding{Decoder, Encoder}` factories.
  - State machine:
    - `asciiState`, `gbState`.
    - Decoder/encoder types are integer state holders with `Reset()`.
  - Escape protocol handling:
    - `~{` enter GB state, `~}` return ASCII, `~~` literal tilde, `~\n` continuation.
  - Encoder behavior:
    - Emits state-switch escapes as needed.
    - On unmappable rune, forces ASCII state then returns `internal.ErrASCIIReplacement`.
  - Noted open question in code: TODO about always terminating in ASCII state for safe concatenation.
- **Dependencies:**
  - `unicode/utf8`.
  - `golang.org/x/text/encoding`, `.../internal`, `.../internal/identifier`, `golang.org/x/text/transform`.
  - Same package-local mapping tables/constants (`decode`, `encode0..encode4` + bounds).
- **Integration role:** Supports legacy HZ transport encoding (7-bit-safe text channels) alongside GBK/GB18030 in the same package.
- **Risks:**
  - Stateful stream semantics are fragile if callers split buffers incorrectly or ignore `ErrShortSrc`.
  - Concatenation safety is unresolved per TODO; incomplete terminal state can affect downstream decoding when payloads are joined.
  - Non-ASCII invalid bytes collapse to replacement behavior; data fidelity depends on caller error handling.
- **Study notes:**
  - Review tests for escape edge cases (`~` at EOF, nested/malformed escapes, mode transitions across chunk boundaries).
  - Check whether higher-level code enforces explicit ASCII termination when serializing separate HZ fragments.

