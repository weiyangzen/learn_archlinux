# Research: sources/base-system/openssh-portable/auth2-pubkeyfile.c

Source group: `group-004255-74f5e54585c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/auth2-pubkey.c`
- **Purpose:** Server-side SSH userauth handler for `publickey` and `publickey-hostbound-v00@openssh.com`; parses requests, validates algorithm/key, verifies signatures, and decides auth success.
- **Important symbols/config:** `userauth_pubkey`, `user_key_allowed`, `user_cert_trusted_ca`, `match_principals_file`, `match_principals_command`, `user_key_command_allowed2`; relies on `ServerOptions` fields like `pubkey_accepted_algos`, `ca_sign_algorithms`, `required_rsa_size`, `trusted_user_ca_keys`, `authorized_keys_*`, `authorized_principals_*`, `pubkey_auth_options`.
- **Dependencies:** Packet/KEX (`sshpkt_*`, `sshbuf`, `ssh->kex->session_id`, `initial_hostkey`), key ops (`sshkey_*`), monitor wrappers (`mm_user_key_allowed`, `mm_sshkey_verify`), auth option logic (`sshauthopt_*`, `auth_activate_options`), UID switching (`temporarily_use_uid`).
- **Integration role:** Core bridge between SSH transport/auth protocol (`auth2.c`) and key/principal policy evaluation (`auth2-pubkeyfile.c`), including cert CA trust and external command-based authorization.
- **Risks:** User-enumeration side channel in `PK_OK` query path is explicitly noted in code comments; command hooks (`AuthorizedKeysCommand`, `AuthorizedPrincipalsCommand`) are security-critical and depend on correct run-as user and quoting; strict hostbound check is fatal on mismatch.
- **Study notes:** Trace flow in order: parse packet → key sanity checks/replay-prevention (`auth2_key_already_used`) → allowed-key lookup → signature verify → SK presence/verification flags → option activation/merge failure handling.

## `sources/base-system/openssh-portable/auth2-pubkeyfile.c`
- **Purpose:** Parses and authorizes `authorized_keys` and `authorized_principals` entries, including per-line options and certificate-specific checks.
- **Important symbols/config:** `auth_authorise_keyopts`, `auth_check_authkey_line`, `auth_check_authkeys_file`, `auth_check_principals_line`, `auth_process_principals`, `auth_openkeyfile`, `auth_openprincipals`; `strict_modes` and option flags (`cert-authority`, principals, `from=`/source-address constraints, `valid_before`).
- **Dependencies:** `sshauthopt_parse/from_cert/merge`, key parsing (`sshkey_read`, `sshkey_cert_check_authority_now`), path safety (`safe_path_fd`), host/IP matching (`match_host_and_ip`, `addr_match_cidr_list`), auth debug log channel (`auth_debug_add`).
- **Integration role:** Called by `auth2-pubkey.c` for final policy gating after cryptographic verification; enforces file/line authorization semantics.
- **Risks:** Misparsed options or malformed lines can silently skip keys; `strict_modes` failures can deny expected keys; cert option merge conflicts reject auth.
- **Study notes:** Focus on two-stage cert logic in `auth_check_authkey_line`: CA key match + cert option authorization + principal policy override behavior (`cert_principals` vs username matching).

## `sources/base-system/openssh-portable/auth2.c`
- **Purpose:** Main SSHv2 authentication state machine and dispatcher for server-side userauth lifecycle.
- **Important symbols/config:** `do_authentication2`, `input_service_request`, `input_userauth_request`, `userauth_finish`, `auth2_setup_methods_lists`, `auth2_update_methods_lists`, `authmethods_get`; `options.max_authtries`, `options.auth_methods`, `options.use_pam`, root-login policy.
- **Dependencies:** Packet dispatch (`ssh_dispatch_*`), monitor calls (`mm_getpwnamallow`, PAM monitor functions), method modules (`method_pubkey`, `method_passwd`, etc.), KEX ext-info updates, digest for timing delay.
- **Integration role:** Orchestrates all auth methods, tracks attempts/failures, enforces `AuthenticationMethods` multi-step policies, and emits success/failure protocol packets.
- **Risks:** Method list misconfiguration can lock out auth (`No AuthenticationMethods left`); subtle timing/penalty behavior impacts brute-force resistance and UX; username/service change mid-session hard-disconnects.
- **Study notes:** Follow first-attempt initialization carefully; then inspect partial-success flow (`partial=1`) with multi-method auth and how `authctxt->postponed` short-circuits replies.

