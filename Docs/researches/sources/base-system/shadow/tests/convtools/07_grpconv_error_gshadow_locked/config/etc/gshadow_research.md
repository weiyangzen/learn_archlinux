# Research: sources/base-system/shadow/tests/convtools/07_grpconv_error_gshadow_locked/config/etc/gshadow

Source group: `group-005048-d3f328e8f317`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/07_grpconv_error_gshadow_locked/config/etc/group`
- **Purpose:** Test fixture for `grpconv` input state where `/etc/group` still contains a real group password entry (`foo`) instead of shadowed `x`.
- **Important configuration:**  
  - Standard system groups mostly use `x` in field 2.  
  - `foo:$1$foogroupPassword:1000:` is the key anomaly (hashed password embedded in `/etc/group`).  
  - `users:x:100:foo` references member `foo`.
- **Dependencies:** Parsed alongside `/etc/gshadow`; cross-checked against `/etc/passwd` for member/user consistency.
- **Integration role:** Drives conversion/error-path behavior in `convtools/07_grpconv_error_gshadow_locked`, likely expecting `grpconv` to migrate/validate group secrets and fail when gshadow handling is blocked/locked.
- **Risks/signals:** Intentional inconsistency: `foo` appears as group/member but no `foo` user in `passwd`; stale hash format (`$1$`, MD5) is insecure in real systems but valid for test stimuli.
- **Study notes:** Group fields are `name:passwd:gid:members`; `x` means secret should live in `gshadow`.

### `sources/base-system/shadow/tests/convtools/07_grpconv_error_gshadow_locked/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture used by `grpconv`.
- **Important configuration:**  
  - Most entries use `*` (locked/no usable group password).  
  - `crontab:x::` and `Debian-exim:x::` are notable non-`*` markers.  
  - No `foo` entry exists, despite `foo` existing in `/etc/group`.
- **Dependencies:** Must stay name-aligned with `/etc/group`; updated under shadow-utils locking and atomic rewrite flow.
- **Integration role:** Missing `foo` plus existing gshadow dataset sets up conversion reconciliation; test name indicates this scenario is paired with a gshadow lock/write failure path.
- **Risks/signals:** Divergence between `/etc/group` and `/etc/gshadow` is deliberate and should trigger conversion logic rather than normal steady-state behavior.
- **Study notes:** Gshadow fields are `name:passwd:admins:members`; lock symbols (`*`, `!`, `x`) are semantic inputs for tools.

### `sources/base-system/shadow/tests/convtools/07_grpconv_error_gshadow_locked/config/etc/passwd`
- **Purpose:** Baseline account database for the test environment.
- **Important configuration:**  
  - Standard system/service accounts only; no `foo` user present.  
  - `Debian-exim` shell is `/bin/false` (non-login service account).
- **Dependencies:** Used with `/etc/shadow` for user auth state; indirectly validates group member references from `/etc/group`.
- **Integration role:** Provides realistic NSS/passwd context so the test isolates group-conversion behavior instead of failing on missing core system users.
- **Risks/signals:** `users:x:100:foo` in `/etc/group` references a non-existent passwd entry (`foo`), likely intentional edge data.
- **Study notes:** Passwd fields are `name:passwd:uid:gid:gecos:home:shell`; password placeholder `x` indicates lookup in `/etc/shadow`.

### `sources/base-system/shadow/tests/convtools/07_grpconv_error_gshadow_locked/config/etc/shadow`
- **Purpose:** Baseline shadow password store paired with provided `passwd`.
- **Important configuration:**  
  - `root` has a hash; most system accounts use `*` (disabled).  
  - `Debian-exim:!` indicates locked password login.  
  - Aging fields are populated uniformly (`...:0:99999:7...`).
- **Dependencies:** Must map 1:1 with `/etc/passwd` usernames.
- **Integration role:** Stabilizes user-auth side of the fixture so `grpconv` test focus stays on `/etc/group` ↔ `/etc/gshadow` conversion and lock error handling.
- **Risks/signals:** Uses old-style hash marker patterns and historical day counts, appropriate for deterministic fixtures but not modern policy guidance.
- **Study notes:** Shadow fields are `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `*`/`!` denote non-usable password states.

