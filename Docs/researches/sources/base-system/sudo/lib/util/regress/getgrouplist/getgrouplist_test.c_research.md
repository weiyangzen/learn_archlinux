# Research: sources/base-system/sudo/lib/util/regress/getgrouplist/getgrouplist_test.c

Source group: `group-008286-90f55f6310b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/util/regress/getgrouplist/getgids.c`
- **Purpose**: Small utility-style regression helper that mimics `id -G` by resolving a user and printing all group IDs returned by `sudo_getgrouplist2()`.
- **Important symbols / config**
  - `main(...)`: parses `-v` (ignored), optional `[user]`.
  - `sudo_getgrouplist2(username, basegid, &groups, &ngroups)`: core API under test.
  - `initprogname()`, `getprogname()`, `sudo_fatal*()`: sudo utility/error framework.
  - `GETGROUPS_T`: sudo portability typedef for group list element type.
  - `SUDO_ERROR_WRAP 0`: disables wrapped error behavior in this TU.
- **Dependencies**
  - System identity/group DB: `getpwnam`, `getpwuid`, `getuid`, `grp/pwd` types (NSS/backends).
  - Sudo util/compat headers: `sudo_compat.h`, `sudo_fatal.h`, `sudo_util.h`.
- **Integration role**
  - Lives in `lib/util/regress/getgrouplist/`; acts as a concrete executable to validate/group-list behavior in environments where portability wrappers matter.
- **Risks / quirks**
  - Error string typo: `"sudo_getgroulist2"` (missing `p`) can mislead diagnostics.
  - `username` and `groups` are not freed; acceptable for short-lived test binary but still a leak pattern.
  - Cast to `(unsigned int)` when printing `gid_t` may be lossy on nonstandard platforms.
- **Study notes**
  - Good reference for expected caller contract of `sudo_getgrouplist2`: provide username + base gid, receive allocated `groups` and count.

### `sources/base-system/sudo/lib/util/regress/getgrouplist/getgrouplist_test.c`
- **Purpose**: Regression test validating that `sudo_getgrouplist2()` returns coherent memberships for a known account (`uid 0`).
- **Important symbols / config**
  - Entire test body is gated by `#ifndef HAVE_GETGROUPLIST_2`.
    - If native `getgrouplist_2` exists, test effectively no-ops and returns `0`.
  - Validation logic:
    - Resolve root user via `getpwuid(0)`.
    - Call `sudo_getgrouplist2(...)`.
    - For each returned gid: `getgrgid()` must resolve; if not primary gid, username must appear in `grp->gr_mem`.
  - Reports: `N tests run`, `errors`, success percentage.
- **Dependencies**
  - libc account/group APIs (`getpwuid`, `getgrgid`, group member list).
  - sudo diagnostics (`sudo_fatal_nodebug`, `sudo_warnx_nodebug`) and utility layer.
- **Integration role**
  - Portability regression for sudo’s fallback/compat group-list implementation; checks semantic correctness against system group database.
- **Risks / quirks**
  - Root-centric assumption (`uid 0`) may behave differently on atypical systems (containers/minimal NSS setups).
  - Membership check relies on `gr_mem` for supplemental groups; system/group backend edge cases can create environment-dependent failures.
  - Same diagnostic typo in fatal call site: `"sudo_getgroulist2"`.
- **Study notes**
  - Useful for understanding intended invariants: every returned gid must exist, and non-primary gids should include the user in member entries.  
  - `free(username); free(groups);` shows expected ownership cleanup pattern for `sudo_getgrouplist2` output.