## `sources/base-system/openssh-portable/authfd.c`
- **Purpose:** Client-side API for speaking SSH agent protocol over UNIX socket (query identities, sign, add/remove keys, constraints, extensions).
- **Important symbols/config:** `ssh_get_authentication_socket*`, `ssh_request_reply`, `ssh_fetch_identitylist`, `ssh_agent_sign`, `ssh_add_identity_constrained`, `ssh_update_card`, `ssh_agent_bind_hostkey`, `ssh_agent_query_extensions`; limits `MAX_AGENT_IDENTITIES`, `MAX_AGENT_REPLY_LEN`.
- **Dependencies:** `SSH_AUTHSOCKET_ENV_NAME`, `sshbuf` framing/parsing, `sshkey` serialize/parse/check sigtype, `atomicio` I/O, authfd protocol constants from `authfd.h`.
- **Integration role:** Shared library layer used by client tooling (`ssh`, `ssh-add`, etc.) to control/use `ssh-agent` securely with protocol checks and constraint encoding.
- **Risks:** Agent socket trust boundary is local but high impact; malformed/oversized replies are bounded but still critical parser surface; algorithm mismatch handling (especially RSA sig type) is security-relevant.
- **Study notes:** Review request/reply framing and `decode_reply`; then inspect extension constraints (`restrict-destination`, associated certs) for modern agent policy behavior.

## `sources/base-system/openssh-portable/authfd.h`
- **Purpose:** Public interface and protocol constants for SSH agent client operations.
- **Important symbols/config:** `ssh_identitylist`, destination restriction structs (`dest_constraint_hop`, `dest_constraint`), function prototypes for socket/session/key management, message IDs (`SSH2_AGENTC_*`, `SSH_AGENTC_EXTENSION`, constraint flags).
- **Dependencies:** Forward decls of `sshbuf` and `sshkey`; consumed by `authfd.c` and callers.
- **Integration role:** Contract boundary for agent interactions across OpenSSH components.
- **Risks:** Constant/protocol drift would break interoperability; struct semantics (e.g., `key_is_ca`) must match encoder/decoder assumptions.
- **Study notes:** Keep this header aligned with protocol usage in `authfd.c`; useful anchor when tracing agent packet types.

## `sources/base-system/openssh-portable/authfile.c`
- **Purpose:** Key file loading/saving, permission checks, public key extraction, cert loading, key-file membership checks, and revocation checks.
- **Important symbols/config:** `sshkey_save_private`, `sshkey_perm_ok`, `sshkey_load_private*`, `sshkey_load_public`, `sshkey_load_cert`, `sshkey_load_private_cert`, `sshkey_in_file`, `sshkey_check_revoked`, `sshkey_advance_past_options`.
- **Dependencies:** `sshbuf` file blob I/O, `sshkey` parsers/serializers, KRL lookup (`ssh_krl_file_contains_key`), POSIX file APIs and permissions.
- **Integration role:** Shared utility layer for both client and server key material handling; server auth paths depend on `sshkey_in_file`/revocation routines.
- **Risks:** Permission logic is critical (private key exposure protection); fallback loading order (`file`, `.pub`, extract from private) can mask format issues; revocation path handles two formats (KRL and flat list) with different failure semantics.
- **Study notes:** Validate error-code paths (`SSH_ERR_*`) because many callers branch on specific codes (`NOT_FOUND`, `SYSTEM_ERROR`, `BAD_MAGIC`).

## `sources/base-system/openssh-portable/authfile.h`
- **Purpose:** Declarations for key-file and revocation helper APIs.
- **Important symbols/config:** Prototypes for private/public/cert load/save, permissions, file membership, revocation checks, options parsing helper.
- **Dependencies:** `sshkey`/`sshbuf` forward declarations; implemented in `authfile.c`.
- **Integration role:** Stable interface for key file operations used across authentication and key-management code.
- **Risks:** Header is older (`2020` tag) than several C files; mismatch risk if prototypes drift.
- **Study notes:** Quick compatibility check point when refactoring auth/key-loading internals.

## `sources/base-system/openssh-portable/bitmap.c`
- **Purpose:** Small dynamic bitmap implementation (set/test/clear bits, serialize/deserialize big-endian byte strings).
- **Important symbols/config:** `struct bitmap { d,len,top }`, `BITMAP_MAX (1<<24)`, `bitmap_set_bit`, `bitmap_clear_bit`, `bitmap_nbits`, `bitmap_to_string`, `bitmap_from_string`.
- **Dependencies:** `recallocarray`, basic libc memory/string ops.
- **Integration role:** Utility primitive for compact bit-vector state in higher-level code.
- **Risks:** Bound handling (`BITMAP_MAX`) and `top/len` invariants are correctness-sensitive; serialization endian/order logic is easy to misuse.
- **Study notes:** `retop()` is key to maintaining canonical top-word tracking; verify callers understand that `bitmap_nbits` returns MSB position, not allocated capacity.

