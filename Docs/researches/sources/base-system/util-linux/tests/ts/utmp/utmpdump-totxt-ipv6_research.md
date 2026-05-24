# Research: sources/base-system/util-linux/tests/ts/utmp/utmpdump-totxt-ipv6

Source group: `group-009503-0d728b4cefe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/last`
- Purpose: Functional test for `last` against a synthetic `wtmp` dataset, covering DNS/no-DNS output modes and multiple time-format/filter flags.
- Important symbols/config: Uses `TS_CMD_LAST`, `TS_CMD_UTMPDUMP`, `SIZEOF_UTMP`, `BYTE_ORDER`, `TS_OUTPUT`; forces `LANG=C` and `TZ=GMT` for stable output.
- Dependencies/integration: Sources harness `functions.sh` and local `utmp_functions.sh`; builds `WTMP_FILE` either via symlinked endian fixture (`wtmp-a.*`) or `utmpdump -r txt-a`.
- Risks/study notes: DNS subtest is conditional (`ts_resolve_host`), so coverage varies by network/DNS availability; deprecated `last` builds are skipped by version-string heuristic.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/last-ipv6`
- Purpose: IPv6-focused `last` test for reverse-DNS and IP display formatting.
- Important symbols/config: Same harness pattern as `last`; key flags under test are `-d`, `-w`, `-a`, `-i`.
- Dependencies/integration: Uses `txt-ipv6` or `wtmp-ipv6.$BYTE_ORDER` to generate/read test `wtmp`.
- Risks/study notes: Also network-dependent for DNS subtest; narrow fixture (2 records) means strong formatting check but limited behavioral breadth.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/subsec`
- Purpose: Text fixture for subsecond timestamp conversion behavior in `utmpdump`.
- Important symbols/config: Contains microsecond values (`123456`, `999999`) and a 9-digit fractional case (`123456789`).
- Dependencies/integration: Consumed by `utmpdump-subsecond`.
- Risks/study notes: Intentionally probes precision loss; last digit trimming is expected by test comment.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/txt-a`
- Purpose: Canonical “new/ISO-like” utmpdump text fixture with mixed record types.
- Important symbols/config: Includes many utmp entry types (`user_process`, `dead_process`, `shutdown`, `reboot`, etc.), IPv4 entries, historical and boundary-like timestamps (1991, 1970, 2038).
- Dependencies/integration: Used by `last`, `utmpdump-circle`, and as source for binary round-trips.
- Risks/study notes: Broad semantic coverage; useful map for expected rendering/filter behavior in `last`.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/txt-a-old`
- Purpose: Legacy timestamp-format version of `txt-a` for backward-compat conversion tests.
- Important symbols/config: Human-readable date strings (`Wed Aug ... GMT`) and one blank-time record for long session case.
- Dependencies/integration: Input to `utmpdump-circle` (`old -> bin -> new text` path).
- Risks/study notes: Ensures parser compatibility with pre-ISO format; blank timestamp line is an edge-case parser check.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/txt-b`
- Purpose: Session lifecycle fixture with login/logout pairs for one user across pseudo-terminals.
- Important symbols/config: Alternates type `7` and `8` records with matching IDs/PIDs to model session start/end.
- Dependencies/integration: Used by `utmpdump-tobin`, `utmpdump-circle`, and expected `wtmp-b.*` binary fixtures.
- Risks/study notes: Good for duration/pairing logic validation; sparse host/IP variance (mostly `0.0.0.0`).

## FILE: `sources/base-system/util-linux/tests/ts/utmp/txt-b-old`
- Purpose: Legacy-date-format counterpart of `txt-b`.
- Important symbols/config: Same record sequence as `txt-b`, old textual time format.
- Dependencies/integration: Used by `utmpdump-circle`.
- Risks/study notes: Verifies no semantic drift when upgrading timestamp format representation.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/txt-ipv6`
- Purpose: Minimal new-format IPv6 fixture.
- Important symbols/config: Two records with IPv6 address `2001:503:ba3e::2:30`, types 7/8.
- Dependencies/integration: Source for `last-ipv6`, `utmpdump-tobin-ipv6`, and conversion circle checks.
- Risks/study notes: Focused on address formatting and binary conversion for IPv6 fields.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/txt-ipv6-old`
- Purpose: Legacy-date-format variant of `txt-ipv6`.
- Important symbols/config: Same IPv6 records, old textual timestamps.
- Dependencies/integration: Used in `utmpdump-circle`.
- Risks/study notes: Backward-compat path for IPv6-specific records.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/utmp_functions.sh`
- Purpose: Shared helpers to validate tool availability and detect platform utmp characteristics.
- Important symbols/config: Defines `utmp_struct_size()` via `utmpdump -r | wc -c`; exports `BYTE_ORDER` and `SIZEOF_UTMP`.
- Dependencies/integration: Requires `TS_CMD_UTMPDUMP`, `TS_HELPER_SYSINFO`; sourced by most utmp test scripts.
- Risks/study notes: Struct-size detection is whitespace/format sensitive (comment acknowledges fragility); many tests gate on `SIZEOF_UTMP == 384`.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/utmpdump-circle`
- Purpose: Round-trip regression test across old/new text formats and binary form.
- Important symbols/config: Pipeline: `old text -> bin1 -> new text -> bin2`; validates with `diff -u` (text) and `diff -q` (binary).
- Dependencies/integration: Uses fixtures `txt-a|b|ipv6` and `*-old`; depends on stable `TZ=Asia/Tokyo` and `LANG=C`.
- Risks/study notes: Detects lossy conversions; failure output is summarized as “circle failed for <f>”.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/utmpdump-subsecond`
- Purpose: Checks subsecond precision handling when converting text to binary and back.
- Important symbols/config: Emits expectation note: “last 9 is expected to disappear in conversion”.
- Dependencies/integration: Uses `subsec` fixture and `TS_CMD_UTMPDUMP`.
- Risks/study notes: Confirms intentional precision truncation behavior; protects against unexpected changes in fractional-second policy.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/utmpdump-tobin`
- Purpose: Validates deterministic text-to-binary conversion for non-IPv6 fixture.
- Important symbols/config: Runs only when `SIZEOF_UTMP == 384`; compares generated file against `wtmp-b.$BYTE_ORDER`.
- Dependencies/integration: Uses `utmp_functions.sh` for byte order and struct size.
- Risks/study notes: Architecture-gated; skips on non-384 utmp layouts, reducing cross-platform coverage.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/utmpdump-tobin-ipv6`
- Purpose: IPv6 analog of `utmpdump-tobin`.
- Important symbols/config: Same `SIZEOF_UTMP == 384` gate; compares to `wtmp-ipv6.$BYTE_ORDER`.
- Dependencies/integration: Depends on `txt-ipv6` plus endian-specific binary fixture.
- Risks/study notes: Confirms IPv6 binary field serialization correctness on supported layouts only.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/utmpdump-totxt`
- Purpose: Validates binary-to-text dump for `wtmp-b` fixture.
- Important symbols/config: Gated on `SIZEOF_UTMP == 384`; writes raw `utmpdump` output to `TS_OUTPUT`.
- Dependencies/integration: Uses `wtmp-b.$BYTE_ORDER`, `utmp_functions.sh`.
- Risks/study notes: Primarily golden-output comparison by test harness; timezone/lang fixed to stabilize textual dates.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/utmpdump-totxt-ipv6`
- Purpose: IPv6 binary-to-text conversion test.
- Important symbols/config: Same architecture gate and locale/timezone normalization.
- Dependencies/integration: Uses `wtmp-ipv6.$BYTE_ORDER`.
- Risks/study notes: Small fixture limits scenario variety but isolates IPv6 parsing/formatting path.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/wtmp-a.BE`
- Purpose: Big-endian prebuilt binary `wtmp` fixture corresponding to `txt-a`.
- Important symbols/config: Encodes mixed record types, IPv4, reboot/shutdown cycles, and long-duration edge records.
- Dependencies/integration: Used directly when `SIZEOF_UTMP == 384` and `BYTE_ORDER=BE` by `last` and conversion tests.
- Risks/study notes: Binary golden file is opaque and hard to audit manually; drift requires regeneration from authoritative text fixture.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/wtmp-a.LE`
- Purpose: Little-endian counterpart of `wtmp-a.BE`.
- Important symbols/config: Same logical records as `txt-a`, serialized for LE hosts.
- Dependencies/integration: Selected when `BYTE_ORDER=LE` for direct binary-path testing.
- Risks/study notes: Same maintenance risk as other binary fixtures; correctness implicitly tied to `txt-a` alignment.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/wtmp-b.BE`
- Purpose: Big-endian binary fixture for session-oriented dataset `txt-b`.
- Important symbols/config: Encodes login/logout transitions for `kerolasa` across `pts/*`.
- Dependencies/integration: Golden output for `utmpdump-tobin` and source for `utmpdump-totxt` on BE systems.
- Risks/study notes: Useful for strict serializer regression detection; limited to one user/session pattern.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/wtmp-b.LE`
- Purpose: Little-endian binary fixture matching `txt-b`.
- Important symbols/config: LE serialization of same session lifecycle records.
- Dependencies/integration: Used by tobin/totxt tests when host byte order is LE.
- Risks/study notes: Fixture parity with `txt-b` is critical; any manual corruption is difficult to spot without round-trip checks.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/wtmp-ipv6.BE`
- Purpose: Big-endian binary IPv6 fixture corresponding to `txt-ipv6`.
- Important symbols/config: Contains two IPv6 records (types 7/8) and encoded address fields.
- Dependencies/integration: Used in IPv6 tobin/totxt tests and `last-ipv6` binary shortcut path.
- Risks/study notes: Minimal dataset gives precise signal for IPv6 serialization but little resilience testing.

## FILE: `sources/base-system/util-linux/tests/ts/utmp/wtmp-ipv6.LE`
- Purpose: Little-endian binary IPv6 fixture matching `txt-ipv6`.
- Important symbols/config: LE encoding of identical IPv6 records.
- Dependencies/integration: Used for LE hosts in IPv6 conversion tests.
- Risks/study notes: Same opacity/maintenance concerns as other binary goldens; should be validated via round-trip script behavior.

