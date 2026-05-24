# Research: sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config/etc/gshadow

Source group: `group-007894-f576e3753c4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE 1: [sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config/etc/group)
- Purpose: Baseline `/etc/group` fixture for the `useradd -r` test case; defines pre-existing groups and GIDs before test actions.
- Important symbols/config: `name:x:GID:members` format; includes standard low-number system groups plus `users` (100), `crontab` (101), `Debian-exim` (102), and `nogroup` (65534).
- Dependencies: Must stay aligned with matching group names/GIDs in `passwd` primary GIDs and with `gshadow` group entries.
- Integration role: Serves as authoritative group namespace that `useradd`/`groupadd` logic consults for free GID selection and collision checks.
- Risks: Any mismatch with `passwd`/`gshadow` can create false negatives/positives; distro-specific IDs make portability assumptions explicit.
- Study notes: Check whether `50_useradd-r` asserts system-account group allocation boundaries and whether it expects deterministic next GID from this seed state.

### FILE 2: [sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config/etc/gshadow)
- Purpose: Companion `/etc/gshadow` fixture for group security metadata in the same test sandbox.
- Important symbols/config: `name:passwd:admins:members`; mostly `*` (no usable group password), while `crontab` and `Debian-exim` use `x`.
- Dependencies: One-to-one group-name parity with `/etc/group` is required for tools that synchronize group/gshadow records.
- Integration role: Ensures `useradd`-related operations run against a realistic dual-file group database, not just `/etc/group`.
- Risks: Divergence from `/etc/group` entry set/order can trigger tool behavior differences unrelated to `useradd -r` intent.
- Study notes: Verify whether test checks preservation/creation of corresponding `gshadow` entries when new system groups are introduced.

### FILE 3: [sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config/etc/passwd)
- Purpose: Baseline `/etc/passwd` fixture defining existing users before invoking `useradd -r`.
- Important symbols/config: `name:x:UID:GID:gecos:home:shell`; includes root/system service accounts, `nobody` (65534), and `Debian-exim` (102).
- Dependencies: Primary GIDs must exist in `/etc/group`; login/password state is completed by `/etc/shadow`.
- Integration role: Provides occupied UID/GID landscape that affects system UID allocation and duplicate checks in `useradd`.
- Risks: Hard-coded Debian-style account set may not match other policy defaults; shell/home values can affect side-effects if tests execute login-related helpers.
- Study notes: Confirm whether this case validates system UID range selection (low IDs) and no conflict with preexisting `Debian-exim` UID/GID 102.

### FILE 4: [sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config/etc/shadow)
- Purpose: Baseline `/etc/shadow` fixture paired with `passwd` accounts for password aging/lock semantics.
- Important symbols/config: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; most system accounts use `*`, `Debian-exim` uses `!`, root has an MD5-style hash.
- Dependencies: Must have matching usernames with `/etc/passwd`; tools may refuse inconsistent passwd/shadow states.
- Integration role: Keeps authentication metadata realistic so `useradd` path runs in full account-database context.
- Risks: Embedded root hash is test data but still sensitive-looking; old hash format and fixed day counts can age poorly if tests become date-sensitive.
- Study notes: For `useradd -r`, verify whether expected new shadow entry password field is locked (`!`/`*`) and whether aging defaults are asserted.

