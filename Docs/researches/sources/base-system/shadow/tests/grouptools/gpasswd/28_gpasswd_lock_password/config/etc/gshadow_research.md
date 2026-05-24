# Research: sources/base-system/shadow/tests/grouptools/gpasswd/28_gpasswd_lock_password/config/etc/gshadow

Source group: `group-005847-8b805c928906`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database fixture for `gpasswd` test case `28_gpasswd_lock_password`; provides public group entries and membership state before/after lock operations are validated.
- **Important symbols/config**: Standard `/etc/group` format `name:passwd:GID:members`. Most entries use `x` placeholder (real secret in `gshadow`). `users:x:100:foo` is the key non-system membership edge in this fixture. `foo:x:1000:` defines a user-private group.
- **Dependencies**: Must stay consistent with `passwd` (user `foo` exists), `gshadow` (same group names/order/ownership semantics), and libc/shadow parsers that expect valid colon-separated records.
- **Integration role**: Acts as the non-secret group-view source read by group tools while lock-password behavior is primarily reflected in `gshadow`.
- **Risks**: GID/name drift versus `gshadow`; missing `foo` membership alignment; malformed lines can make test failure look like parser breakage instead of lock-password logic regression.
- **Study notes**: In shadow-based systems, `/etc/group` password field is typically inert (`x`), so lock-state assertions should focus on `gshadow` changes, not here.

### `config/etc/gshadow`
- **Purpose**: Secret group database fixture where `gpasswd` password lock/unlock effects are expected to occur for this test.
- **Important symbols/config**: Format `name:passwd:admins:members`. Widespread `*` indicates no usable group password. `users:*::foo` mirrors member list from `/etc/group`. `crontab:x::` and `Debian-exim:x::` are notable because `x` here differs from the common `*` pattern and may serve as parser/compat coverage.
- **Dependencies**: Must map 1:1 with `/etc/group` group names; member fields should match `/etc/group` member lists where applicable.
- **Integration role**: Primary lock-state carrier for `gpasswd`; test likely checks whether target group password token transitions to a locked form without corrupting admins/members.
- **Risks**: Divergent membership between `group` and `gshadow`; ambiguous semantics of `x` vs `*` across implementations; tests may be brittle if they assume one canonical lock marker.
- **Study notes**: For this scenario, compare pre/post `passwd` field tokens per group and verify unchanged membership/admin fields.

### `config/etc/passwd`
- **Purpose**: User account fixture supporting group-tool operations, especially existence/UID-GID relationships for `foo`.
- **Important symbols/config**: Standard format `user:x:UID:GID:gecos:home:shell`. `foo:x:1000:1000:::/bin/false` aligns with group `foo` GID 1000. System accounts match expected low UID/GID ranges.
- **Dependencies**: Must be coherent with `/etc/group` primary GIDs and with `/etc/shadow` account list.
- **Integration role**: Provides identity resolution for member names referenced in group files (`foo`), enabling group manipulation tooling to validate principals.
- **Risks**: Missing `foo` or mismatched primary GID would create false negatives unrelated to password locking; invalid shell/home fields are less relevant but malformed records can break NSS parsing.
- **Study notes**: For gpasswd lock-password behavior, passwd is mostly support data; key check is user presence and consistent UID/GID mapping.

### `config/etc/shadow`
- **Purpose**: Account secret fixture; mostly orthogonal to group password locking but needed for a complete shadow-enabled test environment.
- **Important symbols/config**: Format `user:hash:lastchg:min:max:warn:inactive:expire:flag`. `root` has an MD5-style hash (`$1$...`), many system users use `*`, while `Debian-exim` and `foo` use `!` (locked login).
- **Dependencies**: User set must match `/etc/passwd`; tools expecting shadow access require syntactically valid entries.
- **Integration role**: Ensures authentication/account state is deterministic so gpasswd tests isolate group-password behavior rather than user-login state.
- **Risks**: If shadow parsing fails, test may abort before group assertions. Lock markers `!`/`*` semantics differ for login vs group passwords, so cross-file interpretation errors are possible during maintenance.
- **Study notes**: Distinguish clearly between account lock state (`/etc/shadow`) and group password lock state (`/etc/gshadow`); this fixture contains both patterns for realism.

