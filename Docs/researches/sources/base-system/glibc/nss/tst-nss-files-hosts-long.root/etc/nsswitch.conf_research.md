# Research: sources/base-system/glibc/nss/tst-nss-files-hosts-long.root/etc/nsswitch.conf

Source group: `group-002501-5d25c53a8b6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/nss/tst-nss-files-hosts-long.root/etc/host.conf`

### Purpose
Provides resolver behavior settings for this test root, specifically enabling multi-address behavior.

### Important symbols/configuration
- `multi on`: tells resolver logic to return multiple addresses for a host name when available (legacy `host.conf` knob).

### Dependencies
- Consumed by glibc resolver/NSS-related host lookup paths that still consult `host.conf`.
- Works together with `hosts` and `nsswitch.conf` in this fixture tree.

### Integration role
- Part of an isolated `/etc` test environment under `tst-nss-files-hosts-long.root`.
- Ensures lookup behavior is deterministic while testing parsing of long `hosts` lines.

### Risks
- `host.conf` options are legacy and can vary in relevance across lookup code paths; behavior may differ if test harness bypasses resolver pieces that read this file.

### Study notes
- Verify in glibc test driver how this root is injected (e.g., chroot/test-container/env override) to confirm `multi on` is actually active during assertions.

---

## FILE: `sources/base-system/glibc/nss/tst-nss-files-hosts-long.root/etc/hosts`

### Purpose
Test data file for `files`-based host lookup, combining valid short entries with a deliberately oversized hostname line to stress parser robustness.

### Important symbols/configuration
- Valid baseline records:
  - `192.168.1.1 test4.example.com test4`
  - `::2 test6.example.com test6`
- Stress record:
  - `192.168.2.2 <very long hostname ending in .ru>`
- Very long comment line beginning with `#...` to test comment-handling on long input.

### Dependencies
- Parsed by NSS `files` backend for `hosts` database.
- Resolution policy constrained by `nsswitch.conf` (`hosts: files`), so this file is the sole host source in this fixture.

### Integration role
- Core input for a regression/robustness test (`tst-nss-files-hosts-long`) targeting long-line handling and potential parser failure modes.
- Includes both IPv4 and IPv6 valid entries so test can confirm normal behavior still works.

### Risks
- Long token/line may trigger truncation, buffer-boundary bugs, or incorrect fallback behavior.
- Parser could mis-handle transition from oversized data to subsequent lines/comments.
- If line-length limits differ by platform/build flags, expected behavior may be fragile.

### Study notes
- Check expected outcomes in the corresponding test source: whether long entry should be ignored, fail lookup cleanly, or still parse.
- Confirm whether test validates both positive lookups (`test4`, `test6`) and non-regression after encountering oversized input.

---

## FILE: `sources/base-system/glibc/nss/tst-nss-files-hosts-long.root/etc/nsswitch.conf`

### Purpose
Pins host lookup to the local `files` NSS module for this test fixture.

### Important symbols/configuration
- `hosts: files`: disables DNS/other NSS host sources for deterministic parsing tests.

### Dependencies
- Relies on NSS `libnss_files` implementation and the fixture `etc/hosts` contents.

### Integration role
- Ensures test exercises only `files` backend behavior (critical for isolating long-line parser behavior in `hosts`).

### Risks
- If test harness/environment does not correctly redirect NSS config to this fixture, system/global `nsswitch.conf` could alter behavior and invalidate results.

### Study notes
- Confirm redirection mechanism for NSS config in this specific glibc test setup to ensure no external name service sources are consulted.

