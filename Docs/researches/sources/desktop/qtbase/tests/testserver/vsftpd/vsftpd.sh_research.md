# Research: sources/desktop/qtbase/tests/testserver/vsftpd/vsftpd.sh

Source group: `group-017458-aca5f4cb7a0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/testserver/vsftpd/.gitattributes`

**Purpose**
- Enforces consistent line endings and binary handling for this testserver fixture directory.

**Important symbols/config**
- `* text eol=lf`: normalize all files as text with LF endings.
- `*.gif -text`: treat GIFs as binary (no EOL conversion/diff text assumptions).

**Dependencies**
- Git attribute processing during checkout/commit.

**Integration role**
- Keeps container/VM shell/config files stable across platforms (important for boot scripts and service configs).
- Prevents corruption/noise for binary assets used in tests.

**Risks**
- Broad `* text` may still misclassify unusual non-`.gif` binaries if added later.
- Cross-platform contributors may see unexpected normalization if local Git settings conflict.

**Study notes**
- If additional binary fixtures are introduced, add explicit `-text` patterns.
- This file is small but critical for reproducible testserver behavior.

---

## `sources/desktop/qtbase/tests/testserver/vsftpd/vsftpd.sh`

**Purpose**
- Provision and start a deterministic `vsftpd` server plus FTP test corpus for Qt network tests (`QNetworkReply` FTP cases).

**Important symbols/configuration**
- `set -ex`: fail-fast + command tracing (useful in CI logs).
- Environment assumptions: `USER`, `PASS`, `TESTDATA`.
- User setup:
  - modifies existing `ftp` home: `usermod -d "/home/$USER/ftp/" ftp`
  - creates `ftptest` with password from `$PASS`.
- Config install: copies `vsftpd.conf` and `user_list` from `$TESTDATA` into `/etc/`.
- Debian init-script hotfix:
  - patches `/etc/init.d/vsftpd` to avoid known startup failure path.
- Test data population under `~/ftp`:
  - installs base fixture tree
  - adds `qtest/rfc3252.txt`, hardlink `rfc3252`, `nonASCII/`, `bigfile`, permission edge case, sticky upload dir.
- Service activation: `service vsftpd restart`.

**Dependencies**
- System tools/services: `usermod`, `useradd`, `chpasswd`, `sed`, `su`, `cp`, `ln`, `seq`, `xargs`, `chmod`, `service`, and installed `vsftpd`.
- Root privileges required for user/service and `/etc` modifications.
- Presence of test artifact `rfc3252.txt` in working dir before copy/remove step.

**Integration role**
- Acts as testserver bootstrap used by Qt’s FTP-related integration tests.
- Encodes specific filesystem/link/permission scenarios expected by:
  - `tst_QNetworkReply::getFromFtp_data()`
  - `tst_QNetworkReply::proxy_data()`
  - `tst_QNetworkReply::getErrors_data()`

**Risks**
- Destructive/system-level side effects (`/etc/init.d/vsftpd` patching, user home rewrites) can leak outside ephemeral test environments.
- Non-idempotent behavior risks:
  - repeated `useradd` may fail if user exists;
  - `bigfile` append uses `>>`, so reruns grow file indefinitely.
- Quoting and env coupling (`$USER`, `$PASS`, `$TESTDATA`) can break if unset/invalid.
- Assumes SysV init script path exists; may fail on systemd-only layouts.

**Study notes**
- Treat as environment-provisioning script intended for disposable CI/container images.
- For reliability, validate idempotency and add guards for existing users/files if reused outside one-shot setups.
- Debian bug workaround should be tracked for eventual removal when base image/package behavior changes.

