# Research: sources/base-system/systemd/test/fuzz/fuzz-resource-record/ub-zero-length-rdata

Source group: `group-008933-fdfeb685d838`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-resource-record/just-slash`
- **Purpose**: Tiny regression seed (12 bytes) for the DNS RR raw parser path; likely ensures very short-but-structurally-valid inputs still execute all post-parse operations.
- **Observed structure**: `00 00 2f 00 01 00 00 00 00 00 01 00` (root owner name + RR header + 1-byte RDATA).
- **Important symbols/config**: Hits `LLVMFuzzerTestOneInput()` in `src/resolve/fuzz-resource-record.c`, then `dns_resource_record_new_from_raw()` (`src/shared/dns-rr.c`) with `DNS_PACKET_SIZE_MAX` bound and `p->refuse_compression = true`.
- **Dependencies**: `dns-packet` + `dns-rr` parse layer, plus JSON/string/wire conversions (`dns_resource_record_to_json`, `dns_resource_record_to_string`, `dns_resource_record_to_wire_format`).
- **Integration role**: Corpus seed for `fuzz-resource-record` target (wired in `src/resolve/meson.build`).
- **Risks/study notes**: Minimal inputs are good at exposing off-by-one, empty/near-empty field assumptions, and conversion-path assertions after parse success.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-resource-record/oss-fuzz-54059`
- **Purpose**: OSS-Fuzz-derived regression seed (13 bytes), likely preserving a previously crashing or misparsed edge case.
- **Observed structure**: Root-name RR with short RDATA (`rdlength=2`), many ASCII spaces in class/TTL/RDATA bytes.
- **Important symbols/config**: Same parser entry and follow-up checks (`copy`, `equal`, `to_string`, `to_json`, wire-format canonical/non-canonical).
- **Dependencies**: RR decode + RR-type-specific interpretation logic in `dns-rr`.
- **Integration role**: Ensures the exact byte pattern that triggered OSS-Fuzz issue `54059` remains covered.
- **Risks/study notes**: Repo does not include issue narrative; treat as “known bad historical shape.” Space-heavy/control-light payloads often stress text-like RDATA handling and normalization paths.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-resource-record/oss-fuzz-54065`
- **Purpose**: OSS-Fuzz regression seed (11 bytes), minimal RR with zero-length RDATA.
- **Observed structure**: Root-name RR header ending at `rdlength=0`; class/TTL bytes are unusual (`0x20` pattern).
- **Important symbols/config**: Exercises parse acceptance/rejection boundary in `dns_packet_read_rr()` via `dns_resource_record_new_from_raw()`.
- **Dependencies**: Core packet reader and RR object creation.
- **Integration role**: Locks in coverage for OSS-Fuzz case `54065` across parser and conversion steps.
- **Risks/study notes**: Zero-length payloads are high-value for UB checks in type-specific decode branches that may assume non-empty RDATA.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-resource-record/oss-fuzz-54080`
- **Purpose**: Large stress seed (29,703 bytes) from OSS-Fuzz; designed to drive deep parser/state behavior beyond tiny edge cases.
- **Observed structure**: Starts as root-name RR header, then very large mixed payload with long zero runs, repeated `a`/`Y` blocks, high-byte blocks, and control bytes.
- **Important symbols/config**: Still gated by `outside_size_range(..., DNS_PACKET_SIZE_MAX)` and parsed as a single raw RR blob; then serialized to string/JSON and wire format twice.
- **Dependencies**: Heavy exercise of `dns-packet` bounds handling plus RR-type-specific RDATA parsing and serializers.
- **Integration role**: “Stress corpus” anchor for memory-safety and algorithmic robustness in `fuzz-resource-record`.
- **Risks/study notes**: Best candidate for OOB/overflow/time-complexity regressions; large patterned payloads also test parser early-exit correctness vs partial consumption assumptions.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-resource-record/oss-fuzz-54090`
- **Purpose**: OSS-Fuzz regression seed (110 bytes) with medium-size, high-entropy RDATA likely targeting a complex RR subtype path.
- **Observed structure**: Root-name RR, type `0x0032` (numeric 50), `rdlength=0x005d` with dense non-text bytes and embedded short ASCII fragments.
- **Important symbols/config**: Same harness path; successful parse is followed by copy/equality/JSON/string/wire conversion assertions.
- **Dependencies**: Complex RDATA decode and pretty-print/JSON export routines.
- **Integration role**: Preserves a previously discovered parser corner case (`54090`) in CI fuzz corpus.
- **Risks/study notes**: Medium structured blobs are typical for semantic parser bugs (field-length interplay, bitmap/variable-length sections), not just raw bounds errors.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-resource-record/ub-zero-length-rdata`
- **Purpose**: Explicit UB-focused regression seed (name indicates undefined-behavior fix validation).
- **Observed structure**: 11-byte root-name RR with `rdlength=0`.
- **Important symbols/config**: Directly validates `dns_resource_record_new_from_raw()` and all post-parse conversion calls do not trigger UB for empty payloads.
- **Dependencies**: RR parser plus per-type accessors used by JSON/string/wire conversion.
- **Integration role**: Sentinel corpus entry for sanitizer-era bug class (zero-length RDATA handling).
- **Risks/study notes**: Keep this seed unchanged; it is small but high-signal for reintroduced “read first byte without length check” style regressions.

