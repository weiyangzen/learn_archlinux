# Research: sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test3.sudo.out.ok

Source group: `group-008252-7c9013a9387c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/store_json_test.c`
- **Purpose:** Regression driver that reads eventlog JSON fixtures, parses into `struct eventlog`, re-serializes via `eventlog_store_json()`, and compares against expected canonical JSON text.
- **Important symbols/config:** `usage()`, `compare()`, `main()`, `struct json_container`, `eventlog_json_read()`, `eventlog_json_parse()`, `eventlog_store_json()`. `-c` prints generated JSON; `-v` accepted but ignored.
- **Dependencies:** stdio/stdlib/string, `getdelim`, sudo libs (`sudo_eventlog`, `sudo_util`, `sudo_fatal`), JSON parser glue (`parse_json.h`).
- **Integration role:** Verifies JSON round-trip normalization for eventlog storage code in `lib/eventlog`, including field selection/order and formatting.
- **Risks:** Comparison is line/prefix based with brace/newline normalization; may miss some structural mismatches if textual layout assumptions change. Expected `.out.ok` fallback to input file can hide missing golden outputs.
- **Study notes:** Output intentionally excludes many input fields (e.g., UUID/timestamps/peeraddr/iolog metadata), so this test encodes the “store” schema, not full parse fidelity.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/store_sudo_test.c`
- **Purpose:** Regression driver for sudo-style logline formatting (`eventlog_store_sudo`) from JSON fixtures; validates both accept and exit records.
- **Important symbols/config:** `compare()` expects exactly 2 lines (accept + exit). Uses `sudo_lbuf` as output buffer. Generates `.sudo.out.ok` path from `.json.in`.
- **Dependencies:** sudo eventlog APIs, `sudo_lbuf`, stdio/string/path handling.
- **Integration role:** Confirms mapping from parsed eventlog struct to legacy sudo log format, including `HOST/TTY/CWD/USER/TSID/ENV/COMMAND/EXIT/SIGNAL`.
- **Risks:** `getopt(argc, argv, "v")` omits `c` though switch handles `'c'`; current `-c` is effectively unavailable (likely bug). Strict filename suffix requirement (`.json.in`) is brittle but intentional for fixture discipline.
- **Study notes:** Compares generated output against golden text, so field ordering and separators are part of the contract.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test1.json.in`
- **Purpose:** Input fixture with rich metadata plus `runenv_override`, non-zero `exit_value`, and newline-containing argv element (`"aliases\n"`).
- **Important symbols/config:** `iolog_file=00/03/FI`, `ttyname=/dev/ttypb`, `source=/etc/sudoers:89:24`, override env vars, `exit_value=1`.
- **Dependencies:** Consumed by both regression binaries.
- **Integration role:** Exercises TSID derivation from iolog path/file and ENV override emission in sudo format.
- **Risks:** Embedded newline in argv is edge-sensitive; escaping/serialization differences could regress silently without this case.
- **Study notes:** Includes fields expected to be dropped in canonical JSON output, useful to detect intentional filtering behavior.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test1.json.out.ok`
- **Purpose:** Golden canonical JSON output for `test1`.
- **Important symbols/config:** Keeps core execution identity fields and `runargv/runenv`; drops server/submit times, UUID, peeraddr, iolog fields, `exit_value`, overrides.
- **Dependencies:** Matched by `store_json_test.c` textual comparator.
- **Integration role:** Defines normalized JSON schema produced by `eventlog_store_json()`.
- **Risks:** Any harmless formatting/order change will fail test due to text comparison.
- **Study notes:** Field order here documents serializer’s deterministic ordering contract.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test1.sudo.out.ok`
- **Purpose:** Golden sudo loglines for `test1` accept/exit records.
- **Important symbols/config:** Includes `TSID=0003FI`, `ENV=KRB5CCNAME=bogus LD_LIBRARY_PATH=/opt/sudo/libexec`, command text with `#012`, and `EXIT=1`.
- **Dependencies:** Matched by `store_sudo_test.c`.
- **Integration role:** Verifies env override rendering and non-zero exit propagation.
- **Risks:** Encoded `#012` behavior is format-specific and easy to break if escaping logic changes.
- **Study notes:** Demonstrates accept line and exit line differ only by terminal status suffix.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test2.json.in`
- **Purpose:** Input fixture with LDAP-like source (`sudoRole %wheel`), single env override, and no explicit `exit_value`.
- **Important symbols/config:** `iolog_file=00/03/5Q`, `ttyname=/dev/ttyp0`, `runargv=["id"]`.
- **Dependencies:** Parsed by both test programs.
- **Integration role:** Covers default exit handling path and alternate source format.
- **Risks:** Absence of `exit_value` relies on defaulting logic; regressions could produce wrong exit status in sudo line.
- **Study notes:** Useful contrast against test1 for minimal command shape.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test2.json.out.ok`
- **Purpose:** Golden canonical JSON for `test2`.
- **Important symbols/config:** Retains core command context; excludes timing/network/iolog/override metadata.
- **Dependencies:** `store_json_test.c` comparison target.
- **Integration role:** Confirms normalized output remains stable across differing source formats.
- **Risks:** Text-based strictness couples test to serializer order/indent details.
- **Study notes:** Confirms source strings are preserved verbatim (`sudoRole %wheel`).

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test2.sudo.out.ok`
- **Purpose:** Golden sudo-format output for `test2`.
- **Important symbols/config:** `TSID=00035Q`, `ENV=KRB5CCNAME=bogus`, exit line contains `EXIT=0`.
- **Dependencies:** `store_sudo_test.c` expected output.
- **Integration role:** Validates implicit zero-exit default when missing from input JSON.
- **Risks:** If default-exit semantics change, this test will fail (intentionally).
- **Study notes:** Shows formatting without escaped newline marker in command.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test3.json.in`
- **Purpose:** Input fixture for signal-terminated command with core dump flag and explicit non-zero exit.
- **Important symbols/config:** `signal="QUIT"`, `dumped_core=true`, `exit_value=131`, `iolog_file=00/00/5H`, `ttyname=/dev/pts/1`.
- **Dependencies:** Both test runners.
- **Integration role:** Exercises signal reporting path in sudo-format emission.
- **Risks:** Interaction between signal/exit/core fields may be platform- or policy-sensitive; only some are expected downstream.
- **Study notes:** Different submit/server times also confirm those fields are ignored in canonical stored JSON.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test3.json.out.ok`
- **Purpose:** Golden canonical JSON for `test3`.
- **Important symbols/config:** Same reduced field set as other `.json.out.ok`; excludes signal/exit/core metadata.
- **Dependencies:** `store_json_test.c`.
- **Integration role:** Confirms JSON storage path remains focused on command/session context, not termination details.
- **Risks:** Could mask regressions if policy later requires termination metadata in JSON store output.
- **Study notes:** Helps distinguish behavior differences between JSON-store and sudo-line-store targets.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test3.sudo.out.ok`
- **Purpose:** Golden sudo-format loglines for signal case.
- **Important symbols/config:** Accept line normal; exit line appends `SIGNAL=QUIT ; EXIT=131`.
- **Dependencies:** `store_sudo_test.c`.
- **Integration role:** Validates terminal status formatting for signal-driven failure.
- **Risks:** Omits explicit core-dump marker; if implementation adds/removes that token, expectation must be revisited.
- **Study notes:** Demonstrates ordering of `SIGNAL` before `EXIT` in expected output.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test4.json.in`
- **Purpose:** Input fixture where override-like env (`KRB5CCNAME=bogus`) is inside `runenv` (not `runenv_override`), and no exit/signal fields.
- **Important symbols/config:** `iolog_file=00/03/FG`, command `vi aliases`, tty `/dev/ttypb`.
- **Dependencies:** Parsed by both test binaries.
- **Integration role:** Separates behavior of direct environment vs override environment handling.
- **Risks:** If env classification logic changes, sudo output may incorrectly include/exclude `ENV=...`.
- **Study notes:** Paired with test1 to contrast override extraction behavior.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test4.json.out.ok`
- **Purpose:** Golden canonical JSON for `test4`.
- **Important symbols/config:** Preserves `KRB5CCNAME=bogus` in `runenv` list.
- **Dependencies:** Used by JSON store regression.
- **Integration role:** Confirms canonical JSON keeps complete run environment without override partitioning.
- **Risks:** Order/content sensitivity in text compare.
- **Study notes:** Reinforces that JSON canonical output is effectively a filtered projection, not transformed env semantics.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/eventlog_store/test4.sudo.out.ok`
- **Purpose:** Golden sudo-format output for `test4`.
- **Important symbols/config:** No `ENV=` token, `TSID=0003FG`, exit defaults to `EXIT=0`.
- **Dependencies:** `store_sudo_test.c`.
- **Integration role:** Validates that only `runenv_override` contributes to `ENV=` in sudo line format.
- **Risks:** Behavior may surprise maintainers expecting all extra env vars to be surfaced.
- **Study notes:** Key negative case complementing test1/test2 ENV-positive cases.

