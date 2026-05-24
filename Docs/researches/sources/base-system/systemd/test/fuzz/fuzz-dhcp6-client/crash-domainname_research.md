# Research: sources/base-system/systemd/test/fuzz/fuzz-dhcp6-client/crash-domainname

Source group: `group-008912-a404894ae3ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp6-client/crash-13578`
- **Purpose**: Small crash reproducer seed for DHCPv6 client parser/state handling.
- **Important symbols/configuration**: Consumed by `LLVMFuzzerTestOneInput()` in `src/libsystemd-network/fuzz-dhcp6-client.c`; fuzzer `max_len = 65536`. Harness runs this input through client states `INFORMATION_REQUEST`, `SOLICITATION`, and `REQUEST` (non-empty only).
- **Dependencies**: `sd_dhcp6_client` state machine (`sd-dhcp6-client.c`) and DHCPv6 option/message parsing (`dhcp6-option.c`, DHCPv6 internals).
- **Integration role**: Regression corpus item likely targeting malformed option header/length with mostly short payload and zero padding.
- **Risks**: Tiny structured inputs can hit boundary checks (short read, truncated option body, transaction-id/state mismatch).
- **Study notes**: Starts with `0x07` (looks like DHCPv6 Reply-type frame form) and contains `0x001f/0x0010`-like option header bytes; useful for minimal repro debugging.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp6-client/crash-13591`
- **Purpose**: Larger crash reproducer with repeated structured fragments.
- **Important symbols/configuration**: Same harness/state triad; transaction ID is overwritten from first message bytes when input is long enough.
- **Dependencies**: DHCPv6 client receive path, option walker, lease/state transition logic.
- **Integration role**: Stresses repeated parse/reparse behavior with many option-like tuples and duplicated blocks.
- **Risks**: Parser desynchronization, integer/length edge cases, high CPU from repeated malformed segments, state transition corner cases after partial parse success.
- **Study notes**: Contains many recurring sequences (`03 00 5a ...`, `05 00 46 ...`, repeated `@E...H` byte patterns), suggesting mutational expansion around one or more valid-ish seeds.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp6-client/crash-buf-size`
- **Purpose**: Minimal buffer-size boundary testcase.
- **Important symbols/configuration**: Same libFuzzer target; especially relevant to header-length validation and short-buffer guards.
- **Dependencies**: DHCPv6 message framing and option header decode.
- **Integration role**: Regression guard for truncation/length handling.
- **Risks**: Off-by-one around `sizeof(DHCP6Message)` and option header reads from undersized payloads.
- **Study notes**: 9-byte sample (`02 44 10 1a 44 04 00 00 00`) looks like valid message prefix plus barely-enough/odd trailing fields.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp6-client/crash-domainname`
- **Purpose**: Targeted crash seed for domain-name style option decoding.
- **Important symbols/configuration**: Relevant to DHCPv6 domain parsing helpers used downstream of option parsing.
- **Dependencies**: `dhcp6-option.c` plus domain utilities (`dns-domain` helpers used in DHCP option decoding paths).
- **Integration role**: Exercises compressed/label-length validation in very short input.
- **Risks**: Label length overflow, malformed label chain termination, truncated domain list option body.
- **Study notes**: Contains `0x0018`-looking option code bytes and tiny payload with label-like octets (`05 00 0e 0c...`), consistent with malformed domain option data.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp6-client/crash-initial1`
- **Purpose**: Early-stage crash reproducer with two compact structured blocks.
- **Important symbols/configuration**: Passes through all harness states; transaction ID is set from input.
- **Dependencies**: Client state machine + option parse + send/reply handling in test-mode socket path.
- **Integration role**: Seed around “initial parse + state transition” paths.
- **Risks**: Transition assertion failures when malformed reply-like data partially matches expected transaction/state.
- **Study notes**: Repeats near-identical substructures; includes likely option headers (`00 0e`, `00 18`, `00 07`) and high-bit bytes for malformed values.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp6-client/crash-initial2`
- **Purpose**: High-entropy, medium-large reproducer for deeper parser/state interactions.
- **Important symbols/configuration**: Same harness, with preconfigured client FQDN, MUD URL, user/vendor classes, PD hint, and vendor options before input ingestion.
- **Dependencies**: DHCPv6 core parser plus string/domain handling, option nesting logic, and lease/state callbacks.
- **Integration role**: Broad regression seed likely preserved for multi-path coverage (message parse, option loops, malformed text-like payload sections).
- **Risks**: Nested option length inconsistencies, pathological loops on repeated delimiters, memory/CPU pressure from dense malformed blocks.
- **Study notes**: Contains many repeated separators (`-----`, `:::::`), marker strings (`Microsoft`, `WSL` fragments), and repeated binary motifs; likely mutation-amplified from a smaller seed while preserving crash-relevant bytes.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp6-client/crash-initial3`
- **Purpose**: Compact crash seed with multiple short option-like records.
- **Important symbols/configuration**: Useful for early receive/dispatch and state transition checks due to small size.
- **Dependencies**: DHCP6 message decode and option header parser.
- **Integration role**: Regression item covering malformed but structured “initial” packet variants.
- **Risks**: Truncated option arrays and mixed valid/invalid field boundaries.
- **Study notes**: Starts with message-like header then several short tuples (`00 03`, `00 46`, `00 1a`, etc.) and sentinel-like `ff` values.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp6-client/dnr_v6`
- **Purpose**: Functional seed for DHCPv6 DNR option parsing (not just crash fuzzing).
- **Important symbols/configuration**: Aligns with `SD_DHCP6_OPTION_V6_DNR` handling in `dhcp6-option.c` (`0x0090` observed); includes two domain blocks.
- **Dependencies**: DHCPv6 option parser + DNS domain decoding utilities.
- **Integration role**: Coverage seed for valid-ish DNR structures and domain extraction.
- **Risks**: DNR subfield length validation and domain decoding edge cases.
- **Study notes**: Contains readable labels (`abc`, `xyz`, `dot`) and two mirrored DNR-like records, useful as a baseline when minimizing DNR-related crashes.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp6-client/oss-fuzz-10746`
- **Purpose**: Imported OSS-Fuzz reproducer.
- **Important symbols/configuration**: Same harness, typically preserved as upstream regression artifact.
- **Dependencies**: DHCPv6 option parsing with emphasis on unusual whitespace/`0xff` heavy payload.
- **Integration role**: Guards against regressions in parser behavior on sparse-but-structured malformed inputs.
- **Risks**: Incorrect handling of odd printable/non-printable blends and short option bodies.
- **Study notes**: Begins with `0x07` and includes many `0x20` space bytes plus `0xff`, suggesting a reduced crashing pattern around lax text/length assumptions.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-dhcp6-client/oss-fuzz-11019`
- **Purpose**: Large OSS-Fuzz reproducer focusing on extreme size/content distribution.
- **Important symbols/configuration**: Still under harness cap `max_len = 65536`; this sample is ~61 KB and mostly zeros after an initial structured header.
- **Dependencies**: Input-size handling, parser early-exit logic, and any scanning loops sensitive to large sparse buffers.
- **Integration role**: Regression for “large mostly-empty packet” behavior and robustness under maximal-ish corpus inputs.
- **Risks**: Performance regressions, accidental O(n²) scans, incorrect assumptions that nonzero data continues after header.
- **Study notes**: First bytes look message/option-like, then long zero runs dominate head/mid/tail; practically a boundary/perf robustness seed rather than semantic protocol coverage.

