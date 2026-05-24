# Research: sources/base-system/shadow/tests/usertools/useradd/47_useradd-G_UID_name_duplicate/config/etc/gshadow

Source group: `group-007882-7dee866e1fa8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
Provides the baseline group database fixture for the `useradd` test case `47_useradd-G_UID_name_duplicate`, defining available group names and GIDs before `useradd` runs.

**Important symbols / configuration**
- Standard system groups with low GIDs (`root:0`, `daemon:1`, etc.).
- Regular/shared groups like `users:x:100`, `nogroup:x:65534`.
- Service-specific groups: `crontab:101`, `Debian-exim:102`.
- Empty member lists for all groups (4th field blank), so membership effects from `useradd -G` are easy to detect.

**Dependencies**
- Must align with `gshadow` group-name set.
- Interacts with `passwd` via primary GID references for existing users.

**Integration role**
Acts as canonical input for group existence/lookup logic in `useradd`, especially for supplementary group handling (`-G`) and duplicate-name resolution behavior under test.

**Risks**
- If group names/GIDs drift from companion fixtures, failures may reflect fixture inconsistency rather than `useradd` behavior.
- Presence of many preexisting groups increases ambiguity in duplicate-name edge cases (intended, but easy to misread).

**Study notes**
- Compare post-test mutations against this file to isolate exactly which groups were touched.
- Track whether test logic keys by name, GID, or both.

---

## `config/etc/gshadow`
**Purpose**
Companion secure group database fixture matching `group`, used by shadow utilities during group validation and updates.

**Important symbols / configuration**
- One entry per group name from `group`.
- Most passwords set to `*` (locked/no direct group password use).
- `crontab` and `Debian-exim` use `x` marker, indicating password data convention differences in this fixture.

**Dependencies**
- Must stay name-synchronized with `group`; tooling often expects parallel records.
- Used by shadow-aware group management code paths.

**Integration role**
Ensures `useradd`/group update operations can run in an environment that includes gshadow semantics, not only plain `group`.

**Risks**
- Any missing or mismatched group entry versus `group` can cause test failures unrelated to duplicate handling logic.
- Mixed `*`/`x` markers may trigger edge-path parsing differences across implementations.

**Study notes**
- Validate that test assertions distinguish functional behavior from gshadow-format quirks.
- Useful checkpoint: confirm no unintended gshadow entry creation/removal after `useradd`.

---

## `config/etc/passwd`
**Purpose**
Baseline user account fixture providing existing usernames, UIDs, primary GIDs, homes, and shells for the test environment.

**Important symbols / configuration**
- Core accounts (`root`, `daemon`, etc.) with expected low UIDs.
- `nobody:x:65534:65534` as high-ID sentinel.
- Service account `Debian-exim:x:102:102` aligns with group fixture.
- No ordinary human user entries beyond system/service accounts, reducing noise for user creation tests.

**Dependencies**
- Primary GID values should exist in `group`.
- Username uniqueness here is critical for any duplicate-name test branch in `useradd`.

**Integration role**
Provides the preexisting namespace that `useradd` must check for collisions (name/UID-related behavior implied by test name).

**Risks**
- Hidden coupling: if test expects a specific UID gap/range, altering this file can silently change allocation outcomes.
- Inconsistent UID/GID mapping versus `group` can produce misleading errors.

**Study notes**
- For duplicate-focused debugging, inspect candidate usernames/UIDs against this file first.
- Capture pre/post diffs to confirm whether failures are collision detection vs. account creation side effects.

---

## `config/etc/shadow`
**Purpose**
Secure password-aging fixture corresponding to `passwd` accounts, required for complete shadow-utils behavior during account operations.

**Important symbols / configuration**
- Entry exists for each `passwd` user.
- Most accounts use `*` (locked), `Debian-exim` uses `!` (explicitly disabled login).
- Aging fields are populated uniformly (`0:99999:7`) with similar last-change dates (`12977`, root `12991`).

**Dependencies**
- Must remain user-name synchronized with `passwd`.
- Parsed by shadow-utils paths invoked during user management.

**Integration role**
Stabilizes auth/account-metadata state so `useradd` tests focus on creation/collision logic rather than missing shadow data.

**Risks**
- Missing or desynced entry can cause hard failure before the duplicate-condition logic is reached.
- Different lock markers (`*` vs `!`) may matter if test indirectly inspects account lock state.

**Study notes**
- Treat this as structural support for the test; usually not the primary assertion target.
- If test unexpectedly fails early, first verify `passwd`/`shadow` row parity.

