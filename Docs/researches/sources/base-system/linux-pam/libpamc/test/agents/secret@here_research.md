# Research: sources/base-system/linux-pam/libpamc/test/agents/secret@here

Source group: `group-003711-68cd17e813c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/libpamc/test/agents/secret@here`

**Purpose**
- Test/demo PAM authentication agent (`secret@here`) for a shared-secret handshake.
- Designed to work with `pam_secret.so` (not in this file) and exchange binary prompt packets with libpamc-style client/server flow.
- Implements mutual-auth style checks, but explicitly allows server-side policy to ignore failures (per file header comment).

**Important Symbols / Configuration**
- Global state:
- `%state`: tracks in-flight auth sessions keyed by per-request key.
- `$default_key`, `$next_key`: request/session key management (`$next_key` starts at PID `$$`).
- `$debug`: enabled by any CLI arg; logs protocol internals to `STDERR`.
- Packet controls used in loop:
- `0x02`: agent selection request (`HandleAgentSelection`).
- `0x01`: continuation request (`HandleContinuation`).
- `0x03`: auth reply digest.
- `0x04`: error/failure packet.
- `0`: EOF/no packet.
- `HandleAgentSelection($data)`:
- Expects `agent/payload`; agent must be exactly `secret@here`.
- Payload format: `<identifier>|<server_cookie_hex>`.
- Looks up local shared secret by identifier; if missing, uses random fake secret (prevents direct oracle leak).
- Stores `local_cookie|remote_cookie|shared_secret` in `%state`; returns `<key>|<local_cookie>`.
- `HandleContinuation($data)`:
- Expects `<key>|<server_digest>`.
- Verifies expected digest from saved state.
- On mismatch: returns fake digest (`CreateDigest($expected_digest . $data . GetRandom())`).
- On match: returns agent digest `CreateDigest(shared_secret|remote_cookie|local_cookie)`.
- Notes a derived session ticket is computed but only logged (`FIXME`, not exported).
- Local secret source:
- `~/.secret@here` with lines `identifier secret`.
- Digest and randomness:
- `CreateDigest` shells out to `/usr/bin/md5sum -`.
- `GetRandom` reads 16 random bytes from `/dev/urandom`, hex-encodes 32 chars.

**Dependencies**
- Perl core features plus `IPC::Open2`.
- External executable hard dependency: `/usr/bin/md5sum`.
- Linux device dependency: `/dev/urandom` (fallback path is weak/buggy formatting).
- User home resolution via `getpwuid($<)` for secret file path.

**Integration Role**
- Acts as a test agent executable under `libpamc/test/agents`.
- Reads binary protocol frames from `STDIN`, writes framed replies to `STDOUT`.
- Intended for PAM client/server test exchanges where agent selection and continuation are protocol phases.

**Risks / Weaknesses**
- Uses MD5 for authentication digesting (cryptographically weak by modern standards).
- Secrets file is plaintext in user home (`~/.secret@here`); no permission checks enforced here.
- `CreateDigest` repeatedly spawns `md5sum` subprocesses (performance and portability concerns).
- Potential protocol robustness gaps:
- Broken packet handling returns `-1` control, which main loop treats as unrecognized and replies `0x04`.
- Strict single-use state; retries/out-of-order continuation are rejected.
- `GetRandom` non-`/dev/urandom` fallback appears incorrect (`return` with format string + list), likely not returning intended formatted random token.
- `FIXME` items indicate missing UX/security plumbing (no user warning on fake server; no exported session key/ticket env).

**Study Notes**
- Good file to understand libpamc binary prompt framing (`pack/unpack("N C ...")`) and simple challenge-response sequencing.
- Compare with `pam_secret.so` to confirm exact digest contract and failure semantics.
- If modernizing: replace MD5, avoid shelling out for hash, enforce secret-file permissions, and implement session-ticket export path noted in comments.

