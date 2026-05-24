# Research: sources/base-system/polkit/test/polkit/polkitunixnetgrouptest.c

Source group: `group-004356-c87bc4790539`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/polkit/test/polkit/meson.build`
- **Purpose:** Defines and registers core `polkit` unit-test executables for identity/user/group/netgroup behavior.
- **Important symbols/configuration:** `test_units` list drives target creation; `c_flags` adds `_POLKIT_COMPILATION` and `_POLKIT_BACKEND_COMPILATION`; each test is built from `<name>.c` and linked with `libpolkit_gobject_dep`; tests run with `env: test_env` and `is_parallel: false`.
- **Dependencies:** Meson test API, `libpolkit_gobject_dep`, and externally defined `test_env`.
- **Integration role:** Central glue that turns C test sources into runnable test suite entries; serial execution suggests shared global state or fixture sensitivity.
- **Risks:** Serial-only execution slows CI; correctness depends on `test_env` being configured (likely for deterministic NSS/user/group fixtures).
- **Study notes:** Check where `test_env` and `libpolkit_gobject_dep` are defined to understand fixture isolation and link surface.

### `sources/base-system/polkit/test/polkit/polkitidentitytest.c`
- **Purpose:** Validates `PolkitIdentity` round-trips (string and `GVariant`), equality, and hash behavior across user/group/netgroup identities.
- **Important symbols/configuration:** `ComparisonTestData`; `test_string`, `test_gvariant`, `test_comparison`; `comparison_test_data[]`; conditional coverage under `#ifdef HAVE_SETNETGRENT`; dynamic test registration via `g_test_add_data_func`.
- **Dependencies:** GLib test framework, `polkit/polkit.h`, `polkit/polkitprivate.h`, `GVariant`.
- **Integration role:** Exercises identity serialization/deserialization contracts used by policy decision paths and IPC-style variant transport.
- **Risks:** Test asserts different hashes for unequal identities (`hash_a != hash_b`), which is stronger than typical hash-contract requirements and can become brittle if collisions are allowed. Netgroup coverage is platform/feature-gated.
- **Study notes:** Inclusion of `polkitprivate.h` plus compilation flags indicates this test may touch internal build context, not just public API guarantees.

### `sources/base-system/polkit/test/polkit/polkitunixgrouptest.c`
- **Purpose:** Sanity tests for `PolkitUnixGroup` constructor, name lookup constructor, getter, and setter.
- **Important symbols/configuration:** `test_new`, `test_new_for_name`, `test_set_gid`; expects `root` group maps to GID `0`.
- **Dependencies:** GLib test framework and `polkit` Unix group API; runtime group-name resolution path.
- **Integration role:** Confirms core Unix group identity object behavior that higher-level identity parsing/comparison depends on.
- **Risks:** Hard dependency on fixture/system mapping of `"root" -> 0`; no negative/error-path assertions for unknown names.
- **Study notes:** If failures occur outside controlled harness, verify NSS/group database setup in test environment first.

### `sources/base-system/polkit/test/polkit/polkitunixnetgrouptest.c`
- **Purpose:** Tests `PolkitUnixNetgroup` creation and name mutation semantics.
- **Important symbols/configuration:** `test_new`, `test_set_name`; `#ifdef HAVE_SETNETGRENT` gates test registration; `memcpy` mutation check verifies internal string copy behavior.
- **Dependencies:** GLib test framework, `polkit` netgroup API, `<string.h>`.
- **Integration role:** Protects netgroup identity handling, especially ownership/lifetime semantics of assigned name strings.
- **Risks:** Coverage entirely disabled when `HAVE_SETNETGRENT` is absent; no invalid-input tests (NULL/empty/unusual names).
- **Study notes:** The buffer-mutation check is valuable: it confirms setter does not alias caller memory.

### `sources/base-system/polkit/test/polkit/polkitunixusertest.c`
- **Purpose:** Verifies `PolkitUnixUser` creation by UID, creation by username, UID getter, and UID mutation.
- **Important symbols/configuration:** `user_entries[]` fixture (`root:0`, `john:500`, `jane:501`); `test_new`, `test_new_for_name`, `test_set_uid`.
- **Dependencies:** GLib test framework and `polkit` Unix user API; runtime username-to-UID lookup path.
- **Integration role:** Basic correctness checks for Unix user identity objects feeding into broader `PolkitIdentity` logic.
- **Risks:** Assumes deterministic fixture users and fixed UIDs for `john`/`jane`; can fail on real host NSS without test harness overrides.
- **Study notes:** The fixed synthetic users imply external passwd fixture injection (likely via `test_env`); confirm that when triaging portability issues.

