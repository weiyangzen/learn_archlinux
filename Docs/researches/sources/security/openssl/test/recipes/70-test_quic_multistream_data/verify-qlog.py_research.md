# Research: sources/security/openssl/test/recipes/70-test_quic_multistream_data/verify-qlog.py

Source group: `group-027182-77714da9f9e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/70-test_quic_multistream_data/verify-qlog.py`

**Purpose**
- Validates QUIC qlog output files (`*.sqlog`) produced by tests, enforcing schema/field expectations and minimum coverage thresholds for events and frame types.
- Fails fast via exceptions when format/content deviates from expected OpenSSL qlog behavior.

**Important symbols / configuration**
- `re_version`: regex requiring `vantage_point.name` to look like `OpenSSL/x.y.z... (...)`.
- Exceptions:
  - `Unexpected`: semantic/validation failures with file context.
  - `Malformed`: JSON parsing failures with line context.
- Global counters:
  - `event_type_counts`: total per event name.
  - `frame_type_counts`: nested per event name -> frame type.
- Input config:
  - `QLOGDIR` env var (required), scanned for `*.sqlog`.
- Validation functions:
  - `load_file()`: expects JSON-SEQ record separator (`\x1e`) per line.
  - `check_header()`: enforces qlog header fields and fixed values (`qlog_format=JSON-SEQ`, `qlog_version=0.3`, `time_format=delta`, `protocol_type=["QUIC"]`, valid vantage point).
  - `check_event()`: validates event shape; packet events trigger deeper packet/frame checks.
  - `check_packet_header()`: validates packet-type-specific required fields.
  - `check_frame()`: counts observed frame types.
  - `run()`: aggregate assertions (file count, required event frequency, required sent/received frame presence).

**Dependencies**
- Standard library only: `sys`, `os`, `glob`, `json`, `re`.
- Runtime dependency on test-generated qlog artifacts and `QLOGDIR` environment setup.

**Integration role**
- Acts as a recipe-level oracle in OpenSSL QUIC test flow, turning output logs into pass/fail criteria for both:
  - structural correctness (schema-ish validation),
  - behavioral coverage (ensuring broad event/frame production across many test runs).

**Risks / fragility**
- Hard-coded thresholds (`num_files >= 300`, event count >= 100) may be flaky under reduced test matrices or environment changes.
- Broad `except:` in JSON parse hides specific parse errors; dumps full file content (potentially noisy/large).
- `load_file()` assumes non-empty lines (`line[0]`), so blank lines would raise unexpected index error path.
- Global mutable counters can complicate reuse if `run()` were called multiple times in-process.
- Strict version/name regex may break with legitimate format evolution.

**Study notes**
- This script is both schema validation and statistical coverage check; it is not a generic qlog validator.
- Packet/frame validation is intentionally limited to `transport:packet_sent` and `transport:packet_received`.
- Required frame types are enforced bidirectionally (must appear in both sent and received events at least once).

