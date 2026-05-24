# Research: sources/base-system/dbus/test/data/invalid-messages/fixed-array-not-divisible.message-raw.license

Source group: `group-001447-ec6d6438b66d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/dbus/test/data/invalid-messages/boolean-has-no-value.message-raw`
- **Purpose:** Binary negative-test fixture for a malformed D-Bus message (`boolean` missing its value payload).
- **Important symbols/config:** Raw wire bytes only; no inline annotation, so semantics come from filename and test harness expectations.
- **Dependencies:** D-Bus marshalling/parser validation tests that consume `*.message-raw` fixtures.
- **Integration role:** Ensures parser rejects structurally incomplete boolean data instead of reading past bounds or accepting invalid input.
- **Risks:** Opaque binary makes intent easy to lose; if parser rules change, fixture may fail for a different reason than intended.
- **Study notes:** Pair with nearby `.hex`-style fixtures for decoding conventions; this file lacks a human-readable derivation source.

### `sources/base-system/dbus/test/data/invalid-messages/boolean-has-no-value.message-raw.license`
- **Purpose:** SPDX metadata for the corresponding raw fixture.
- **Important symbols/config:** `SPDX-FileCopyrightText: 2003 Red Hat, Inc.`, `SPDX-License-Identifier: MIT`.
- **Dependencies:** Repo/license-scanning tooling.
- **Integration role:** Keeps test corpus legally attributable and machine-parseable.
- **Risks:** If separated from fixture, attribution can be lost in downstream packaging.
- **Study notes:** Older copyright year suggests legacy fixture provenance.

### `sources/base-system/dbus/test/data/invalid-messages/fixed-array-not-divisible.message-raw`
- **Purpose:** Binary invalid-message fixture where a fixed-width array length is impossible.
- **Important symbols/config:** Intended invalidity: array of `int64` (`at`) declared as **5 bytes**.
- **Dependencies:** Consumed by low-level message parser tests.
- **Integration role:** Verifies fixed-array length divisibility checks (element size alignment validation).
- **Risks:** Fuzzer-origin noise may trigger other validation errors first, potentially reducing test specificity.
- **Study notes:** Use `.hex` companion to understand exact field layout and why failure should occur.

### `sources/base-system/dbus/test/data/invalid-messages/fixed-array-not-divisible.message-raw.hex`
- **Purpose:** Annotated source-of-truth hex dump for generating the above raw fixture.
- **Important symbols/config:**  
  - Endianness `6c` (little-endian), protocol version `1`.  
  - Undefined message/header codes intentionally used.  
  - Critical invalid field: `0500 0000` for array-of-`int64` byte length.  
  - Rebuild command documented via `sed ... | xxd -p -r`.
- **Dependencies:** `sed`, `xxd` for regeneration; parser logic for signature/type checking.
- **Integration role:** Documents malformed construction so failures are reproducible and reviewable.
- **Risks:** Comments may drift from binary if regenerated incorrectly; test might validate multiple errors, not only divisibility.
- **Study notes:** Good reference for D-Bus header-array `(yv)` encoding and alignment/padding behavior.

### `sources/base-system/dbus/test/data/invalid-messages/fixed-array-not-divisible.message-raw.license`
- **Purpose:** SPDX license metadata for the fixture and annotation.
- **Important symbols/config:** Copyright 2022 Evgeny Vereshchagin, Collabora Ltd.; MIT.
- **Dependencies:** Compliance/tooling only.
- **Integration role:** Tracks ownership of fuzzer-derived test material.
- **Risks:** Minimal technical risk; mostly governance.
- **Study notes:** Modern corpus addition compared to older Red Hat-era fixtures.

### `sources/base-system/dbus/test/data/invalid-messages/issue418.message-raw`
- **Purpose:** Raw composite invalid fixture tied to “issue418”; intentionally malformed in multiple ways.
- **Important symbols/config:** Encodes broken signature nesting and malformed variant signatures.
- **Dependencies:** Parser robustness tests, especially signature parser and variant header handling.
- **Integration role:** Regression target for a historically reported parser bug cluster.
- **Risks:** Multi-fault fixture can obscure which validation path is being asserted.
- **Study notes:** Use simplified sibling fixtures for single-fault isolation.

### `sources/base-system/dbus/test/data/invalid-messages/issue418.message-raw.hex`
- **Purpose:** Annotated explanation of `issue418` malformed packet.
- **Important symbols/config:** Explicitly lists three invalidities:  
  1. Mis-nested `()` / `{}` in signature.  
  2. Zero-length variant signature.  
  3. Truncated overlong variant signature (`0xff` length but insufficient bytes).
- **Dependencies:** `sed` + `xxd` regeneration pipeline; D-Bus signature grammar validation.
- **Integration role:** Canonical documentation for a multi-vector negative test.
- **Risks:** Because multiple errors coexist, parser behavior/order changes may alter observed failure reason.
- **Study notes:** Comments point to split fixtures (`mis-nested`, `truncated`, `zero-length`) for deterministic unit expectations.

### `sources/base-system/dbus/test/data/invalid-messages/issue418.message-raw.license`
- **Purpose:** SPDX licensing for `issue418` files.
- **Important symbols/config:** 2022 Evgeny Vereshchagin + Collabora; MIT.
- **Dependencies:** Compliance scanners.
- **Integration role:** Legal metadata continuity.
- **Risks:** None beyond normal metadata drift.
- **Study notes:** Mirrors licensing style of other 2022 invalid-message additions.

