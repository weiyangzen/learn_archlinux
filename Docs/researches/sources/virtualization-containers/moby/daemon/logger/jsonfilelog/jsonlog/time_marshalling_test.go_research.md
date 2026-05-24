# Research: sources/virtualization-containers/moby/daemon/logger/jsonfilelog/jsonlog/time_marshalling_test.go

Source group: `group-032618-a58bd29b4f2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/logger/jsonfilelog/jsonlog/fuzz_test.go`
- **Purpose:** Fuzzes `JSONLogs.MarshalJSONBuf` to catch crashes/panics on arbitrary struct contents.
- **Important symbols/config:** `FuzzJSONLogsMarshalJSONBuf`, `fuzz.NewConsumer(data)`, `GenerateStruct(l)`, `bytes.Buffer`.
- **Dependencies:** Go fuzzing (`testing.F`), `github.com/AdaLogics/go-fuzz-headers`.
- **Integration role:** Safety net for the manual JSON encoder used in log emission paths.
- **Risks:** Test only exercises execution; it does not validate output correctness/JSON validity. `MarshalJSONBuf` error is ignored in fuzz loop.
- **Study notes:** Good candidate for property checks (`json.Unmarshal` succeeds unless invalid `RawAttrs` is intentionally allowed).

### FILE: `sources/virtualization-containers/moby/daemon/logger/jsonfilelog/jsonlog/jsonlog.go`
- **Purpose:** Defines string-oriented log entry model and reset behavior.
- **Important symbols/config:** `type JSONLog` (`Log`, `Stream`, `Created`, `Attrs`), `Reset()`.
- **Dependencies:** `time.Time`.
- **Integration role:** Likely higher-level representation before/around serialization, with `Reset` supporting object reuse.
- **Risks:** `Reset` clears map contents but keeps map allocation/capacity; can retain memory. Not safe for concurrent reuse.
- **Study notes:** Distinct from `JSONLogs` (byte-oriented optimized serializer).

### FILE: `sources/virtualization-containers/moby/daemon/logger/jsonfilelog/jsonlog/jsonlogbytes.go`
- **Purpose:** Fast, reflection-free JSON serialization for log entries.
- **Important symbols/config:** `type JSONLogs` (`Log []byte`, `Stream`, `Created`, `RawAttrs json.RawMessage`), `MarshalJSONBuf`, `ffjsonWriteJSONBytesAsString`.
- **Dependencies:** `bytes`, `encoding/json` (for `RawMessage` type), `time`, `unicode/utf8`; internal `fastTimeMarshalJSON`.
- **Integration role:** Hot-path encoder for json-file logging output; enforces field order `log`, `stream`, `attrs`, `time`.
- **Risks:** `RawAttrs` is emitted verbatim without validation; malformed bytes can produce invalid JSON. Manual escaping logic must stay aligned with Go JSON semantics.
- **Study notes:** Escapes control bytes, `"`, `\`, HTML-sensitive `< > &`, invalid UTF-8 (`\ufffd`), and U+2028/U+2029 for JS safety.

### FILE: `sources/virtualization-containers/moby/daemon/logger/jsonfilelog/jsonlog/jsonlogbytes_test.go`
- **Purpose:** Regression tests for manual encoder behavior and JSON parseability.
- **Important symbols/config:** `TestJSONLogsMarshalJSONBuf`, regex expectations for escaping/time/attrs cases, `json.Unmarshal` validation.
- **Dependencies:** `gotest.tools/v3/assert`, `regexp`, `encoding/json`, `time`.
- **Integration role:** Locks down output format assumptions used by consumers/tooling.
- **Risks:** Regex checks are mostly prefix-based; not exhaustive equality checks. No explicit negative test around invalid `RawAttrs`.
- **Study notes:** Covers edge characters (`\r`, `&<>`, UTF-8, U+2028/U+2029, invalid byte `0xAF`, DEL `0x7F`).

### FILE: `sources/virtualization-containers/moby/daemon/logger/jsonfilelog/jsonlog/time_marshalling.go`
- **Purpose:** Allocation-conscious time-to-JSON string formatting.
- **Important symbols/config:** `jsonFormat` (`"` + RFC3339Nano + `"`), `fastTimeMarshalJSON`.
- **Dependencies:** `time`, `github.com/pkg/errors`.
- **Integration role:** Used by `MarshalJSONBuf` so every record always includes a timestamp in RFC3339Nano JSON-string form.
- **Risks:** Hard year bounds (`<0` or `>=10000`) return error; callers must handle and may drop log writes if propagated.
- **Study notes:** Mirrors `time.MarshalJSON` year-range rule while avoiding an extra allocation.

### FILE: `sources/virtualization-containers/moby/daemon/logger/jsonfilelog/jsonlog/time_marshalling_test.go`
- **Purpose:** Verifies year-bound failures and exact RFC3339Nano formatting with timezone offsets.
- **Important symbols/config:** `TestFastTimeMarshalJSONWithInvalidYear`, `TestFastTimeMarshalJSON`, expected quoted timestamps.
- **Dependencies:** `gotest.tools/v3/assert`, `gotest.tools/v3/assert/cmp`, `time`.
- **Integration role:** Guards correctness contract for the custom time formatter used in production encoding.
- **Risks:** Relies on `Europe/Paris` tz data availability in runtime environment.
- **Study notes:** Confirms nanosecond precision is preserved and serialized with full 9-digit fractional seconds.

