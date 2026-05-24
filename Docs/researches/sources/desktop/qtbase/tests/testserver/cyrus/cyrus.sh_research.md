# Research: sources/desktop/qtbase/tests/testserver/cyrus/cyrus.sh

Source group: `group-017450-87437b9d6d85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/testserver/cyrus/cyrus.sh`

**Purpose**
Configures and restarts a Cyrus IMAP test server for Qt test infrastructure, enabling TLS and IMAPS before tests run.

**Important symbols / configuration**
- Appends to `/etc/imapd.conf`:
  - `tls_cert_file: /home/qt-test-server/ssl-certs/qt-test-server-cert.pem`
  - `tls_key_file: /home/qt-test-server/ssl-certs/private/qt-test-server-key.pem`
- `chmod +3 /home/qt-test-server/ssl-certs/private/` adjusts permissions on the private key directory.
- `mkdir -m 007 -p /run/cyrus/proc` ensures Cyrus runtime proc dir exists with restrictive mode.
- `sed -i 's/#imaps\t\tcmd="imapd/imaps\t\tcmd="imapd/' /etc/cyrus.conf` appears to uncomment/enable IMAPS in Cyrus service config.
- `service cyrus-imapd restart` applies changes.

**Dependencies**
- Runtime tools: `bash`, `echo`, `chmod`, `mkdir`, `sed`, `service`.
- System files/services: `/etc/imapd.conf`, `/etc/cyrus.conf`, `cyrus-imapd`.
- Certificate/key files under `/home/qt-test-server/ssl-certs/`.

**Integration role**
This is a bootstrap step in Qt’s `testserver/cyrus` path, preparing a local IMAP-over-TLS endpoint used by network/mail-related tests.

**Risks**
- Non-idempotent appends (`>>`) can duplicate TLS entries on repeated runs.
- Permission broadening via `chmod +3` on private key directory may be overly permissive.
- `sed` pattern is fragile to formatting differences in `cyrus.conf`.
- Hardcoded absolute paths require matching test-server layout.

**Study notes**
- Verify actual resulting permissions and whether `+3` is intentional.
- Check whether duplicate keys in `imapd.conf` are tolerated by Cyrus.
- Confirm the IMAPS line format in target distro’s default `cyrus.conf`.

