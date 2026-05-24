# Research: sources/base-system/util-linux/tests/expected/utmp/utmpdump-totxt-ipv6

Source group: `group-009383-13cfb467cf63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/utmp/last-dns`
- **Purpose:** Golden output for `last` when DNS reverse lookup is enabled on IPv4 wtmp data.
- **Important symbols/config:** Sections `dns short`, `dns long`, `dns host last`; hostname formatting differs (`a.root-servers.*` vs full `a.root-servers.net`), and host-column placement changes in `host last`.
- **Dependencies:** `last` output formatting logic, reverse-DNS resolution behavior, fixed test fixture `wtmp-a`.
- **Integration role:** Used by test harness to assert CLI text stability for DNS display modes.
- **Risks:** Column width/truncation (`*`) and locale/time formatting changes can break snapshots.
- **Study notes:** Footer line `wtmp-a begins ...` is part of contract, not incidental output.

### `sources/base-system/util-linux/tests/expected/utmp/last-ipv6-dns`
- **Purpose:** IPv6 counterpart of DNS-enabled `last` expectations.
- **Important symbols/config:** Same three modes (`short/long/host last`) but with `IPv6` session type and `wtmp-ipv6` fixture.
- **Dependencies:** IPv6 address-to-hostname path, `last` DNS mode selection, deterministic fixture timestamps.
- **Integration role:** Confirms parity between IPv4 and IPv6 rendering behavior.
- **Risks:** IPv6 formatting width and resolver behavior regressions can alter exact text.
- **Study notes:** Ensures resolved hostname presentation is identical in shape to IPv4 tests.

### `sources/base-system/util-linux/tests/expected/utmp/last-ipv6-nodns`
- **Purpose:** Expected output for IPv6 with DNS disabled (raw IP shown).
- **Important symbols/config:** `show ip` displays truncated IP with `*`; `show ip last` moves full address to rightmost column.
- **Dependencies:** No-DNS code path, host placement formatting mode, `wtmp-ipv6`.
- **Integration role:** Guards against accidental DNS dependency in “numeric host” modes.
- **Risks:** IPv6 truncation logic and column alignment are brittle to formatting refactors.
- **Study notes:** Distinguishes truncation behavior from full-value behavior in one fixture.

### `sources/base-system/util-linux/tests/expected/utmp/last-nodns`
- **Purpose:** Broad golden file for many `last` display/filter modes with DNS off.
- **Important symbols/config:**  
  - Sections cover `basic output`, `include system`, `show ip`, `no host`, `full times`, `no time`, `iso-8601 time`, `since and until`, `present`.  
  - Record labels include user/system pseudo-users (`reboot`, `shutdown`, `runlevel`, `oldtime`, `newtime`, `init`, `login`, etc.).  
  - Special states: `still running`, `gone - no logout`, `down`, duration formatting, and long-span timestamp edge case (1970→2038).
- **Dependencies:** `last` option parsing, utmp/wtmp record-type mapping, date/time formatter variants, filtering by time window/presence.
- **Integration role:** High-coverage regression oracle for core `last` behavior.
- **Risks:** Very snapshot-sensitive: locale, timezone, field-width, string renames (`user_pr*` vs full names), and ordering changes can trigger failures.
- **Study notes:** This file effectively documents expected semantics for most visible `last` modes; use it as primary behavior map before changing output code.

### `sources/base-system/util-linux/tests/expected/utmp/utmpdump-circle`
- **Purpose:** Expected result for “circle”/roundtrip-style `utmpdump` test where no output should be produced.
- **Important symbols/config:** Literal contract is `no output expected`.
- **Dependencies:** Test harness interpretation of empty output success condition.
- **Integration role:** Verifies silent-success behavior for this scenario.
- **Risks:** Any added logging/noise to stdout can falsely fail test.
- **Study notes:** Keep diagnostic output on stderr (or gated) to preserve this contract.

### `sources/base-system/util-linux/tests/expected/utmp/utmpdump-subsecond`
- **Purpose:** Validates `utmpdump` handling of subsecond timestamps and conversion normalization.
- **Important symbols/config:** Header note says trailing precision loss is expected; records include microsecond-form timestamps (`...,123456`, `...,999999`, `...,000000`).
- **Dependencies:** Timestamp parser/serializer precision limits, utmp binary/text conversion paths.
- **Integration role:** Regression test for precision behavior during dump/convert.
- **Risks:** Precision policy changes (rounding/truncation) or parser strictness shifts will alter expected lines.
- **Study notes:** Captures that conversion is not arbitrary-precision; microsecond-scale contract matters.

### `sources/base-system/util-linux/tests/expected/utmp/utmpdump-tobin`
- **Purpose:** Expected result for text→binary conversion test where binary diff should be clean.
- **Important symbols/config:** Contract string `no diff`.
- **Dependencies:** Deterministic serialization and byte-stable conversion logic.
- **Integration role:** Guards binary roundtrip fidelity for non-IPv6 fixture.
- **Risks:** Struct layout/version/endianness-sensitive changes can surface as diffs.
- **Study notes:** Minimal output file, but semantically strong: conversion must be lossless for covered fields.

### `sources/base-system/util-linux/tests/expected/utmp/utmpdump-tobin-ipv6`
- **Purpose:** IPv6 variant of text→binary no-diff expectation.
- **Important symbols/config:** Same `no diff` contract under IPv6 data.
- **Dependencies:** IPv6 address field encoding/decoding, binary serializer stability.
- **Integration role:** Ensures IPv6 path matches lossless behavior expectations.
- **Risks:** IPv6 struct handling regressions may pass IPv4 tests but fail here.
- **Study notes:** Useful sentinel when touching address-family-specific conversion code.

### `sources/base-system/util-linux/tests/expected/utmp/utmpdump-totxt`
- **Purpose:** Golden text dump for `utmpdump` binary→text conversion (non-IPv6 sample).
- **Important symbols/config:** Bracketed fields encode record type (`[7]`/`[8]`), PID, ID (`ts/*`), user, terminal, host, address, ISO-like timestamp with microseconds.
- **Dependencies:** Field extraction from utmp records, textual formatter width/padding rules, timestamp formatter.
- **Integration role:** Canonical expected textual layout for normal session open/close sequences.
- **Risks:** Even cosmetic spacing/padding changes break tests; field-order changes are high-impact.
- **Study notes:** `[7]` and `[8]` appear as login/logout pair types in this dataset; sequence/order is part of expected behavior.

### `sources/base-system/util-linux/tests/expected/utmp/utmpdump-totxt-ipv6`
- **Purpose:** Golden text dump for IPv6 binary→text conversion.
- **Important symbols/config:** Two records with IPv6 ID and full IPv6 address preserved in address field.
- **Dependencies:** IPv6 textual rendering path in `utmpdump`, timestamp formatting.
- **Integration role:** Confirms IPv6 address output shape in `totxt` mode.
- **Risks:** Address compression/normalization policy changes can cause snapshot drift.
- **Study notes:** Compact but critical for IPv6 correctness in text dump output.

