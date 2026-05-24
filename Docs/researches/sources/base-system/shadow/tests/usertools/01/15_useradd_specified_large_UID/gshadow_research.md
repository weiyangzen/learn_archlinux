# Research: sources/base-system/shadow/tests/usertools/01/15_useradd_specified_large_UID/gshadow

Source group: `group-007296-e292eb0a5353`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group` (tests/usertools/01/15_useradd_specified_large_UID/group)

**Purpose**
- Seed `/etc/group` fixture for a `useradd` test case that targets very large UID handling.
- Provides a realistic baseline of system groups plus a pre-existing `test1` primary group (`GID 1000`).

**Important symbols / configuration**
- Standard low-numbered system groups (`root`, `daemon`, etc.) and Debian-style extras (`crontab`, `Debian-exim`).
- `test1:x:1000:` indicates user-private-group style setup expected by `useradd` defaults.
- `nogroup:x:65534:` keeps the conventional overflow/nobody group boundary present.

**Dependencies**
- Must stay consistent with `gshadow` entries for group-name parity.
- Cross-file coupling with `passwd` where `test1` has `GID 1000`.

**Integration role**
- Acts as pre/post-state validation input for the test harness; confirms that large UID assignment does not corrupt group database semantics.

**Risks**
- If `group` and `gshadow` diverge, tests may fail for the wrong reason (fixture drift, not UID logic).
- Reusing `test1` name across fixtures can hide whether this is initial state or expected-result state without harness context.

**Study notes**
- Verify whether this file is intended as expected output (contains final `test1`) versus initial seed.
- Check surrounding test script for whether private group creation is asserted explicitly.

---

### `gshadow` (tests/usertools/01/15_useradd_specified_large_UID/gshadow)

**Purpose**
- Companion `/etc/gshadow` fixture aligned with the `group` file for the same large-UID test.

**Important symbols / configuration**
- Most groups are locked (`*`) with empty admin/member lists.
- `crontab:x::` and `Debian-exim:x::` use `x` marker style in this fixture.
- `test1:!::` indicates a locked group password for the `test1` group.

**Dependencies**
- One-to-one name alignment with `group` is required.
- Parsed together by shadow-utils group management logic during test execution.

**Integration role**
- Ensures `useradd` operations are validated against both group databases, not just `/etc/group`.

**Risks**
- Mixed lock markers (`*`, `x`, `!`) may be format-legal but can complicate strict comparison logic in tests.
- Missing or extra group entries versus `group` will produce false negatives.

**Study notes**
- Confirm harness normalization rules for `*` vs `!` vs `x`.
- Check whether the test expects exact textual match or semantic match.

---

### `passwd` (tests/usertools/01/15_useradd_specified_large_UID/passwd)

**Purpose**
- `/etc/passwd` fixture demonstrating successful creation of `test1` with a maximal signed 32-bit UID.

**Important symbols / configuration**
- Key line: `test1:x:2147483647:1000::/home/test1:/bin/sh`.
- UID `2147483647` (`INT32_MAX`) is the core boundary value under test.
- `GID 1000` links to `test1` group in `group`.
- Conventional shell/home defaults suggest standard `useradd` behavior beyond UID override.

**Dependencies**
- Must align with `shadow` entry for username presence and account state.
- Depends on libc / parser support for large numeric UID fields and shadow-utils internal uid type handling.

**Integration role**
- Primary evidence that `useradd -u <large>` accepted and persisted the boundary UID correctly.

**Risks**
- Platform variance: systems using narrower UID types or stricter limits could reject/truncate this value.
- Boundary behavior may differ between compile-time `uid_t` size and runtime policy (`UID_MAX`).

**Study notes**
- Compare against test definition to see if value is “largest allowed” or specifically `INT32_MAX`.
- Validate no unintended side effects (home path/shell defaults) are part of assertion noise.

---

### `shadow` (tests/usertools/01/15_useradd_specified_large_UID/shadow)

**Purpose**
- `/etc/shadow` fixture paired with `passwd`, confirming password-aging/account fields for `test1` after creation with large UID.

**Important symbols / configuration**
- `test1:!:@TODAY@:0:99999:7:::`:
  - `!` locked password (no usable password set at creation).
  - `@TODAY@` placeholder token for creation date substitution by harness.
  - Standard aging defaults (`min=0`, `max=99999`, `warn=7`).

**Dependencies**
- Requires test framework token replacement for `@TODAY@`.
- Must be consistent with `passwd` username list and account lifecycle semantics of `useradd`.

**Integration role**
- Verifies that large UID selection does not break shadow record creation/date stamping.

**Risks**
- Date token replacement can cause nondeterminism if timezone/day rollover handling is weak.
- Exact-string comparisons may fail if aging defaults differ by build-time config or distro patches.

**Study notes**
- Inspect harness macro expansion path for `@TODAY@` and date source (UTC vs local day count).
- Confirm whether locked password state is expected default in this test suite version.

