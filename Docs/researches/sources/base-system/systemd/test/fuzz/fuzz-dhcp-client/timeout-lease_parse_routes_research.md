# Research: sources/base-system/systemd/test/fuzz/fuzz-dhcp-client/timeout-lease_parse_routes

Source group: `group-008909-f8e5ed023ac1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-dhcp-client/dnr_invalid`
- **Purpose:** Negative fuzz seed for DHCP client parsing of a DNR-related option block (domain/address metadata), meant to trigger reject/error paths.
- **Important symbols/config:** Visible fragments include malformed label-like text (`dot`) and inconsistent length/terminator patterns, suggesting invalid DNS-style name encoding.
- **Dependencies:** Exercises DHCP option TLV parsing plus DNR/domain decoding logic in the DHCP client fuzz target.
- **Integration role:** Corpus regression input for `fuzz-dhcp-client`; keeps previously found malformed-input behavior covered.
- **Risks covered:** Length underflow/overflow, label parsing bounds, invalid termination handling, and duplicate/partial option handling.
- **Study notes:** Best understood by side-by-side diff against `dnr_v4` to isolate required invariants for “valid” DNR parsing.

### `sources/base-system/systemd/test/fuzz/fuzz-dhcp-client/dnr_v4`
- **Purpose:** Positive/structured seed for DHCPv4 DNR-style option parsing.
- **Important symbols/config:** Contains repeated human-readable label groups (`abc`, `xyz`, `dot`) and IPv4-like byte quads (`01 02 03 04`, `05 06 07 08`) inside option-like TLVs.
- **Dependencies:** DHCP packet header parsing, option walker, and domain/address extraction paths.
- **Integration role:** Baseline “parses deep enough” input to complement invalid DNR seeds and improve coverage of normal decode logic.
- **Risks covered:** Multi-record option parsing, repeated blocks, name decoding correctness, and parser state transitions across adjacent TLVs.
- **Study notes:** Decode TLV boundaries and map each block to parsed lease fields to confirm which sub-parser consumes each segment.

### `sources/base-system/systemd/test/fuzz/fuzz-dhcp-client/overload-file-roundtrip`
- **Purpose:** Seed targeting option-overload behavior with roundtrip expectations (parse then re-emit).
- **Important symbols/config:** Includes `ABC123` and dense padding-like regions consistent with BOOTP `sname`/`file` field stress; likely includes overload-related option usage.
- **Dependencies:** DHCP header parser, overloaded-option extraction from fixed fields, and serialization/roundtrip code.
- **Integration role:** Guards against regressions where overloaded options parse but fail to serialize consistently (or vice versa).
- **Risks covered:** Fixed-field boundary mistakes, truncation, inconsistent canonicalization, and parse/serialize asymmetry.
- **Study notes:** Useful with differential checks: parsed lease object vs re-encoded packet bytes/semantics.

### `sources/base-system/systemd/test/fuzz/fuzz-dhcp-client/oversized-message`
- **Purpose:** Large stress corpus entry for oversized/malformed DHCP message handling.
- **Important symbols/config:** Extremely long, repeated packet-like chunks with many mutated option sequences, duplicated textual fragments (`localhost`, `abc/xyz`, `min 19s`), and many invalid/partial TLVs.
- **Dependencies:** Entire DHCP client parse stack, memory allocation paths, route/domain/hostname option parsers, and timeout-sensitive loops.
- **Integration role:** High-value “kitchen sink” regression seed to exercise deep parser state under size/complexity pressure.
- **Risks covered:** OOM/large allocation pressure, quadratic parsing behavior, integer overflow in length math, and parser desynchronization after corruption.
- **Study notes:** Prioritize profiling and sanitizer runs on this seed; split into minimized sub-seeds if debugging specific crash/leak paths.

### `sources/base-system/systemd/test/fuzz/fuzz-dhcp-client/parse-memleak`
- **Purpose:** Reproducer-style seed for a historical parse-time memory leak.
- **Important symbols/config:** Compact, repetitive control-byte patterns and repeated option-like fragments indicate minimized input preserving leak trigger conditions.
- **Dependencies:** Allocation/free paths in DHCP option parsing and lease object construction/teardown.
- **Integration role:** Prevents leak regressions by pinning the exact parse pattern that previously leaked.
- **Risks covered:** Missing cleanup on parse failure/early-return, double-owned buffers, and partial-object teardown gaps.
- **Study notes:** Run under ASan/LSan with this seed alone to verify no retained allocations across parse attempts.

### `sources/base-system/systemd/test/fuzz/fuzz-dhcp-client/timeout-lease_parse_routes`
- **Purpose:** Seed targeting timeout or excessive-work behavior in lease route parsing.
- **Important symbols/config:** Repeated structured blocks and option-like sequences suggest route-related fields crafted to stress loops/edge handling.
- **Dependencies:** DHCP lease route parsing logic (including route option decoding and validation), plus any timer/timeout guard behavior in harnessed path.
- **Integration role:** Regression coverage for performance/pathological-input handling in route parsing rather than just crash safety.
- **Risks covered:** Unbounded iteration, expensive malformed-route handling, and timeout-prone parse branches.
- **Study notes:** Measure per-seed execution time and branch coverage; inspect route option length/count validation to confirm strict upper bounds.

