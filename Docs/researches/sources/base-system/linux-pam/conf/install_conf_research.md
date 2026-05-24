# Research: sources/base-system/linux-pam/conf/install_conf

Source group: `group-003690-6ba1c4234ac4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/conf/install_conf`
- **Purpose**: Interactive installer helper for `pam.conf`; decides whether to copy local `./pam.conf` to target `"$FAKEROOT$CONFIGED/pam.conf"`.
- **Important symbols/config**:
  - `CONFILE`: destination config path.
  - `IGNORE_AGE=./.ignore_age`: sentinel to suppress future age/update prompts.
  - `CONF=./pam.conf`: source template.
  - Uses `-nt` timestamp check to detect newer source.
- **Dependencies**: POSIX shell + `test`, `cp`, `touch`, `read`, `echo`; relies on env vars `FAKEROOT` and `CONFIGED`.
- **Integration role**: Install-time config gate for Linux-PAM packaging flow; preserves local config unless user opts in.
- **Risks**:
  - Interactive prompt blocks unattended/CI installs.
  - `cp $CONF $CONFILE` is unquoted (word-splitting/path edge cases).
  - Creating `.ignore_age` on any “no” permanently suppresses update prompts until removed.
  - `WRITE=overwrite` is set but unused (dead state).
- **Study notes**: Behavior is “default no”; only explicit `y` copies.

### `sources/base-system/linux-pam/conf/md5itall`
- **Purpose**: Integrity/change tracker: computes MD5 for files listed in `../.filelist`, diffs against previous run, stores new baseline.
- **Important symbols/config**:
  - `MD5SUM=md5sum`, `CHKFILE1=./.md5sum`, `CHKFILE2=./.md5sum-new`.
  - Runs `(cd ../.. ; md5sum $x)` per listed file.
  - Prints diff output when prior baseline exists.
- **Dependencies**: Bash, `which`, `md5sum`, `diff`, `mv`, `chmod`, `cat`, subshell `cd`.
- **Integration role**: Likely used by `make check`/maintainer workflow to detect source drift in distribution files.
- **Risks**:
  - MD5 is weak cryptographically (fine for accidental-change detection, not trust/security).
  - Backtick loop + unquoted file tokens breaks on spaces/special chars.
  - Command presence check is brittle (`-x "$MD5SUM"` tests local path, then falls back to `which`).
- **Study notes**: Baseline is rewritten each run and locked to mode `400`.

### `sources/base-system/linux-pam/conf/pam.conf`
- **Purpose**: Sample/global `/etc/pam.conf` mapping many services to PAM stacks.
- **Important symbols/config**:
  - Format: `service  type  control-flag  module  [args]`.
  - Heavy use of `pam_unix.so`; password lines include `shadow md5 use_authtok`.
  - `ftp` stack uses `pam_listfile.so` with `/etc/ftpusers` and `pam_shells.so`.
  - `login` includes `pam_securetty`, `pam_time`, `pam_group`, session via `pam_unix`.
  - Catch-all `other` service defaults to deny (`pam_deny.so`) with `pam_warn.so`.
- **Dependencies**: PAM core + module `.so` files (`pam_unix`, `pam_securetty`, `pam_time`, `pam_limits`, `pam_rhosts_auth`, etc.) and policy files like `/etc/ftpusers`.
- **Integration role**: Central auth policy consumed by PAM-enabled programs (`login`, `su`, `passwd`, `xdm`, legacy network services, etc.); template installed by `install_conf`.
- **Risks**:
  - Contains legacy/weak patterns (`md5` password hashing option, `pam_rhosts_auth`, legacy `r*`/`rexec` services).
  - Strict `su` wheel requirement may lock non-wheel admin flows if not coordinated.
  - Service coverage is old-style monolithic `pam.conf`; modern systems often prefer per-service `/etc/pam.d/*`.
- **Study notes**: Good for understanding historical PAM defaults and control-flag semantics (`required`, `requisite`, `sufficient`, `optional`).

