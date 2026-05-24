# Research: sources/base-system/dbus/test/data/sha-1/byte-messages.sha1

Source group: `group-001449-8f0f8acae40e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/test/data/sha-1/Readme.txt`
- **Purpose:** Human-readable specification for the SHA-1 test corpus (NIST SHS vectors) used by this test-data directory.
- **Important symbols/configuration:** Defines 3 test classes (`Type I`, `Type II`, `Type III`), distinguishes **bit-oriented** vs **byte-oriented** runs, and explains the compact-string message encoding (`z || b || n(1..z)`).
- **Dependencies:** Serves as the schema/contract for interpreting companion `.sha1` files (message files and hash files).
- **Integration role:** Reference document for parsers/test harness logic; without it, the numeric message encoding and Monte Carlo procedure are ambiguous.
- **Risks:** Legacy text encoding artifacts (`�0�`) can confuse strict parsers; implementers may mis-handle bit-length vs byte-length semantics or compact-string alternation rules.
- **Study notes:** Treat this as authoritative format guidance; map each file tokenization rule before validating digest mismatches.

## `sources/base-system/dbus/test/data/sha-1/bit-hashes.sha1`
- **Purpose:** Expected SHA-1 digest outputs for **bit-oriented** test vectors.
- **Important symbols/configuration:** Header markers (`H>...<H`, `D>`, `<D`), sections for `SHS Type 1/2/3 Hashes`, line-continuation marker `^`, uppercase 40-hex SHA-1 digests.
- **Dependencies:** Pairs with corresponding bit-oriented message vectors (not shown here) and parser logic honoring the header/section delimiters.
- **Integration role:** Golden-output fixture for regression/correctness checks of bit-level SHA-1 implementation paths.
- **Risks:** Very large static corpus; off-by-one record alignment or continuation-handling bugs can silently shift expected/actual pairing.
- **Study notes:** Verify section boundaries and digest count per section first; checksum/parity checks on parsed record counts are valuable.

## `sources/base-system/dbus/test/data/sha-1/byte-hashes.sha1`
- **Purpose:** Expected SHA-1 digest outputs for **byte-oriented** vectors.
- **Important symbols/configuration:** Same container format as bit-hashes; split into `Type 1/2/3` hash sections, `^` continuation, `D>/<D` data blocks.
- **Dependencies:** Directly coupled to `byte-messages.sha1` record order and section order.
- **Integration role:** Golden digests for byte-path validation; likely used in automated fixture-driven tests.
- **Risks:** Any parser inconsistency between message/hashes files (whitespace, continuation, section labels) breaks deterministic pairing.
- **Study notes:** Confirm one-to-one mapping by index within each type section; don’t mix type scopes across files.

## `sources/base-system/dbus/test/data/sha-1/byte-messages.sha1`
- **Purpose:** Encoded byte-oriented input messages for SHS `Type 1/2/3` tests.
- **Important symbols/configuration:** Uses compact-string encoding described in `Readme.txt`; same wrapper markers (`H>`, `D>`, `<D`, `^`); includes short/long/Monte Carlo source strings.
- **Dependencies:** Must be decoded per Readme rules and paired with `byte-hashes.sha1` in strict order.
- **Integration role:** Primary fixture input source for generating digests during tests.
- **Risks:** High risk of decoding errors (alternating run bits, total length computation, line-wrap handling); malformed parser can still produce “valid-looking” bitstrings.
- **Study notes:** Build/verify a deterministic decoder with round-trip tests on Readme example before consuming full corpus.

## Cross-file integration notes
- **Dataset structure:** `Readme.txt` defines semantics; `byte-messages.sha1` provides inputs; `byte-hashes.sha1` and `bit-hashes.sha1` provide expected outputs.
- **Test harness expectation:** Parse sectioned files, keep per-type ordering, decode messages exactly, then compare computed SHA-1 (40 hex chars) against fixture.
- **Main operational risk:** Record misalignment across huge datasets; add count checks and section-level validation to fail early.

