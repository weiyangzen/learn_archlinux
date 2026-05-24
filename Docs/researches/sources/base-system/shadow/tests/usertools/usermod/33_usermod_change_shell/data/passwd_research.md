# Research: sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/data/passwd

Source group: `group-008145-acca899bea4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/data/passwd`

**Purpose**
- Static fixture representing an `/etc/passwd` database snapshot for `usermod` test case `33_usermod_change_shell`.
- Provides baseline account state before the test mutates a user shell.

**Important Symbols / Configuration**
- Standard passwd schema per line: `name:passwd:uid:gid:gecos:home:shell`.
- Key test subject appears to be `foo:x:1000:1000::/home/foo:/bin/bash` (non-system user with interactive shell).
- Includes diverse shell values across accounts:
  - `/bin/bash`, `/bin/sh` (interactive)
  - `/bin/false` (service account style)
  - `/bin/sync` (special-purpose)
- Contains typical system users (`root`, `daemon`, `www-data`, `nobody`, etc.) to resemble a realistic passwd file and preserve parser/selection behavior in multi-user context.

**Dependencies**
- Consumed by Shadow test harness for `usermod` tooling.
- Depends on libc/passwd-style parsing expectations (colon-separated 7 fields).
- Likely paired with other fixture files in the same test directory (e.g., group/shadow, expected output) though not shown here.

**Integration Role**
- Acts as input state for validating shell-change logic in `usermod`:
  - correct account targeting (`foo`)
  - correct field replacement (7th field only)
  - non-target account preservation.

**Risks / Edge Concerns**
- Hard-coded UIDs/GIDs and account set may make tests environment-assumptive if combined with external system data.
- If test expectations assume exact ordering, any fixture reordering can cause false failures.
- Shell path assumptions (`/bin/bash`, `/bin/sh`) may be distro-sensitive if validation checks installed shells.

**Study Notes**
- For shell-change behavior, focus diff analysis on `foo` line’s final field.
- Verify whether the test enforces shell validity (`/etc/shells`) or only raw field mutation.
- Check neighboring test artifacts for expected output and command flags to understand acceptance criteria (allowed/disallowed shell transitions).

