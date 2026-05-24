# Research: sources/base-system/shadow/tests/convtools/19_pwconv_NIS/config/etc/gshadow

Source group: `group-005082-d3c5a29a8bdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/19_pwconv_NIS/config/etc/group`
- **Purpose:** Test fixture for `/etc/group` in a `pwconv` + NIS-compat scenario; provides mostly standard system groups plus a crafted local group edge case.
- **Important symbols/configuration:**  
  `foo:$1$foogroupPassword:1000:` stores a hash-like value in the group password field; `users:x:100:foo` ties user `foo` to supplemental group membership; broad set of low UID/GID system groups included for realism.
- **Dependencies:** Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` secure group metadata; parser behavior depends on classic colon-delimited group format.
- **Integration role:** Baseline group database used while conversion tools operate on passwd/shadow data, helping detect unintended cross-file side effects.
- **Risks:** Cleartext-readable group file contains a password hash-like token; `foo` exists in `group` but has no matching entry in `gshadow`, creating intentional inconsistency that can expose merge/sync bugs.
- **Study notes:** This fixture stresses legacy/odd group-password handling, not just normal membership mapping.

### `sources/base-system/shadow/tests/convtools/19_pwconv_NIS/config/etc/gshadow`
- **Purpose:** Secure group-shadow counterpart fixture for the same test case.
- **Important symbols/configuration:** Most entries are locked with `*`; `crontab` and `Debian-exim` use `x`; no `foo` entry is present.
- **Dependencies:** Should correspond name-for-name with `/etc/group` in normal systems, but here mismatch appears deliberate; consumed by shadow-utils group conversion logic.
- **Integration role:** Negative/consistency surface for conversion tooling when primary focus is passwd/shadow conversion under NIS-style inputs.
- **Risks:** Missing `foo` and empty admin/member fields can trigger edge behavior in tools expecting strict `group`/`gshadow` parity.
- **Study notes:** Good file to trace how tools reconcile missing secure-group records and whether they preserve locked states (`*` vs `x`).

### `sources/base-system/shadow/tests/convtools/19_pwconv_NIS/config/etc/passwd`
- **Purpose:** Main account database fixture for `pwconv` in NIS-compat mode.
- **Important symbols/configuration:**  
  `foo:$1$foogroupPassword:1000:1000:::/bin/false` has a hash in passwd (legacy/non-shadow style); `Debian-exim:!:` is locked; compat/NIS markers `+:::::::` and `-bar::::::::` are included.
- **Dependencies:** Paired with `/etc/shadow` for password migration semantics; group IDs map into `/etc/group`.
- **Integration role:** Primary input likely used to verify that conversion handles local users while respecting NIS compat lines.
- **Risks:** Hash in world-readable passwd is a security anti-pattern by design; compat entries can be mishandled by naive parsers or duplicated into shadow incorrectly.
- **Study notes:** Key lines for behavior checks are `foo` plus the trailing `+`/`-bar` entries.

### `sources/base-system/shadow/tests/convtools/19_pwconv_NIS/config/etc/shadow`
- **Purpose:** Shadow database fixture paired to the passwd input, with mostly locked system/service accounts.
- **Important symbols/configuration:** `root` has a real hash; many accounts use `*`; `Debian-exim` uses `!`; `foo:*:12977:0:99999:7:::` exists but is locked.
- **Dependencies:** Entry names should correspond to real local passwd users; password-aging fields (`lastchg:min:max:warn`) follow standard shadow format.
- **Integration role:** Target state reference/input for `pwconv` reconciliation logic (especially around `foo` and NIS compat handling from passwd).
- **Risks:** Potential mismatch with passwd password fields (e.g., `foo` hash in passwd vs `*` in shadow) is intentional but can expose incorrect precedence rules.
- **Study notes:** Compare how conversion resolves passwd-vs-shadow authority for `foo` and ensures no shadow entries are created for compat/NIS pseudo-users.

