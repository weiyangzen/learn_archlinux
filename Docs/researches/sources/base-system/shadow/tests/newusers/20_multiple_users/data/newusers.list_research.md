# Research: sources/base-system/shadow/tests/newusers/20_multiple_users/data/newusers.list

Source group: `group-006677-83875f3be040`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/20_multiple_users/data/group`
- **Purpose:** Seed and expected group database fixture for `newusers` multi-user test; mixes standard system groups with many `foo*` groups to stress GID allocation and name-based lookups.
- **Important symbols/config:** `name:x:gid:members` format; explicit high/low GIDs (`3000` range, `59000+`, `61000`, `63000`, `65535`), existing `foo:x:65535:foo`, and pre-created per-user groups (`foo1`, `foo1a`, `foo2`, etc.).
- **Dependencies:** Paired with `gshadow`; must align with `passwd` primary GIDs and `newusers.list` requested/implicit groups.
- **Integration role:** Defines collision landscape for group creation/reuse when `newusers` processes many users with mixed explicit/implicit GID inputs.
- **Risks:** Any change in allocation policy or base IDs can invalidate expected mappings; `group`/`gshadow` drift can create false negatives.

## FILE: `sources/base-system/shadow/tests/newusers/20_multiple_users/data/gshadow`
- **Purpose:** Shadow-group counterpart fixture validating secure group metadata after batch user creation.
- **Important symbols/config:** `group:passwd:admins:members`; mostly `*` (locked), with `crontab`/`Debian-exim` using `x`; includes `foo1..foo15` entries.
- **Dependencies:** Must stay structurally consistent with `group`; parser behavior depends on presence/order and lock markers.
- **Integration role:** Confirms `newusers`/related tools maintain group shadow state while handling many account operations.
- **Risks:** Noticeable asymmetry (`group` has `foo`, `gshadow` does not) may be intentional test surface, but is also a potential maintenance trap if assumptions change.

## FILE: `sources/base-system/shadow/tests/newusers/20_multiple_users/data/newusers.list`
- **Purpose:** Input script for `newusers` batch creation covering numeric IDs, omitted fields, and name-referenced IDs.
- **Important symbols/config:** `login:password:uid:gid:gecos:home:shell`; examples include:
  - UID by name (`foo1a` uses `uid=foo1`),
  - GID by name (`foo1b` uses `gid=foo1a`),
  - explicit high UIDs (`61000`, `62000`, `59000`),
  - blank UID/GID for auto-allocation.
- **Dependencies:** Interpreted against preexisting `passwd/group` state and ID policy defaults; output validated via expected `passwd/shadow/group/gshadow`.
- **Integration role:** Core driver for this test case; each line targets a different allocation/resolution path in `newusers`.
- **Risks:** Highly sensitive to parser semantics for symbolic UID/GID fields and auto-allocation order.

## FILE: `sources/base-system/shadow/tests/newusers/20_multiple_users/data/passwd`
- **Purpose:** Expected post-run passwd database snapshot.
- **Important symbols/config:** `name:x:uid:gid:gecos:home:shell`; shows final UID/GID outcomes for `foo1..foo15`, including reused/derived IDs (`foo1a uid=1000`, `foo1b gid=1001`) and auto-assigned IDs interleaved with explicit ones.
- **Dependencies:** Must reconcile with `group` primary group IDs and `newusers.list` directives.
- **Integration role:** Primary correctness oracle for identity allocation behavior after batch processing.
- **Risks:** Brittle to allocator changes (next-free strategy, reserved ranges, ordering). Small upstream default changes can break many lines.

## FILE: `sources/base-system/shadow/tests/newusers/20_multiple_users/data/shadow`
- **Purpose:** Expected post-run shadow password database snapshot.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:flag`; uses macros `@PASS_DES ...@` and `@TODAY@` for deterministic test substitution; legacy/static entries for system users and existing `foo`.
- **Dependencies:** Requires test harness macro expansion and crypt backend compatibility (DES-style expectation).
- **Integration role:** Verifies password hashing + date stamping for all newly created users in one batch operation.
- **Risks:** Crypt algorithm/default changes or macro preprocessing issues can cause broad failures; date handling is especially fragile without controlled substitution.

**Study notes**
- This fixture set is a coordinated state-transition test: `newusers.list` is the action, while `passwd/group/shadow/gshadow` are the expected converged system databases.
- The main learning value is in edge-case coverage: symbolic ID references, sparse/large numeric IDs, and auto-allocation under pre-populated namespace pressure.

