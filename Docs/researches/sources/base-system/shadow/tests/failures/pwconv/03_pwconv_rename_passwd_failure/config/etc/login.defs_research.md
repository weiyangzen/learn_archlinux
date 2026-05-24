# Research: sources/base-system/shadow/tests/failures/pwconv/03_pwconv_rename_passwd_failure/config/etc/login.defs

Source group: `group-005442-6c5f5cd5d98b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwconv/03_pwconv_rename_passwd_failure/config/etc/group)
- Purpose: Baseline UNIX group database fixture for the `pwconv` failure test.
- Important symbols/config: Standard system groups (`root`, `daemon`, `sudo`, etc.), service groups (`Debian-exim`), and test principal `foo:x:1000:`. `shadow:x:42:` exists, which is relevant for shadow tooling expectations.
- Dependencies: Must stay aligned with `gshadow` group names and with user primary GIDs used in `passwd` (notably `foo` with GID 1000).
- Integration role: Provides group-resolution context while `pwconv` manipulates account databases; mostly consistency/supporting state.
- Risks: Name/order drift vs `gshadow`; missing `foo` or mismatched GID can cause failures unrelated to rename-path behavior.
- Study notes: Verify one-to-one group name coverage with `gshadow`; check whether test harness validates exact content or only parseability.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwconv/03_pwconv_rename_passwd_failure/config/etc/gshadow)
- Purpose: Shadow-group companion fixture for `group`.
- Important symbols/config: Parallel entries for all groups; mostly locked passwords (`*`), with `crontab`/`Debian-exim` using `x`; `foo:*::` present.
- Dependencies: Must match `group` entry names exactly for parser/consistency checks in shadow utilities.
- Integration role: Ensures environment looks like a normal shadow-enabled system while testing `pwconv` failure handling.
- Risks: Any group present in one file but absent in the other may trigger validation failures before hitting the intended rename failure path.
- Study notes: Track whether `x` vs `*` has semantic impact in this test, or is just copied distro-style fixture data.

### [config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwconv/03_pwconv_rename_passwd_failure/config/etc/login.defs)
- Purpose: Default shadow/login policy config fixture consumed by shadow tools.
- Important symbols/config: `MAIL_DIR`, `PASS_MAX_DAYS/PASS_MIN_DAYS/PASS_WARN_AGE`, `UID_MIN/UID_MAX`, `GID_MIN/GID_MAX`, `USERGROUPS_ENAB yes`, `ENV_PATH/ENV_SUPATH`.
- Dependencies: Read by shadow-suite binaries for defaults/behavior; interacts indirectly with `passwd`/`shadow` processing.
- Integration role: Stabilizes runtime defaults so the test focuses on filesystem/rename failure behavior, not missing-config behavior.
- Risks: If parser-sensitive keys are malformed, `pwconv` may abort early and mask target failure condition.
- Study notes: Distinguish which keys `pwconv` actually reads vs inert background config in this scenario.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwconv/03_pwconv_rename_passwd_failure/config/etc/passwd)
- Purpose: Primary passwd fixture and the key input for `pwconv`.
- Important symbols/config: Most accounts use `*` in password field; test account `foo:abc:1000:1000::/nonexistent:/bin/sh` has a non-shadowed password token (`abc`), which is the conversion trigger.
- Dependencies: Must be coherent with `shadow` entries and group IDs from `group`.
- Integration role: `pwconv` should migrate password data handling to `shadow` and rewrite `passwd` safely (typically via temp file + rename), which this test intends to fail at rename stage.
- Risks: Existing `foo` line in `shadow` (`!`) can create update/merge path complexity; malformed entry fields could divert to parser error instead of rename failure.
- Study notes: `foo` is the focal probe user; compare pre/post expectations around passwd field replacement (`x`) and shadow hash/lock state.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/pwconv/03_pwconv_rename_passwd_failure/config/etc/shadow)
- Purpose: Shadow credential fixture representing preexisting shadow state.
- Important symbols/config: Normal locked/system entries; `root` has a hash; `Debian-exim:!`; `foo:!:...` already exists, while `passwd` still has `foo:abc`.
- Dependencies: Must stay synchronized with `passwd` usernames for `pwconv` update logic.
- Integration role: Forces `pwconv` to reconcile an existing shadow record for `foo` while rewriting passwd; useful for exercising nontrivial update path before rename failure is triggered.
- Risks: Preexisting `foo` shadow entry may alter expected conversion semantics (update vs create), so assertions must reflect that exact branch.
- Study notes: Clarify whether test expects `foo`’s shadow password to remain locked (`!`) or be replaced from `abc` before/after failure boundary; that determines what partial-write safety is being validated.

