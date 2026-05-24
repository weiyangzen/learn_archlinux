# Research: sources/base-system/systemd/test/fuzz/fuzz-lldp-rx/incomplete

Source group: `group-008926-95d7b08f0919`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-lldp-rx/basic`
- **Purpose:** Baseline LLDP receive-frame fuzz seed for `fuzz-lldp-rx`; appears to represent a mostly well-formed packet with mandatory + common optional TLVs.
- **Important symbols/configuration:** Contains readable fragments `1/3`, `Port`, `SYS`, `foo`, consistent with Port ID/description/system-name style LLDP content; ends with NULs consistent with frame termination/padding.
- **Dependencies:** Consumed by systemd’s LLDP RX fuzz harness and underlying LLDP parser logic (length/type TLV decoding, string handling).
- **Integration role:** “Known-good-ish” corpus entry that helps keep valid parse paths reachable while mutational fuzzing explores nearby states.
- **Risks:** Binary fixture is opaque in plain text; subtle parser changes (TLV length checks, string validation) can invalidate expectations without obvious diffs.
- **Study notes:** Hex-dump and map TLVs by IEEE 802.1AB type/length fields; use this sample as control when comparing failures from malformed seeds.

### `sources/base-system/systemd/test/fuzz/fuzz-lldp-rx/incomplete`
- **Purpose:** Truncated/incomplete LLDP frame seed to exercise early-EOF, short-read, and partial-TLV handling.
- **Important symbols/configuration:** Shares leading bytes with `basic` (same initial structure, including `1/3`) but stops earlier; lacks later optional TLVs and full termination pattern.
- **Dependencies:** Same fuzz harness/parser path as `basic`, with emphasis on bounds checks and graceful parse abort paths.
- **Integration role:** Ensures fuzz target keeps coverage on error-handling branches, not only successful decode paths.
- **Risks:** If parser error contracts change, this seed may drift from “expected malformed” into undefined behavior or no-op coverage.
- **Study notes:** Compare byte-for-byte against `basic` to identify exact cut point; trace which TLV decode stage first detects truncation.

### `sources/base-system/systemd/test/fuzz/fuzz-lldp-rx/oui`
- **Purpose:** LLDP seed focused on organizationally specific TLVs (OUI extensions), expanding parser coverage beyond core TLVs.
- **Important symbols/configuration:** Includes readable `Vlan51` and multiple non-ASCII OUI-like byte sequences, indicating vendor/standards extension payloads and subtype variation.
- **Dependencies:** Depends on LLDP parser support for org-specific TLV dispatch, subtype handling, and vendor payload length validation.
- **Integration role:** Drives extension-code paths (OUI parsing) that are easy to miss with only minimal LLDP samples.
- **Risks:** OUI/subtype parsing is a common bug surface (length math, unknown subtype behavior, string extraction from binary blobs).
- **Study notes:** Decode as TLV stream and isolate each org-specific block (OUI + subtype + payload); verify unknown/unsupported OUI handling remains non-crashing and deterministic.

