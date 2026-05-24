# Research: sources/desktop/qtbase/tests/testserver/vsftpd/testdata/vsftpd.user_list

Source group: `group-017459-a314b8e6ee59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/testserver/vsftpd/testdata/vsftpd.conf`

- **Purpose**: Test fixture config for a `vsftpd` instance under QtBase test server data. It appears designed to enable broad FTP behavior (auth modes, writes, ASCII mode, recursive listing) so tests can exercise many protocol paths.
- **Important symbols/configuration**:
  - `anonymous_enable=YES`, `local_enable=YES`: both anonymous and local logins allowed.
  - `write_enable=YES`, `anon_upload_enable=YES`, `anon_mkdir_write_enable=YES`, `anon_other_write_enable=YES`: write operations enabled, including anonymous writes.
  - `anon_world_readable_only=YES`: keeps anonymous access limited to world-readable files.
  - `local_umask=022`, `anon_umask=022`: uploaded/created file mode defaults.
  - `ascii_upload_enable=YES`, `ascii_download_enable=YES`: explicitly enables ASCII transfer transformations.
  - `ls_recurse_enable=YES`: enables recursive `LIST -R`.
  - `listen=YES`: standalone server mode.
  - `use_sendfile=NO`: disables `sendfile()` path for testing behavior/perf differences.
  - `userlist_enable=YES`, `pam_service_name=vsftpd`, `tcp_wrappers=YES`: user filtering and host/PAM integration hooks active.
  - SSL/SFTP-related lines are present but commented out.
- **Dependencies**:
  - `vsftpd` daemon and its parser for these directives.
  - PAM stack entry matching `pam_service_name=vsftpd`.
  - User list file behavior depends on companion `vsftpd.user_list` and default vsftpd userlist semantics.
  - Network test environment that can start/stop a listening FTP server.
- **Integration role**:
  - Serves as deterministic server-side config input in test infrastructure (`tests/testserver/...`).
  - Likely paired with scripted setup and the `vsftpd.user_list` fixture to validate client/server behavior against known server policy.
- **Risks**:
  - Insecure for non-test use: anonymous + write access, recursive listing, ASCII mode enabled.
  - Behavior can vary across distro `vsftpd` defaults/PAM/tcp_wrappers setup, creating test portability variance.
  - `userlist_enable=YES` without explicit `userlist_deny` relies on default deny semantics.
- **Study notes**:
  - Treat this as intentionally permissive test config, not production guidance.
  - When debugging failures, compare effective runtime defaults (especially `userlist_deny`, PAM files, wrapper rules) against assumptions in tests.

### FILE: `sources/desktop/qtbase/tests/testserver/vsftpd/testdata/vsftpd.user_list`

- **Purpose**: Fixture user list for `vsftpd` user filtering; primarily a deny-list of privileged/system accounts.
- **Important symbols/configuration**:
  - Contains classic system users (`root`, `daemon`, `nobody`, etc.).
  - Header comments document critical mode switch:
    - `userlist_deny=YES` (vsftpd default): listed users are denied pre-password.
    - `userlist_deny=NO`: only listed users are allowed.
- **Dependencies**:
  - Activated by `userlist_enable=YES` in `vsftpd.conf`.
  - Also interacts conceptually with PAM and default `/etc/vsftpd.ftpusers` checks (as noted in comments).
- **Integration role**:
  - Provides deterministic account filtering policy for FTP auth-related tests.
  - Helps ensure privileged/system accounts are not accepted during test logins under default deny mode.
- **Risks**:
  - If `userlist_deny` is changed elsewhere, semantics invert and test expectations may break.
  - Environment-specific PAM/ftpusers policies may overlap and mask whether this file is the deciding factor.
- **Study notes**:
  - When analyzing auth test outcomes, verify effective `userlist_deny` and PAM config first.
  - Keep this fixture aligned with expected security posture in tests (deny system accounts by default).

