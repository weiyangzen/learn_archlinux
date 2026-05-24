# Research: sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/data/gshadow

Source group: `group-006997-c94d81a114fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/data/group`
- **Purpose:** Static `/etc/group` fixture for a Shadow test case around `useradd` subid gap-filling behavior.
- **Important symbols/config:** Standard `name:x:GID:members` entries; key test anchor is `foo:x:1000:` plus many low/system GIDs and `nogroup:65534`.
- **Dependencies:** Must stay consistent with matching accounts in `passwd` and secure group state in `gshadow`.
- **Integration role:** Provides the group database baseline that `useradd`/NSS-style parsers consume during the test.
- **Risks:** Any mismatch with `gshadow` or `passwd` can fail for reasons unrelated to subid allocation; distro-like seeded IDs can hide assumptions in test logic.
- **Study notes:** Focus on how group existence for `foo` influences `useradd` code paths before subuid/subgid allocation checks.

### `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/data/gshadow`
- **Purpose:** Secure-group companion fixture for `group`.
- **Important symbols/config:** `foo:!::` (locked group password), mostly `*` placeholders, and some `x` entries (`crontab`, `Debian-exim`) to mirror realistic variance.
- **Dependencies:** One-to-one name alignment with `group` is expected by shadow utilities.
- **Integration role:** Ensures group database validation passes so the test can isolate subid behavior.
- **Risks:** Inconsistent password markers (`*`, `!`, `x`) may trigger parser/validation differences across builds if code is strict.
- **Study notes:** Confirm whether test harness validates semantic parity or only entry presence/order.

### `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/data/passwd`
- **Purpose:** `/etc/passwd` fixture defining existing users before/after the test operation.
- **Important symbols/config:** `foo:x:1000:1000::/tmp/foo:/bin/foobar` is the key non-system account; includes standard system users and `nobody:65534`.
- **Dependencies:** Must align with `shadow` for password-aging fields and with `group` for primary GIDs.
- **Integration role:** Establishes account namespace and UID/GID occupancy while subuid/subgid allocation is exercised.
- **Risks:** Nonstandard shell (`/bin/foobar`) and mixed account styles may affect unrelated validation in stricter environments.
- **Study notes:** Track whether `foo` preexists in fixture or is expected test output state, since that changes interpretation of allocator behavior.

### `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/data/shadow`
- **Purpose:** `/etc/shadow` fixture paired with `passwd`.
- **Important symbols/config:** `foo:!:@TODAY@:0:99999:7:12:13849:` uses `@TODAY@` token for deterministic date substitution in test harness.
- **Dependencies:** Entry names must match `passwd`; test runner likely expands `@TODAY@` at runtime.
- **Integration role:** Supplies password/aging metadata so user state is internally consistent while validating subid assignment behavior.
- **Risks:** If `@TODAY@` replacement is skipped, parser failures or false negatives occur; locked-password markers (`!`, `*`) may affect branch coverage.
- **Study notes:** Verify where token substitution happens and whether date-sensitive assertions rely on exact aging fields.

### `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/data/subgid`
- **Purpose:** Subordinate GID allocation fixture (`/etc/subgid`) for gap-start test scenario.
- **Important symbols/config:** `root:110000:10000` and `foo:100000:10000`; ranges are contiguous with `foo` occupying the lower block.
- **Dependencies:** Consumed by shadow subid allocation logic (`useradd`/libsubid paths).
- **Integration role:** Encodes expected “fill at start of available region” outcome/signature for subordinate GID assignment.
- **Risks:** Assumes fixed block size `10000`; allocator policy changes (size/min/start) can invalidate fixture expectations.
- **Study notes:** Compare with test config defaults (`SUB_GID_MIN`, count) to confirm why `100000` is chosen.

### `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/data/subuid`
- **Purpose:** Subordinate UID allocation fixture (`/etc/subuid`) mirroring `subgid`.
- **Important symbols/config:** `root:110000:10000` and `foo:100000:10000`.
- **Dependencies:** Parsed by same subid allocator family as `subgid`.
- **Integration role:** Verifies subordinate UID gap-filling behavior is consistent with subordinate GID behavior.
- **Risks:** Silent drift if allocator settings diverge between UID and GID paths; ordering-sensitive tests can break if output sorting changes.
- **Study notes:** Check whether assertions require exact line order or only range presence/non-overlap.