## `sources/base-system/openssh-portable/bitmap.h`
- **Purpose:** API contract for bitmap utility.
- **Important symbols/config:** Opaque `struct bitmap` and public operations for lifecycle, bit ops, and string conversion.
- **Dependencies:** `sys/types.h` for `u_int/size_t`.
- **Integration role:** Enables use of bitmap internals without exposing layout.
- **Risks:** API has no explicit thread-safety guarantees; callers must avoid concurrent mutation.
- **Study notes:** Pair with `bitmap.c` for serialization semantics (big-endian byte string).

## `sources/base-system/openssh-portable/buildpkg.sh.in`
- **Purpose:** Shell-driven Solaris/SVR4/SVR5 packaging pipeline: fake-root install, generated pkg scripts/metadata, prototype creation, final `pkgmk/pkgtrans`.
- **Important symbols/config:** Tunables like `PKGNAME`, `SSHDUID/GID`, `SYSVINIT_*`, `REMOVE_FAKE_ROOT_WHEN_DONE`, `TEST_DIR`; local hook scripts (`pkg-*.local`); SMF vs SysV branching via `USE_SOLARIS_PROCESS_CONTRACTS`.
- **Dependencies:** Build outputs (`Makefile`, `config.h`, built `ssh`), system tools (`pkgproto`, `pkgmk`, `pkgtrans`, `groupadd/useradd/passwd`, `svcadm/svccfg`), awk/perl/sed.
- **Integration role:** Distribution/packaging glue, not runtime auth logic; turns compiled OpenSSH into installable system package with service scripts and install-time prompts.
- **Risks:** Runs many privileged operations; heavy string interpolation and generated scripts are fragile; test/install mode branching can diverge behavior; legacy platform assumptions.
- **Study notes:** Read as a generator of `preinstall/postinstall/request/prototype` artifacts; verify hook scripts and `TEST_DIR` usage before reuse in modern CI.

## `sources/base-system/openssh-portable/canohost.c`
- **Purpose:** Socket endpoint canonicalization helpers (local/peer IP, name, port) with IPv4-mapped-IPv6 normalization.
- **Important symbols/config:** `get_peer_ipaddr`, `get_local_ipaddr`, `get_local_name`, `get_peer_port`, `get_local_port`, helper `ipv64_normalise_mapped`.
- **Dependencies:** Socket syscalls (`getpeername`, `getsockname`), `getnameinfo`, hostname APIs, logging helpers.
- **Integration role:** Common networking identity utility used by auth logging/policy checks (e.g., host/IP restrictions in key options).
- **Risks:** Name resolution behavior (`NI_NAMEREQD`) can fail and fallback; non-INET sockets map to limited semantics (port 0/UNKNOWN); platform IPv6 quirks handled explicitly.
- **Study notes:** Important for interpreting audit logs and `from=` checks because host/IP strings originate here or adjacent wrappers.

## `sources/base-system/openssh-portable/canohost.h`
- **Purpose:** Public declarations for socket/host canonicalization helpers.
- **Important symbols/config:** Prototypes for peer/local IP/port/name plus `ipv64_normalise_mapped`.
- **Dependencies:** Consumers provide socket fd; struct types for normalization function.
- **Integration role:** Thin API boundary used by auth/session/networking modules.
- **Risks:** Header layout places `ipv64_normalise_mapped` after `#endif`; legal C but unusual style that can surprise maintainers.
- **Study notes:** Keep include ordering in mind when checking portability warnings around `sockaddr_storage`/`socklen_t`.

## `sources/base-system/openssh-portable/chacha.c`
- **Purpose:** Reference-style ChaCha stream cipher core (key setup, IV/counter setup, encrypt/XOR keystream).
- **Important symbols/config:** `chacha_keysetup`, `chacha_ivsetup`, `chacha_encrypt_bytes`; constants `sigma/tau`; 20-round core via `QUARTERROUND`.
- **Dependencies:** `chacha.h` context layout; basic fixed-width-ish types and macros.
- **Integration role:** Low-level crypto primitive used by higher-level cipher constructions elsewhere in OpenSSH.
- **Risks:** Cryptographic code is sensitive to any refactor/macro mistake; counter wrap comment notes caller responsibility for nonce-byte limits; supports 128-bit key path though 256-bit is recommended.
- **Study notes:** Verify byte-order macros and partial-block path (`bytes < 64`) when auditing for correctness or constant-time concerns.

## `sources/base-system/openssh-portable/chacha.h`
- **Purpose:** Public ChaCha context definition and API.
- **Important symbols/config:** `struct chacha_ctx { input[16] }`, constants (`CHACHA_NONCELEN`, `CHACHA_BLOCKLEN`, etc.), function prototypes with bounded attributes.
- **Dependencies:** Consumed by cipher callers and `chacha.c`.
- **Integration role:** Declares primitive contract for stream operation and buffer sizing.
- **Risks:** Attribute/compiler support differences may affect warnings/static analysis; callers must supply correct nonce/counter sizes.
- **Study notes:** Treat as low-level primitive API; actual protocol-safe usage depends on nonce/counter management in higher layers.

