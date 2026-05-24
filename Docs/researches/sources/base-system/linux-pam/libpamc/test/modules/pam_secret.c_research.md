# Research: sources/base-system/linux-pam/libpamc/test/modules/pam_secret.c

Source group: `group-003712-2998272e7bb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/libpamc/test/modules/pam_secret.c`

### Purpose
Sample Linux-PAM test module demonstrating binary-prompt (`PAM_BINARY_PROMPT`) authentication with a two-step challenge/response handshake and resumable state across `PAM_INCOMPLETE` conversation cycles.

### Important Symbols and Configuration
- `struct ps_state_s`: persistent auth state (`state`, `retval`, user/secret/cookies, current binary prompt/reply).
- State constants:
  - `PS_STATE_INIT`, `PS_STATE_PROMPT1`, `PS_STATE_PROMPT2`, `PS_STATE_DEAD`.
- PAM data key and agent identifiers:
  - `PS_STATE_ID` (`"PAM_SECRET__STATE"`), `PS_AGENT_ID` (`"secret@here"`).
- Secret lookup format:
  - `SECRET_FILE_FORMAT "%s/.secret@here"` in target user home directory.
- Session env export:
  - `AUTH_SESSION_TICKET=` plus derived digest in `pam_sm_setcred`.
- Digest command:
  - `COMMAND_FORMAT "/bin/echo -n '%s|%s|%s'|/usr/bin/md5sum -"` (explicitly marked insecure in comments).

### Dependencies
- PAM module API: `pam_sm_authenticate`, `pam_sm_setcred`, `pam_get_item`, `pam_get_data`, `pam_set_data`, `pam_putenv`.
- PAM client binary-prompt helpers/macros from `<security/pam_client.h>` (`pamc_bp_t`, `PAM_BP_*`).
- System/user data: `getpwnam`, per-user secret file in home.
- Randomness: `/dev/urandom` for cookies.
- External process dependency: `/usr/bin/md5sum` via `popen`.

### Integration Role
- Implements module-side half of a custom secret agent protocol:
  - Prompt1 sends `secret@here/ruser@rhost|server_cookie`.
  - Expects reply containing sequence id and `client_cookie`.
  - Prompt2 sends sequence id plus digest of `client_cookie|server_cookie|secret`.
  - Verifies peer digest of `secret|server_cookie|client_cookie`.
- Stores intermediate state with `pam_set_data` to support event-driven convo retries (`PAM_CONV_AGAIN` -> `PAM_INCOMPLETE`).
- On successful auth, `pam_sm_setcred` derives and exports `AUTH_SESSION_TICKET` for downstream modules/app logic.

### Risks and Weaknesses
- Security is intentionally weak (commented by author):
  - Shell command digesting leaks secrets via process args and is injection-prone.
  - Uses MD5 (obsolete/insecure).
- `generate_cookie` reads from `/dev/urandom` without checking `read` return value.
- Secret file parsing is simplistic; no file-permission/ownership checks.
- Potential sensitive data exposure in debug logs (`D(...)` includes secrets/cookies).
- Protocol and binary prompt format are custom/test-oriented, not hardened production auth.

### Study Notes
- Good reference for PAM module state persistence and binary prompt flow control.
- Demonstrates careful cleanup path via `clean_data` and `PAM_BP_RENEW`.
- Useful for understanding how `pam_sm_authenticate` and `pam_sm_setcred` can coordinate through shared module data.
- Treat as test/example code, not production security design.

