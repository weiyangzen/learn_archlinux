# Research: sources/base-system/glibc/nss/tst-initgroups1.root/etc/nsswitch.conf

Source group: `group-002493-63a80b3df2fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/nss/tst-initgroups1.root/etc/group`

**Purpose**
- Defines synthetic group database entries for `glibc` NSS test root (`tst-initgroups1`) to exercise `initgroups` behavior.

**Important symbols / configuration**
- Group records:
  - `abc:x:10:`
  - `def:x:20:`
  - `ghi:x:30:dj`
  - `jkl:x:40:`
  - `m:x:50:not,dj`
  - `n:x:51:dj,not`
  - `np:x:60:djx`
- Key test identities:
  - User `dj` appears in supplemental-member lists for GIDs `30`, `50`, `51`.
  - Primary group candidate from `passwd` is GID `20` (`def`) even though `def` has no member list.
  - Near-match names (`djx`) and other users (`not`) probe exact-match and parsing correctness.

**Dependencies**
- Consumed via NSS `files` backend per `nsswitch.conf`.
- Correlates with `passwd` entry for `dj` (UID 84, primary GID 20).

**Integration role**
- Acts as fixture data for validating computed group set for `dj`: primary group inclusion + supplemental groups from explicit membership lists.

**Risks**
- Fragile assumptions if parser behavior changes around empty member lists, ordering, or duplicate-like usernames.
- Whitespace/format sensitivity in colon/comma-separated fields can alter test outcomes.

**Study notes**
- Compare expected `initgroups("dj", 20)` output against memberships in GIDs 30/50/51 and exact-name exclusion of `djx`.
- Check whether test asserts ordering vs set semantics.

---

### FILE: `sources/base-system/glibc/nss/tst-initgroups1.root/etc/nsswitch.conf`

**Purpose**
- Pins NSS group resolution to local files for deterministic test behavior.

**Important symbols / configuration**
- `group : files`
  - Only `files` source is used for `group` lookups.
  - No `ldap`, `nis`, `sss`, etc., preventing environment-dependent variance.

**Dependencies**
- Directly drives how `/etc/group` is consulted in this test root.

**Integration role**
- Ensures `tst-initgroups1` validates libc logic against controlled fixture data, not host/system NSS configuration.

**Risks**
- Minor formatting oddity (`group : files` with spaces) relies on parser tolerance; generally valid but worth consistency checks.
- If test harness accidentally uses host `nsswitch.conf`, determinism is lost.

**Study notes**
- Confirm chroot/test-root isolation is strict so this file is actually active during execution.

---

### FILE: `sources/base-system/glibc/nss/tst-initgroups1.root/etc/passwd`

**Purpose**
- Provides the target user account fixture for initgroups testing.

**Important symbols / configuration**
- `dj:x:84:20:DJ:/:/bin/sh`
  - Username: `dj`
  - UID: `84`
  - Primary GID: `20` (maps to `def` in `group`)
  - Shell/home fields are placeholders for account completeness.

**Dependencies**
- Must align with `/etc/group`:
  - Primary group `20` exists (`def`).
  - Supplemental memberships inferred from group member lists where `dj` appears.

**Integration role**
- Entry point identity used by NSS/initgroups lookup path in this test scenario.

**Risks**
- Any mismatch between primary GID and group DB can cause ambiguous failures (fixture error vs libc behavior).
- Non-essential fields (`/`, `/bin/sh`) are unlikely to matter, but malformed passwd format would break parsing.

**Study notes**
- Useful to verify whether test expects primary group inclusion even when user is absent from that group’s member list (typical POSIX behavior).