### `sources/base-system/dbus/test/data/invalid-messages/mis-nested-sig.message-raw`
- **Purpose:** Simplified raw fixture isolating signature bracket/brace nesting invalidity.
- **Important symbols/config:** Signature text equivalent to malformed `(ta{ya{da{ya{yaq}}})}` pattern.
- **Dependencies:** Signature parser tests.
- **Integration role:** Single-cause regression for grammar validation.
- **Risks:** Undefined header/message types may still be tolerated differently across implementations; test should assert signature failure specifically.
- **Study notes:** Derived from `issue418` per companion `.hex`.

### `sources/base-system/dbus/test/data/invalid-messages/mis-nested-sig.message-raw.hex`
- **Purpose:** Human-readable construction of isolated mis-nested-signature case.
- **Important symbols/config:**  
  - Header array length `0x18`.  
  - Header field code `0xff` (undefined) carrying signature length `0x15`.  
  - Payload string shows mismatched nesting sequence.
- **Dependencies:** Regeneration via `sed|xxd`; signature grammar checker.
- **Integration role:** Keeps a minimal repro for one parser rule.
- **Risks:** If parser rejects undefined header field before parsing variant signature, test may become less targeted.
- **Study notes:** Useful for studying D-Bus signature nesting invariants independent of body parsing.

### `sources/base-system/dbus/test/data/invalid-messages/mis-nested-sig.message-raw.license`
- **Purpose:** SPDX metadata for mis-nested fixture.
- **Important symbols/config:** 2022 Evgeny Vereshchagin and Collabora; MIT.
- **Dependencies:** License tooling.
- **Integration role:** Attribution for derived/fuzzer-based testcase.
- **Risks:** Low.
- **Study notes:** Same ownership as `issue418`, confirming derivation lineage.

### `sources/base-system/dbus/test/data/invalid-messages/truncated-variant-sig.message-raw`
- **Purpose:** Raw fixture for truncated variant signature length encoding.
- **Important symbols/config:** Declares variant signature length `0xff` but provides only short trailing bytes.
- **Dependencies:** Header variant parser, bounds checking logic.
- **Integration role:** Verifies robust handling of declared-length overrun in headers.
- **Risks:** Potential overlap with generic truncation checks; ensure assertion targets variant signature path.
- **Study notes:** Clean single-fault fixture for reproducible failure classification.

### `sources/base-system/dbus/test/data/invalid-messages/truncated-variant-sig.message-raw.hex`
- **Purpose:** Annotated source for truncated variant-signature invalid case.
- **Important symbols/config:**  
  - Header struct array length `0x04`.  
  - Field code `0xff`, signature length byte `0xff`, then immediate truncation (`0000`).  
  - Includes alignment padding.
- **Dependencies:** `sed`, `xxd`; message header parser.
- **Integration role:** Minimal test for “declared signature exceeds available bytes”.
- **Risks:** Tiny header may also be invalid for structural reasons; parser error ordering matters.
- **Study notes:** Helpful for fuzz-hardening around length-prefixed fields.

### `sources/base-system/dbus/test/data/invalid-messages/truncated-variant-sig.message-raw.license`
- **Purpose:** SPDX metadata for truncated-variant fixture.
- **Important symbols/config:** Copyright 2022 Collabora Ltd.; MIT.
- **Dependencies:** Compliance automation.
- **Integration role:** Legal metadata.
- **Risks:** None technical.
- **Study notes:** Single-holder copyright unlike some shared files.

### `sources/base-system/dbus/test/data/invalid-messages/zero-length-variant-sig.message-raw`
- **Purpose:** Raw fixture where a variant signature is zero-length (invalid by D-Bus signature rules).
- **Important symbols/config:** Signature length byte `0x00` with empty signature terminator.
- **Dependencies:** Variant signature validator.
- **Integration role:** Ensures explicit rejection of empty variant signature declarations.
- **Risks:** Could be conflated with undefined header-field handling unless tests assert exact error class.
- **Study notes:** Companion to truncated variant case; together cover lower/upper malformed bounds.

### `sources/base-system/dbus/test/data/invalid-messages/zero-length-variant-sig.message-raw.hex`
- **Purpose:** Annotated construction of zero-length variant signature testcase.
- **Important symbols/config:**  
  - Header array length `0x03`.  
  - Field code `0xff`, signature length `0x00`, empty string `\0`, alignment padding.
- **Dependencies:** `sed|xxd` generation; variant signature grammar checks.
- **Integration role:** Targeted negative test for minimum-length constraint violation.
- **Risks:** Very small malformed header may fail earlier in some parser implementations.
- **Study notes:** Minimal bytes make it useful for unit tests and sanitizer-assisted fuzz triage.

### `sources/base-system/dbus/test/data/invalid-messages/zero-length-variant-sig.message-raw.license`
- **Purpose:** SPDX licensing for zero-length variant fixture.
- **Important symbols/config:** 2022 Collabora Ltd.; MIT.
- **Dependencies:** License scanners.
- **Integration role:** Maintains repository-wide test-data licensing consistency.
- **Risks:** None technical.
- **Study notes:** Matches other simplified issue418-derived fixtures.

