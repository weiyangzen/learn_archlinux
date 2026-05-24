# Research: sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/gshadow

Source group: `group-007143-a49d93b26ba0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/group)
- **Purpose**: Baseline `/etc/group` fixture for a Shadow test scenario (`usermod` + locked user + subordinate GID handling).
- **Important symbols/config**: Standard system groups plus test account group `foo:x:1000:`. Includes expected low-ID system groups and `nogroup:65534`.
- **Dependencies**: Must stay consistent with `passwd` (primary GIDs) and `gshadow` (same group names).
- **Integration role**: Input state for test harness before `usermod` actions; likely used to verify no unintended group/subgid effects for a locked account.
- **Risks**: Any mismatch with `passwd/gshadow` can produce false failures unrelated to subid logic.
- **Study notes**: `foo` exists as a normal user/group anchor; group list is Debian-like and intentionally realistic.

### [sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/gshadow)
- **Purpose**: Shadow-group companion fixture to `/etc/group`.
- **Important symbols/config**: Most entries use `*` (no usable group password). `crontab` and `Debian-exim` use `x`. `foo:*::`.
- **Dependencies**: Must mirror group names/order semantics from `group`.
- **Integration role**: Ensures group-shadow database is present and coherent during `usermod` test operations.
- **Risks**: Divergence from `group` can cause parser or consistency checks to fail before reaching subgid behavior.
- **Study notes**: This file mainly stabilizes environment fidelity rather than testing group-password auth paths.

### [sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/passwd)
- **Purpose**: User account database fixture including target test user `foo`.
- **Important symbols/config**: `foo:x:1000:1000::/home/foo:/bin/false`; many system/service users; `nobody` at 65534.
- **Dependencies**: Links to `group` via GIDs and to `shadow` via username.
- **Integration role**: Defines identity and UID/GID baseline used when `usermod` modifies account metadata tied to subids.
- **Risks**: Changing UID/GID/shell/home fields can alter test intent; missing matching `shadow` entry would invalidate fixture.
- **Study notes**: `foo` is non-login (`/bin/false`), consistent with a controlled test subject.

### [sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/shadow)
- **Purpose**: Password-aging/lock-state fixture for accounts in `passwd`.
- **Important symbols/config**: `foo:!:` and `Debian-exim:!:` indicate locked passwords; many system users use `*`; root has a hash.
- **Dependencies**: One-to-one username correspondence with `passwd`.
- **Integration role**: Encodes the “locked user” condition implied by test name (`usermod_locked_subgid`), likely central to expected behavior.
- **Risks**: If `foo` lock marker changes from `!`, test may stop exercising the intended locked-account branch.
- **Study notes**: Lock-state semantics (`!` vs `*`) matter for code paths around account mutability and auth status.

### [sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/subgid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/subgid)
- **Purpose**: Subordinate GID allocation fixture.
- **Important symbols/config**: File is empty.
- **Dependencies**: Consumed with `subuid` by subid management logic in Shadow tools.
- **Integration role**: Establishes “no preexisting subordinate GID ranges” baseline for test behavior.
- **Risks**: If test expects creation/update, empty start state is critical; adding entries would change assertions.
- **Study notes**: Empty file (not absent file) can intentionally test parser/update behavior for initialized-but-blank config.

### [sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/subuid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/config/etc/subuid)
- **Purpose**: Subordinate UID allocation fixture.
- **Important symbols/config**: File is empty.
- **Dependencies**: Paired with `subgid`; both are part of subid feature set tested by `usermod`.
- **Integration role**: Baseline for subordinate ID logic with no existing ranges.
- **Risks**: Non-empty content would shift code path from creation to modification/validation.
- **Study notes**: Together with locked `foo` in `shadow`, this suggests testing whether locked-account status affects subid assignment handling.

