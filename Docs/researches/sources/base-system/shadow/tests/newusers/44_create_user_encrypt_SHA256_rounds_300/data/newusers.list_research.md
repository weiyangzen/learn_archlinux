# Research: sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300/data/newusers.list

Source group: `group-006775-a6554018f748`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `group` (data fixture)
- **Purpose:** Baseline `/etc/group` fixture for the `newusers` test scenario; defines existing groups before processing `newusers.list`.
- **Important symbols/config:**
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with fixed GIDs.
  - `foo:x:1000:` pre-creates group `foo` with GID `1000`.
- **Dependencies:** Must stay consistent with `gshadow` (same group names) and with `passwd` user primary GIDs.
- **Integration role:** Lets the test verify user creation behavior when the target primary group already exists (instead of requiring auto-group creation).
- **Risks:**
  - If `foo` group entry diverges from `passwd`/`gshadow`, test may fail for the wrong reason.
  - Reordering/ID edits can introduce unrelated fixture drift.
- **Study notes:** Presence of `foo` here suggests the case focuses on password hashing behavior, not group-creation logic.

## `gshadow` (data fixture)
- **Purpose:** Baseline `/etc/gshadow` companion to `group`.
- **Important symbols/config:**
  - Mostly locked group passwords (`*`), with `crontab:x::` and `Debian-exim:x::` explicitly set.
  - `foo:*::` aligns with `group` entry for `foo`.
- **Dependencies:** Must map 1:1 with `group` group names.
- **Integration role:** Ensures shadow-group state is valid while `newusers` modifies account data.
- **Risks:**
  - Missing or extra group entries compared to `group` can break parsing or cause nondeterministic test outcomes.
- **Study notes:** No direct SHA256 detail here; this file primarily preserves group metadata consistency.

## `newusers.list` (test input)
- **Purpose:** Input payload consumed by `newusers`.
- **Important symbols/config:**
  - `foo:fooPass:::User Foo - Gecos Field::/bin/sh`
  - Specifies login `foo`, plaintext password `fooPass`, GECOS string, shell `/bin/sh`; UID/GID/home left for tool/default logic.
- **Dependencies:** Expected-output fixtures (`passwd`/`shadow`) encode the result of processing this line.
- **Integration role:** Core trigger for account creation/update in this test case.
- **Risks:**
  - Format is colon-position sensitive; accidental field shifts change semantics.
  - Plaintext password in fixture is intentional but security-sensitive outside test scope.
- **Study notes:** This is the source for the `fooPass` token later transformed into hashed form in `shadow`.

## `passwd` (expected post-run account file)
- **Purpose:** Expected `/etc/passwd` state after running `newusers` with the provided input.
- **Important symbols/config:**
  - `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`
  - Password marker `x` indicates secret stored in shadow file.
  - Empty home field for `foo` is preserved in expected output (`...Field::/bin/sh`).
- **Dependencies:** Must align with `shadow` for username presence and with `group`/`gshadow` for GID/group existence.
- **Integration role:** Verifies non-secret account fields were created/mapped as intended.
- **Risks:**
  - UID/GID assumptions (`1000`) can be brittle if fixture preconditions change.
- **Study notes:** Confirms GECOS and shell propagation from `newusers.list`; does not itself validate hash algorithm/rounds.

## `shadow` (expected post-run secret file)
- **Purpose:** Expected `/etc/shadow` state; primary assertion point for password handling.
- **Important symbols/config:**
  - `foo:@PASS_SHA256 fooPass@:@TODAY@:0:99999:7:::`
  - `@PASS_SHA256 fooPass@` is a placeholder/macro for deterministic SHA256-crypt output derived from `fooPass`.
  - `@TODAY@` is a date placeholder for last-change field.
  - Aging fields `0:99999:7` follow standard defaults in this fixture.
- **Dependencies:** Tied to test harness/template expander that resolves `@PASS_SHA256 ...@` and `@TODAY@`.
- **Integration role:** Encodes the cryptographic expectation for the test named `...encrypt_SHA256_rounds_300`.
- **Risks:**
  - Placeholder expansion logic is external; failures there can look like `newusers` failures.
  - The explicit “rounds 300” expectation is implied by test naming/context, not directly visible in this file content.
- **Study notes:** This file is the strongest evidence that the case validates SHA256 password generation behavior; round-count verification likely occurs via generated hash parameters after macro expansion.

