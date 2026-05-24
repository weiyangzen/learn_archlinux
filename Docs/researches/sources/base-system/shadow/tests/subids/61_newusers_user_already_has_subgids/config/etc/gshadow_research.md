# Research: sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/config/etc/gshadow

Source group: `group-007219-b9fef18a695e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group` (`sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/config/etc/group`)
- **Purpose:** Baseline group database fixture for the test environment.
- **Important symbols/config:** Contains standard system groups plus `foo:x:1000:`; this aligns `foo`’s primary GID with the user fixture.
- **Dependencies:** Must stay consistent with `passwd` (`foo` has GID `1000`) and `gshadow` (matching group entries).
- **Integration role:** Lets `newusers` run against a realistic `/etc/group` while preserving pre-existing `foo` identity state.
- **Risks:** Any mismatch of group names/GIDs against `passwd`/`gshadow` can cause test failures unrelated to subid logic.
- **Study notes:** Presence of many Debian-like system groups suggests fixture realism is intentional, not minimalism.

### `config/etc/gshadow` (`sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/config/etc/gshadow`)
- **Purpose:** Shadow group counterpart to `group`, required for group metadata consistency.
- **Important symbols/config:** Mirrors group names, including `foo:x::`; mostly locked (`*`) or placeholder entries.
- **Dependencies:** Entry list must track `group` exactly to avoid parser/sync issues in account-management tooling.
- **Integration role:** Ensures `newusers` and related shadow utilities see a coherent group + gshadow pair.
- **Risks:** Divergence from `group` (missing/extra entries) can produce false negatives in a subid-focused test.
- **Study notes:** Password fields are nonfunctional placeholders; this file is about structural validity for test execution.

### `config/etc/passwd` (`sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/config/etc/passwd`)
- **Purpose:** User account fixture defining existing principals before test actions.
- **Important symbols/config:** `foo:x:1000:1000:::/bin/false` indicates `foo` already exists, non-login, tied to group `1000`.
- **Dependencies:** Must match `group` (`foo` group exists) and `shadow` (`foo` password state present).
- **Integration role:** Critical precondition for a case named `newusers_user_already_has_subgids`: target user already exists.
- **Risks:** If `foo` were absent or IDs differed, test semantics would shift from “existing user” to “new user”.
- **Study notes:** `/bin/false` and empty gecos/home fields indicate account is fixture-only, not interactive.

### `config/etc/shadow` (`sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/config/etc/shadow`)
- **Purpose:** Password-aging/auth state companion to `passwd`.
- **Important symbols/config:** `foo:!:...` and `Debian-exim:!` denote locked accounts; root has empty password field in fixture.
- **Dependencies:** Must include all `passwd` users (notably `foo`) for consistency expected by shadow tools.
- **Integration role:** Completes account database so `newusers` operates in a valid shadow-enabled environment.
- **Risks:** Real-world insecure values (e.g., root empty field) are acceptable in tests but unsafe outside fixtures.
- **Study notes:** Aging values are mostly uniform, suggesting they are incidental and not under test.

### `config/etc/subgid` (`sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/config/etc/subgid`)
- **Purpose:** Core subid precondition file for this test.
- **Important symbols/config:** `foo:200000:2000` gives `foo` an existing subordinate GID range.
- **Dependencies:** Logically tied to `passwd` user `foo`; test behavior likely checks handling when subgid already exists.
- **Integration role:** Drives the scenario implied by directory name: `newusers` must detect/handle pre-existing subgids.
- **Risks:** Changing owner/range/count alters expected branch (duplicate detection vs allocation path).
- **Study notes:** Single-line file isolates subgid condition cleanly, minimizing noise for assertion logic.

### `config/etc/subuid` (`sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/config/etc/subuid`)
- **Purpose:** Subordinate UID fixture state.
- **Important symbols/config:** Empty file (no subuid ranges preassigned).
- **Dependencies:** Interacts with `login.defs`/tool defaults (not provided here) and `newusers` subid allocation behavior.
- **Integration role:** Establishes asymmetric condition: `foo` has subgids but no subuids.
- **Risks:** Interpretation depends on test harness expectations; empty file could mean “none assigned” or “to be generated”.
- **Study notes:** Combined with non-empty `subgid`, this likely tests idempotency/partial-existing-subid handling paths.

