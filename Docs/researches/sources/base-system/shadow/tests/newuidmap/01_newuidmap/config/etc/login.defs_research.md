# Research: sources/base-system/shadow/tests/newuidmap/01_newuidmap/config/etc/login.defs

Source group: `group-006593-8157b7433d7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newuidmap/01_newuidmap/config/etc/group`
**Purpose:** Fixture group database for the `newuidmap` test environment.

**Important symbols/configuration:**
- Defines standard system groups plus test-facing groups: `foo:x:1000:` and `bar:x:1001:foo`.
- `foo` is a member of several supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`, `bar`), which can matter if tests check group-context behavior.
- Includes `nogroup:x:65534:` matching common Debian-style layouts.

**Dependencies:** Must stay coherent with `passwd` (UID/GID identity) and `subgid` (subordinate group ranges).

**Integration role:** Provides NSS-style group resolution data consumed by shadow/new*idmap tooling under test.

**Risks:**
- `bar` group exists without a corresponding `bar` user in `passwd`; intentional in tests, but easy to misread as inconsistency.
- Any UID/GID drift versus `passwd`/`subgid` can create false negatives in mapping tests.

**Study notes:** Track how test scripts choose primary vs supplementary groups and whether group membership affects allowed mapping paths.

---

## `sources/base-system/shadow/tests/newuidmap/01_newuidmap/config/etc/login.defs`
**Purpose:** Shadow/login policy fixture used by utilities that parse `/etc/login.defs` in the test sandbox.

**Important symbols/configuration:**
- Account ranges: `UID_MIN 1000`, `GID_MIN 1000` (puts `foo` in regular-user range).
- Security defaults: `ENCRYPT_METHOD SHA512`, `UMASK 022`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`.
- `USERGROUPS_ENAB yes`.
- `GRANT_AUX_GROUP_SUBIDS` is present only as a commented hint (`# GRANT_AUX_GROUP_SUBIDS yes`), so not active.

**Dependencies:** Parsed by shadow utilities; interacts conceptually with PAM (many options marked PAM-obsoleted).

**Integration role:** Establishes deterministic policy defaults so tests are not host-dependent.

**Risks:**
- Easy to assume commented options are active; they are not.
- PAM-obsoleted keys may be ignored by some code paths, so expectations must match actual parser behavior.

**Study notes:** For `newuidmap`-specific behavior, verify which `login.defs` keys are actually consulted by the tested binary/version.

---

## `sources/base-system/shadow/tests/newuidmap/01_newuidmap/config/etc/passwd`
**Purpose:** Fixture passwd database for identity lookup in the test sandbox.

**Important symbols/configuration:**
- Test user: `foo:x:1000:1000::/home/foo:/bin/sh`.
- Standard system accounts included; `nobody` and `Debian-exim` present for realism.
- No `bar` user entry (only `bar` group exists in `group`).

**Dependencies:** Must align with `group` (`foo` primary GID 1000) and subordinate ID files (`subuid`/`subgid` keyed on `foo`).

**Integration role:** Supplies canonical UID/GID resolution for tools that validate caller identity before applying mappings.

**Risks:**
- Missing or changed `foo` UID/GID breaks subordinate range authorization tests.
- Shell/home fields are mostly incidental but can affect unrelated helper behavior if reused.

**Study notes:** Confirm test harness runs commands as `foo` (or simulates it) when asserting allowed/denied map operations.

---

## `sources/base-system/shadow/tests/newuidmap/01_newuidmap/config/etc/subgid`
**Purpose:** Subordinate GID allocation fixture for `foo`.

**Important symbols/configuration:**
- Single grant: `foo:1000000:1000` (range `1000000..1000999`).

**Dependencies:** Used by `newgidmap`; should mirror `subuid` structure for symmetric test scenarios.

**Integration role:** Defines the only authorized subordinate GID window for mapping checks.

**Risks:**
- Off-by-one misunderstandings (`count` is length, not inclusive end).
- Name-based lookup means renaming/removing `foo` in `passwd` invalidates this entry’s practical use.

**Study notes:** Compare requested mappings in test scripts against this exact window to explain pass/fail outcomes.

---

## `sources/base-system/shadow/tests/newuidmap/01_newuidmap/config/etc/subuid`
**Purpose:** Subordinate UID allocation fixture for `foo`.

**Important symbols/configuration:**
- Single grant: `foo:1000000:1000` (range `1000000..1000999`).

**Dependencies:** Used by `newuidmap`; tied to `foo` identity from `passwd`.

**Integration role:** Core authorization data for whether requested UID map segments are permitted.

**Risks:**
- Any mismatch between requested map ranges and this window causes denial.
- Duplicate or overlapping entries (not present here) would complicate parser behavior; this fixture intentionally keeps one clean range.

**Study notes:** Use this file as the ground truth when auditing `newuidmap` test expectations around accepted/rejected mappings.

