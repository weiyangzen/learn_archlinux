# Research: sources/base-system/cryptsetup/tokens/ssh/libcryptsetup-token-ssh.c

Source group: `group-001303-ea6eedf5edd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/cryptsetup/tokens/ssh/cryptsetup-ssh.c`
- **Purpose:** CLI helper (`cryptsetup-ssh`) that adds an experimental LUKS2 token of type `ssh` to an existing device/keyslot.
- **Important symbols/config:**
  - `TOKEN_NAME` = `"ssh"`; token JSON includes `type`, `keyslots`, `ssh_server`, `ssh_user`, `ssh_path`, `ssh_keypath`.
  - `token_add(...)` initializes `crypt_device`, loads LUKS2, writes token JSON (`crypt_token_json_set`), and assigns token to a keyslot (`crypt_token_assign_keyslot`).
  - `get_keyslot_for_passphrase(...)` auto-detects keyslot by SSH-fetching passphrase and calling `crypt_activate_by_passphrase(..., CRYPT_ANY_SLOT, ...)`.
  - CLI options via `argp`: SSH endpoint/user/path/key path, optional external token plugin directory, keyslot, verbosity/debug flags.
- **Dependencies:** `libcryptsetup`, `json-c`, `libssh` (indirect via `ssh-utils`), GNU `argp`, and cryptsetup internal tool helpers (`tools_get_key`, i18n/logging).
- **Integration role:** “provisioning side” tool; writes token metadata that the runtime token plugin (`libcryptsetup-token-ssh.so`) later consumes.
- **Risks/edge cases:**
  - Explicitly stores SSH metadata in plaintext in LUKS2 header (documented).
  - `--key-slot` uses `atoi` (no robust validation of malformed/negative input here).
  - `get_keyslot_for_passphrase` uses recursive retry when key import fails due to protected key; repeated failures could recurse multiple times.
  - Relies on SSH-retrieved file content as exact passphrase bytes; formatting/newline mismatches can break unlock.
- **Study notes:** Read alongside `libcryptsetup-token-ssh.c` to map JSON schema producer/consumer symmetry and expected error flows (`-EAGAIN` for PIN retry vs hard fail).

### `sources/base-system/cryptsetup/tokens/ssh/libcryptsetup-token-ssh.c`
- **Purpose:** External LUKS2 token handler library implementing token API callbacks for `ssh`.
- **Important symbols/config:**
  - Exported token API: `cryptsetup_token_version`, `cryptsetup_token_open_pin`, `cryptsetup_token_open`, `cryptsetup_token_dump`, `cryptsetup_token_validate`, `cryptsetup_token_buffer_free`.
  - Token schema expectations in validator: string fields `ssh_server`, `ssh_user`, `ssh_path`, `ssh_keypath`.
  - `cryptsetup_token_open_pin(...)` parses token JSON, imports SSH key (optionally with PIN), authenticates, downloads remote passphrase.
  - Returns `-EAGAIN` when key is password-protected but no/invalid PIN (signals caller to reprompt).
- **Dependencies:** `libcryptsetup` token ABI, `json-c`, `libssh`, shared SSH helpers in `ssh-utils.c`.
- **Integration role:** “runtime unlock side” plugin loaded by cryptsetup external token mechanism; converts token metadata + optional PIN into a passphrase buffer.
- **Risks/edge cases:**
  - Missing JSON fields are validated in `cryptsetup_token_validate`, but `open_pin` does not re-check `json_object_object_get_ex` return values before `json_object_get_string`.
  - Most SSH/auth/download failures collapse to `-EINVAL`, reducing diagnosability upstream.
  - Security depends on host key trust and remote file integrity, not just token metadata correctness.
- **Study notes:** Compare return-code semantics (`-EAGAIN` vs `-EINVAL`) with cryptsetup caller behavior to understand UX for PIN prompts.

### `sources/base-system/cryptsetup/tokens/ssh/meson.build`
- **Purpose:** Build/install wiring for both SSH token plugin shared library and `cryptsetup-ssh` helper executable.
- **Important symbols/config:**
  - Guarded by Meson option `ssh-token`.
  - Plugin shared library `cryptsetup-token-ssh` builds only when `not enable_static`; installs into `luks2_external_tokens_path`.
  - CLI executable `cryptsetup-ssh` always built under `ssh-token`; installs to `sbindir`.
  - Uses `lib_ssh_token_files` and `src_ssh_token_files` in addition to local sources.
- **Dependencies:** `jsonc`, `libssh` for both targets; CLI also links `argp`, `passwdqc`, `popt`, `pwquality`; both link `libcryptsetup`.
- **Integration role:** Enables deployable external token module + companion provisioning tool as optional feature.
- **Risks/edge cases:**
  - Static-only builds skip plugin shared object (external token path/load behavior may differ from expectations).
  - Runtime depends on correct install location (`luks2_external_tokens_path`) or explicit external token path override.
- **Study notes:** Check top-level Meson options/defaults for `ssh-token`, `enable_static`, and token search path to understand packaging behavior.

### `sources/base-system/cryptsetup/tokens/ssh/ssh-utils.c`
- **Purpose:** Shared SSH/SFTP utility layer used by both CLI provisioning tool and runtime token plugin.
- **Important symbols/config:**
  - `KEYFILE_LENGTH_MAX` = `8192` hard cap on remote keyfile bytes.
  - `sshplugin_session_init(...)`: sets host/user/port 22, connects, verifies known host (`ssh_session_is_known_server`/`ssh_is_server_known`), primes auth methods.
  - `sshplugin_public_key_auth(...)`: checks `SSH_AUTH_METHOD_PUBLICKEY`, then try+perform pubkey auth.
  - `sshplugin_download_password(...)`: opens SFTP file, reads exactly `min(file_size, 8192)` bytes into allocated buffer.
- **Dependencies:** `libssh` + SFTP APIs, `libcryptsetup` logging/error surface, NLS macros.
- **Integration role:** Common transport/auth/password-fetch primitives; centralizes network behavior and logging.
- **Risks/edge cases:**
  - Requires host key already trusted; unknown host fails (no TOFU/prompt path here).
  - Reads exact file size bytes without trimming newline; remote file formatting must match passphrase exactly.
  - For oversized files, truncates to 8192 bytes; potential silent mismatch with intended secret.
  - Generic `-EINVAL` mapping on many failures reduces differentiated handling.
- **Study notes:** This file defines the operational security boundary (SSH trust, auth method, remote file read semantics).

### `sources/base-system/cryptsetup/tokens/ssh/ssh-utils.h`
- **Purpose:** Public interface for SSH helper functions shared across plugin/tool C units.
- **Important symbols/config:** Prototypes for `sshplugin_download_password`, `sshplugin_session_init`, `sshplugin_public_key_auth`; includes libssh/libcryptsetup types.
- **Dependencies:** Header-level coupling to `libssh` (`ssh_session`, `ssh_key`) and `libcryptsetup` (`struct crypt_device`).
- **Integration role:** Keeps caller code (`cryptsetup-ssh.c`, `libcryptsetup-token-ssh.c`) decoupled from libssh implementation details.
- **Risks/edge cases:** Minimal by itself; ABI assumptions come from callers expecting specific return conventions (`0` success, negative error).
- **Study notes:** Use as quick map of SSH helper surface before diving into behavior in `ssh-utils.c`.

