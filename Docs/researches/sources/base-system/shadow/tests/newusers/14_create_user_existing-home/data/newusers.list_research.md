# Research: sources/base-system/shadow/tests/newusers/14_create_user_existing-home/data/newusers.list

Source group: `group-006653-dd5aa33c0762`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/data/group`
- **Purpose:** Baseline `/etc/group` fixture for the `newusers` test case where user `foo` is created with an existing home directory.
- **Important symbols/config:** Includes many system groups plus `foo:x:1000:`; sets expected primary group state for UID/GID `1000`.
- **Dependencies:** Consumed with matching `passwd`, `shadow`, and `gshadow` fixtures; depends on test harness loading this as mock group DB.
- **Integration role:** Verifies `newusers` handles user creation when group already exists (or is pre-seeded) instead of creating conflicting group entries.
- **Risks:** Hardcoded numeric IDs and Debian-like group set can be brittle across environments if harness accidentally mixes host data.

## `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/data/gshadow`
- **Purpose:** Baseline `/etc/gshadow` fixture corresponding to the `group` file.
- **Important symbols/config:** `foo:*::` mirrors group `foo`; `*`/`x` password markers model locked or delegated group passwords.
- **Dependencies:** Must stay consistent with `group` entries (same group names); used by tooling paths that validate secure group DB updates.
- **Integration role:** Ensures group security metadata remains coherent when `newusers` processes account creation.
- **Risks:** Any mismatch vs `group` can cause false failures unrelated to the home-directory behavior being tested.

## `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/data/home_ls-a`
- **Purpose:** Expected `ls -a`-style directory listing fixture for `/tmp/test-newusers`.
- **Important symbols/config:** Only `.` and `..` entries shown; ownership `root:root`; mode hints include sticky-bit parent (`drwxrwxrwt` on `..` path context).
- **Dependencies:** Depends on test harness comparing filesystem state after `newusers` run.
- **Integration role:** Encodes “existing home directory” pre/post condition: directory exists but no per-user dotfiles are asserted.
- **Risks:** Output-format coupling (exact spacing/quoting/path rendering) can be fragile across `ls` implementations/locales.

## `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/data/newusers.list`
- **Purpose:** Input batch record for `newusers`.
- **Important symbols/config:**  
  `foo:fooPass:::User Foo - Gecos Field:/tmp/test-newusers:/bin/sh`
  - login `foo`
  - plaintext password input `fooPass`
  - empty UID/GID fields (auto/default behavior)
  - GECOS set
  - home set to pre-existing `/tmp/test-newusers`
  - shell `/bin/sh`
- **Dependencies:** Parsed by `newusers`; expected results reflected in `passwd` and `shadow` fixtures.
- **Integration role:** Core trigger for the scenario under test (create account pointing to already-existing home).
- **Risks:** Plaintext password in fixture is intentional but sensitive pattern; parser behavior around empty UID/GID fields is implementation-critical.

## `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/data/passwd`
- **Purpose:** Expected `/etc/passwd` state after processing `newusers.list`.
- **Important symbols/config:** Final line `foo:x:1000:1000:User Foo - Gecos Field:/tmp/test-newusers:/bin/sh` confirms account creation with expected identity/profile fields.
- **Dependencies:** Must align with `group` (GID 1000 -> group `foo`) and `shadow` (`foo` password aging/hash line).
- **Integration role:** Primary assertion target for account metadata creation while reusing existing home path.
- **Risks:** Static UID/GID expectations (`1000`) may fail if allocator behavior changes in test framework.

## `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/data/shadow`
- **Purpose:** Expected `/etc/shadow` state after `newusers` run.
- **Important symbols/config:**  
  `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` uses placeholders:
  - `@PASS_DES ...@` for expected hashed password expansion
  - `@TODAY@` for dynamic last-change date substitution
  - standard aging policy `0:99999:7`
- **Dependencies:** Requires harness macro substitution/normalization; linked to `passwd` user presence.
- **Integration role:** Validates password handling and aging fields for newly created user in this scenario.
- **Risks:** Time/hash placeholders are essential; if substitution logic drifts, tests can fail even with correct `newusers` behavior.

## Study Notes
- This group is a **fixture bundle** for one integration test: create `foo` with an **already existing home directory**.
- Cross-file consistency is the main correctness axis: `newusers.list` input must map exactly to `passwd` + `shadow`, and `group` + `gshadow` must remain aligned.
- Dynamic tokens in `shadow` indicate the harness expects deterministic comparison via macro expansion, not raw literal hash/date values.

