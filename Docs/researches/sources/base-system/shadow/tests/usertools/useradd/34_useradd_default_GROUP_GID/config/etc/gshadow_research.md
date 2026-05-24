# Research: sources/base-system/shadow/tests/usertools/useradd/34_useradd_default_GROUP_GID/config/etc/gshadow

Source group: `group-007830-f720d5b7acb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose:** Baseline group database fixture for `useradd` test `34_useradd_default_GROUP_GID`; defines pre-existing group namespace and numeric GID occupancy before test actions.

**Important symbols/configuration:**
- Standard system groups (`root`, `daemon`, `bin`, etc.) with low fixed GIDs.
- `users:x:100:` likely marks first regular/shared user group range anchor.
- `nogroup:x:65534:` reserved fallback/unprivileged mapping.
- Extra distro-style service groups (`crontab:101`, `Debian-exim:102`) create nontrivial GID landscape for allocation/default-group behavior checks.

**Dependencies:** Must stay consistent with `gshadow` names/GIDs and with `passwd` primary GIDs for accounts.

**Integration role:** `useradd` consumes this as input state when deciding default primary group assignment and/or next available GID behavior under test.

**Risks:**
- Test brittleness if allocator logic or defaults assume distro-specific GID ranges.
- Drift against `gshadow`/`passwd` can produce false failures unrelated to target behavior.

**Study notes:** Focus on whether test expects reuse of existing `users` (GID 100) vs creation/selection of another group when defaults are applied.

---

## `config/etc/gshadow`
**Purpose:** Shadow group-security companion fixture for the same group set in `group`.

**Important symbols/configuration:**
- One entry per group, same names/order as `group`.
- Most passwords locked with `*`; some entries use `x` (`crontab`, `Debian-exim`), signaling a deliberate mixed-state fixture.
- Empty admin/member lists across entries keep membership effects minimal.

**Dependencies:** Must remain name-synchronized with `group`; parsers often require one-to-one entry presence.

**Integration role:** Ensures `useradd`/libshadow operations run against a coherent group + gshadow pair during test setup and mutations.

**Risks:**
- Missing/misaligned entries can trigger parser/update errors that mask GROUP/GID-default logic under test.
- Mixed `*`/`x` values may expose edge paths if code validates group password markers.

**Study notes:** Verify whether test asserts only GID outcomes or also file rewrite integrity (ordering/format preservation).

---

## `config/etc/passwd`
**Purpose:** Baseline account database fixture used by `useradd` test to establish existing UID/GID/account namespace.

**Important symbols/configuration:**
- System/service users mapped to matching primary GIDs (`daemon 1:1`, `www-data 33:33`, etc.).
- `nobody:65534:65534` aligns with `nogroup` semantics.
- `Debian-exim:102:102` ties to service group presence in `group`.

**Dependencies:** Primary GIDs here must exist in `group`; account names must align with `shadow`.

**Integration role:** Provides pre-existing users so `useradd` behavior can be tested with realistic collisions/ranges and default-group decisions in a populated system.

**Risks:**
- UID/GID assumptions may differ across platforms, causing portability issues.
- Inconsistency with `shadow` (missing user or lock-state mismatch) can fail useradd paths before target assertion.

**Study notes:** For this case, primary interest is GID occupancy and whether default group selection is influenced by existing account/group topology.

---

## `config/etc/shadow`
**Purpose:** Password-aging/authentication fixture paired with `passwd` for full account database consistency during test execution.

**Important symbols/configuration:**
- `root` has a real hash; most system users locked with `*`; `Debian-exim` locked with `!`.
- Uniform aging fields (`0:99999:7`) minimize variance from password policy behavior.
- Stable last-change day values (`12977`, `12991`) indicate deterministic fixture data.

**Dependencies:** One-to-one user alignment with `passwd`; lock markers must be parseable by shadow utilities.

**Integration role:** Allows `useradd` and related tooling to operate in a complete NSS/shadow-style environment rather than partial account files.

**Risks:**
- If test environment enforces stricter shadow semantics, mixed lock markers (`*` vs `!`) may alter code paths.
- Any accidental edit to field count/order can break parser expectations.

**Study notes:** This file is likely non-focal for GROUP/GID logic, but crucial to prevent setup failures that would invalidate test intent.

