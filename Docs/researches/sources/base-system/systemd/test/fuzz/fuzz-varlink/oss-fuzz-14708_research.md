# Research: sources/base-system/systemd/test/fuzz/fuzz-varlink/oss-fuzz-14708

Source group: `group-008939-d34388a92a50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-varlink/array`
- **Purpose:** Minimal seed with a JSON nested empty array (`[[]]`) plus trailing NUL, to exercise non-object top-level handling in the varlink fuzz target.
- **Important symbols/config:** Top-level array instead of expected varlink object; explicit `\0` terminator.
- **Dependencies:** Varlink message parser and its JSON frontend.
- **Integration role:** Baseline corpus entry ensuring parser rejects/handles structurally valid-but-semantic-invalid input.
- **Risks:** If object-only assumptions are unchecked, may trigger bad casts/logic errors.
- **Study notes:** Good “shape mismatch” seed for fast regression checks.

### `sources/base-system/systemd/test/fuzz/fuzz-varlink/do-something`
- **Purpose:** Canonical method-call-like message seed.
- **Important symbols/config:** `"method": "io.test.DoSomething"`, `"parameters": {"foo":"bar"}`.
- **Dependencies:** Varlink method-call parsing path; string field extraction.
- **Integration role:** Positive/near-positive control to keep normal parsing coverage alive in corpus.
- **Risks:** If schema is strict elsewhere, this may still be semantically rejected; useful for parser-vs-dispatch separation.
- **Study notes:** Useful anchor when triaging crashes from malformed neighbors.

### `sources/base-system/systemd/test/fuzz/fuzz-varlink/huge-method`
- **Purpose:** Stress test for very long `method` value.
- **Important symbols/config:** Single JSON object with `"method"` set to extremely long whitespace-like payload; trailing NUL.
- **Dependencies:** Allocator behavior, string length checks, JSON token buffering.
- **Integration role:** Probes size limits and potential O(n²) behavior in method-name handling.
- **Risks:** CPU/memory blowups, truncation bugs, integer overflow in length accounting.
- **Study notes:** Compare behavior with explicit max-method-length guards.

### `sources/base-system/systemd/test/fuzz/fuzz-varlink/method-call`
- **Purpose:** Structured realistic call payload with nested objects.
- **Important symbols/config:** `"method": "org.example.ftl.CalculateConfiguration"` and nested `"current"/"target"` coordinates.
- **Dependencies:** Deep object parsing, nested key lookup, numeric-as-string handling.
- **Integration role:** Coverage for multi-level parameter trees and typical field names.
- **Risks:** Type confusion if downstream expects numeric types not strings.
- **Study notes:** Useful for validating error paths when fields are malformed/missing.

### `sources/base-system/systemd/test/fuzz/fuzz-varlink/method-error`
- **Purpose:** Seed for varlink error-message form.
- **Important symbols/config:** `"error": "org.example.ftl.ParameterOutOfRange"`, with `"field"` detail.
- **Dependencies:** Error-object branch in parser; mutual exclusivity logic (`method` vs `error`).
- **Integration role:** Ensures error response parsing remains covered, not only request/reply.
- **Risks:** Incorrect state transitions if parser assumes method-call shape.
- **Study notes:** Pair with reply/call seeds to test message-kind discrimination.

### `sources/base-system/systemd/test/fuzz/fuzz-varlink/method-reply`
- **Purpose:** Seed for successful reply-style payload.
- **Important symbols/config:** Top-level `"parameters"` only, containing `"configuration"` object.
- **Dependencies:** Reply decoding path and nested object extraction.
- **Integration role:** Covers response parsing without `method`/`error`.
- **Risks:** Ambiguity handling between call/reply forms if validation is weak.
- **Study notes:** Good for asserting tolerant-but-safe parsing of partial protocol shapes.

### `sources/base-system/systemd/test/fuzz/fuzz-varlink/oss-fuzz-14688`
- **Purpose:** OSS-Fuzz-derived reproducer seed for pathological whitespace/padding + huge method string.
- **Important symbols/config:** Leading spaces, oversized `"method"` value, trailing NUL and extra padding.
- **Dependencies:** Input framing, tokenizer robustness under heavy padding.
- **Integration role:** Preserves previously discovered failure-inducing shape in regression corpus.
- **Risks:** Timeout risks from scanning large low-entropy buffers; potential parser edge-state bugs.
- **Study notes:** Keep minimized variant and original reproducer both if they hit different edges.

### `sources/base-system/systemd/test/fuzz/fuzz-varlink/oss-fuzz-14708`
- **Purpose:** Complex OSS-Fuzz reproducer with concatenated malformed fragments and binary garbage.
- **Important symbols/config:** Multiple partial JSON objects, repeated `"method"` fragments, `\0` runs, invalid bytes, stray text (`vvvvvvvv`), mixed payload boundaries.
- **Dependencies:** Stream/record boundary logic, recovery after parse failure, UTF-8/byte handling.
- **Integration role:** High-value adversarial corpus entry for parser resilience and non-crash guarantees.
- **Risks:** State desynchronization, excessive backtracking, hangs, OOM, undefined behavior on invalid byte sequences.
- **Study notes:** Strong candidate for timeout-budget and sanitizer-focused regression tests.

### `sources/base-system/systemd/test/fuzz/fuzz-varlink/timeout`
- **Purpose:** Timeout-oriented stress seed combining malformed JSON, corrupted UTF-8, partial valid varlink snippets, and long junk regions.
- **Important symbols/config:** Broken punctuation, mutated keys (`tirget`, `orgԚxample`), mixed valid fragments (`io.test.DoSomething`), binary/NUL-heavy tail.
- **Dependencies:** Error recovery loops, incremental parse logic, malformed-UTF handling.
- **Integration role:** Specifically targets worst-case parser runtime and robustness under highly noisy inputs.
- **Risks:** Infinite/very long parse loops, pathological complexity, sanitizer findings in recovery code.
- **Study notes:** Useful for performance guardrails; compare execution time against simpler malformed seeds.

