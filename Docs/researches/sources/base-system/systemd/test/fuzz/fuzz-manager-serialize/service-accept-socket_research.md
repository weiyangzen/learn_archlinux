# Research: sources/base-system/systemd/test/fuzz/fuzz-manager-serialize/service-accept-socket

Source group: `group-008927-58aa7eeddd39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-manager-serialize/activation-details`
- Purpose: Fuzz corpus seed for manager state deserialization, focused on `job` activation metadata parsing.
- Important symbols/configuration: `activation-details-unit-type=path`; repeated empty `activation-details-unit-name`; unit header `y.service`.
- Dependencies and integration role: Consumed by `fuzz-manager-serialize` to exercise manager/unit/job load paths that parse activation detail key-value lines.
- Risks: Duplicate keys and empty values can expose last-write-wins bugs, null/empty-string handling issues, or inconsistent job attachment state.
- Study notes: Check how parser handles repeated `activation-details-unit-name` and type/name consistency against unit suffix (`.service` vs `path`).

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-manager-serialize/bogus-unit-type`
- Purpose: Negative seed for mismatched activation unit typing.
- Important symbols/configuration: `d.socket`, `job`, `activation-details-unit-type=service`.
- Dependencies and integration role: Targets activation-details validation logic during deserialize.
- Risks: Type/suffix mismatch may bypass assumptions and trigger invalid cast/dispatch behavior if code trusts one source over another.
- Study notes: Verify whether invalid combinations are rejected, sanitized, or accepted with degraded semantics.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-manager-serialize/empty-attachment-path`
- Purpose: High-entropy malformed input to stress line tokenizer and field parser recovery.
- Important symbols/configuration: Corrupted keys/values (`curr    :er`, `stat25 0`, `condi/dpad-nriv-j0`), escaped unit-like name (`run-stedm\x2dsysctl.service.mount`), partial known fields (`ip-bpf-egress-installed=...`).
- Dependencies and integration role: Exercises resilience of deserialize routines against truncated/garbled manager/unit records.
- Risks: Parser desync across record boundaries, out-of-bounds reads on malformed separators, unintended acceptance of junk keys.
- Study notes: Track how unknown keys and malformed assignment syntax are handled; ensure robust skip/recover behavior.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-manager-serialize/invalid-varlink-sock`
- Purpose: Validate varlink socket descriptor parsing and bounds checks.
- Important symbols/configuration: `varlink-server-socket-fd=-3` (invalid negative FD), second valid-looking entry with fd `44`, malformed surrounding tokens.
- Dependencies and integration role: Hits manager varlink endpoint restore logic during state load.
- Risks: Negative FD acceptance, partial overwrite when mixed valid/invalid entries appear, inconsistent socket-table state.
- Study notes: Confirm strict FD validation (`>=0`) and deterministic behavior when multiple varlink entries exist.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-manager-serialize/netns-invalid-socket`
- Purpose: Boundary test for namespace socket FD parsing.
- Important symbols/configuration: Leading NUL-like byte, `netns-socket-1=-2`.
- Dependencies and integration role: Exercises namespace-related runtime restoration fields in manager deserialize path.
- Risks: Signed integer mishandling, invalid FD propagation into later namespace setup code.
- Study notes: Verify parser rejects/stubs negative namespace sockets without contaminating runtime structures.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-manager-serialize/service-accept-socket`
- Purpose: Fuzz seed targeting `accept-socket` restoration in service-related records.
- Important symbols/configuration: `accept-socket=...` with fragmented/noncanonical value layout; noisy surrounding lines.
- Dependencies and integration role: Targets service/job attachment parsing where accepted socket metadata is restored.
- Risks: Ambiguous tokenization can mis-bind socket identity to wrong unit, or trigger parse state corruption.
- Study notes: Inspect expected `accept-socket` wire format in serializer and ensure deserializer enforces it strictly.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-manager-serialize/socket-int-max`
- Purpose: Integer boundary seed.
- Important symbols/configuration: `socket=2147483647 5` (32-bit signed max for first field).
- Dependencies and integration role: Exercises socket field numeric parsing and potential conversion to internal FD/index types.
- Risks: Overflow/underflow if intermediate types differ (`int` vs wider/narrower), edge-case acceptance leading to unusable descriptors.
- Study notes: Confirm range checks and failure paths for extreme numeric values.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-manager-serialize/state`
- Purpose: Rich near-realistic serialized manager snapshot used as a broad coverage corpus seed.
- Important symbols/configuration:
- Global manager fields: job counters (`current-job-id`, `n-installed-jobs`), taint/status flags, timestamp pairs, notify/user-lookup/subscription state.
- Runtime mappings: `exec-runtime=... tmp-dir=... var-tmp-dir=...` plus namespace socket fields.
- Varlink endpoints: `varlink-server-socket-address=...` with FDs.
- Multiple unit blocks across types (`.socket`, `.target`, `.device`, `.service`, `.mount`, `.slice`) with state/result/cgroup/accounting/job fields.
- Escaped unit names (`\x2d`) and repeated/empty fields (e.g., empty job and activation-details keys).
- Dependencies and integration role: Core corpus entry for end-to-end manager+unit deserialize logic, cross-type field dispatch, and state-machine reconstruction.
- Risks: Cross-record boundary mistakes, duplicated-key precedence ambiguity, optional-empty field handling, inconsistent cgroup/accounting restoration, and timestamp tuple parsing errors.
- Study notes: Use this as baseline to map serialized keys to deserialize handlers; compare behavior when mutated by nearby negative seeds to detect fragile assumptions.

