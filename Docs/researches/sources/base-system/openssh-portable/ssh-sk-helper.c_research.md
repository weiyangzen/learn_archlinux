# Research: sources/base-system/openssh-portable/ssh-sk-helper.c

Source group: `group-004270-25497575740c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/ssh-sk-helper.c`
- **Purpose:** Small helper binary that isolates FIDO/security-key middleware operations (`sign`, `enroll`, `load resident`) from `ssh-agent` address space.
- **Important symbols/config:** `SSH_SK_HELPER_VERSION` protocol check, message types `SSH_SK_HELPER_{SIGN,ENROLL,LOAD_RESIDENT,ERROR}`, `ENABLE_SK` compile gate, `reply_error()`, `process_sign()`, `process_enroll()`, `process_load_resident()`.
- **Dependencies:** `sshbuf` message framing/parsing, `ssh_msg_recv/send`, `sshkey` (de)serialization, `sshsk_*` APIs, secure memory cleanup (`freezero`), logging/fatal helpers.
- **Integration role:** IPC endpoint for higher-level OpenSSH components that need SK operations while reducing blast radius of untrusted provider/library behavior.
- **Risks:** Heavy use of `fatal()` on parse/protocol errors means malformed input can hard-fail helper; protocol-version mismatch handling is strict; provider strings and key payload correctness are critical for interoperability.
- **Study notes:** FD rearrangement (`dup` stdin/stdout then sanitize stdfds) is a core hardening pattern; empty string normalization (`null_empty`) affects optional fields (`pin`, `device`, `userid`).

## `sources/base-system/openssh-portable/ssh-sk.c`
- **Purpose:** Core SK/FIDO middleware adapter: loads provider, performs enroll/sign/resident-key load, converts middleware structs into OpenSSH key/signature formats.
- **Important symbols/config:** `struct sshsk_provider`, `sshsk_open()`, `sshsk_enroll()`, `sshsk_sign()`, `sshsk_load_resident()`, `skerr_to_ssherr()`, `make_options()`, `fill_attestation_blob()`, compile gates `ENABLE_SK`, `ENABLE_SK_INTERNAL`, `WITH_OPENSSL`.
- **Dependencies:** Dynamic loading (`dlopen/dlsym`), `sk-api.h` provider ABI, `sshkey`, `sshbuf`, OpenSSL ECC path for ECDSA-SK assembly/signature shaping, built-in internal provider hooks.
- **Integration role:** Single translation layer between OpenSSH auth/key code and either internal SK backend or external provider shared libraries.
- **Risks:** Provider ABI/version mismatch failures; error mapping is lossy (`SSH_SK_ERR_GENERAL` -> generic format error); strict assumptions on response field validity and key sizes; dynamic library trust boundary is sensitive.
- **Study notes:** Attestation blob format (`ssh-sk-attest-v01`) and resident-key filtering (`application` starts with `ssh:`) are key behavior points to trace in end-to-end auth flows.

## `sources/base-system/openssh-portable/ssh-sk.h`
- **Purpose:** Public interface for SK helper protocol constants and SK operation APIs.
- **Important symbols/config:** `SSH_SK_HELPER_VERSION` (`5`), helper message IDs, `struct sshsk_resident_key`, prototypes for `sshsk_enroll/sign/load_resident/free_resident_keys`.
- **Dependencies:** Forward declarations for `sshbuf`, `sshkey`, `sk_option`.
- **Integration role:** Contract header shared by helper/client code paths; version macro coordinates IPC compatibility.
- **Risks:** Protocol changes require synchronized version bump and counterpart updates; mismatch breaks helper communication.
- **Study notes:** Header comments clarify enrollment challenge behavior and attestation output semantics.

## `sources/base-system/openssh-portable/ssh.1`
- **Purpose:** User-facing `ssh(1)` manual covering CLI syntax, options, auth methods, forwarding, environment, files, and standards.
- **Important symbols/config:** Documents options corresponding to `ssh.c` parsing (`-J`, `-O`, `-Q`, `-W`, forwarding flags, verbosity, etc.) and config-key cross-references to `ssh_config(5)`.
- **Dependencies:** Reflects behavior of client implementation plus related tools (`ssh-agent`, `ssh-keygen`, `sshd`, etc.).
- **Integration role:** Normative operational documentation for runtime behavior and supported user workflows.
- **Risks:** Doc/implementation drift is possible; this page appears newer than some code files, so feature availability should be validated against build version.
- **Study notes:** Security caveats for agent/X11 forwarding and host-key verification guidance are especially relevant for safe defaults.

## `sources/base-system/openssh-portable/ssh.c`
- **Purpose:** Main OpenSSH client program entry and control flow: parse args/config, resolve/canonicalize host, connect, authenticate, set up session/forwarding/mux lifecycle.
- **Important symbols/config:** Global `Options options`, `main()`, `process_config_files()`, resolution helpers (`resolve_host`, `resolve_canonicalize`), forwarding setup (`ssh_init_forwarding`), session startup (`ssh_session2`), identity loading (`load_public_identity_files`).
- **Dependencies:** Broad internal stack (`readconf`, `packet`, `channels`, `sshconnect`, `clientloop`, `kex`, `authfd`, optional PKCS#11/OpenSSL).
- **Integration role:** Central orchestrator gluing config semantics, transport, auth identities, forwarding, multiplexing, and interactive/non-interactive session behavior.
- **Risks:** Complex option interactions (`ProxyJump` vs `ProxyCommand`, `ControlPersist`, `ExitOnForwardFailure`, tty allocation rules) can cause subtle regressions; many fatal exits on invalid combos; environment/token expansion paths are security-sensitive.
- **Study notes:** Two-pass config parsing plus hostname canonicalization is critical to understand matching behavior; `-Q` query mode exits early and bypasses normal connection flow.

## `sources/base-system/openssh-portable/ssh.h`
- **Purpose:** Core SSH-wide constants and limits used by client/server components.
- **Important symbols/config:** `SSH_DEFAULT_PORT`, `SSH_MAX_IDENTITY_FILES`, `SSH_MAX_CERTIFICATE_FILES`, environment variable names (`SSH_AUTH_SOCK`, `SSH_ASKPASS*`), banner/listen limits.
- **Dependencies:** Included broadly across codebase.
- **Integration role:** Shared compile-time contract for defaults/limits referenced directly by `ssh.c` and related modules.
- **Risks:** Changing limits/defaults has cross-module behavior and memory/performance implications.
- **Study notes:** `SSH_ESCAPECHAR_NONE` constant ties directly to CLI/config escape handling.

## `sources/base-system/openssh-portable/ssh2.h`
- **Purpose:** SSHv2 protocol constants: packet number ranges, message IDs, disconnect/open failure codes.
- **Important symbols/config:** `SSH2_MSG_*` families, transport/userauth/connection ranges, OpenSSH local extension range and ping/pong IDs.
- **Dependencies:** Packet/dispatch/kex/auth/channel layers.
- **Integration role:** Canonical numeric mapping used by parsers, dispatch tables, and API wrappers (`ssh_api.c`).
- **Risks:** Incorrect message-type handling can break protocol state machine or interop.
- **Study notes:** Comments explain RFC range semantics and OpenSSH’s reserved local-extension policy.

## `sources/base-system/openssh-portable/ssh_api.c`
- **Purpose:** Programmatic SSH API wrapper for embedding/use outside `ssh` binary: init/free connection state, hostkey registration/verification, packet streaming, banner exchange, KEX wiring.
- **Important symbols/config:** `ssh_init/free`, `ssh_add_hostkey`, `ssh_packet_next`, `ssh_packet_put`, `_ssh_exchange_banner`, `_ssh_order_hostkeyalgs`, callback hooks for host key load/sign/verify.
- **Dependencies:** `packet`, `kex`, `sshbuf`, `compat`, `sshkey`, proposals from `myproposal.h`, optional OpenSSL DH/ECDH.
- **Integration role:** Abstraction layer exposing stateful SSH engine behavior through input/output buffers and callback-driven hostkey policy.
- **Risks:** Caller must correctly shuttle input/output byte streams or handshake stalls; hostkey callback misuse can weaken trust model; some legacy/stub hooks (`mm_*`) depend on expected semantics.
- **Study notes:** `ssh_packet_next()` auto-dispatches KEX-related packet types only, leaving other packet handling to caller.

## `sources/base-system/openssh-portable/ssh_api.h`
- **Purpose:** Public header for the embeddable SSH API declared in `ssh_api.c`.
- **Important symbols/config:** `struct kex_params`, APIs for init/free, hostkey registration, verification callback, packet input/output handling.
- **Dependencies:** Pulls in core protocol/key/cipher/kex headers.
- **Integration role:** External contract for applications that drive OpenSSH transport as a library-like component.
- **Risks:** API is low-level; misuse around packet flow/ordering can produce protocol errors without strong guardrails.
- **Study notes:** Comments clearly describe expected caller loop: append input, poll next packet, send output buffer, consume sent bytes.

## `sources/base-system/openssh-portable/ssh_config`
- **Purpose:** Sample/default system-wide client config file (`/etc/ssh/ssh_config`) template.
- **Important symbols/config:** Parsing precedence comment (CLI -> user -> system) and commented baseline defaults (`Host *`, auth/forwarding/key/cipher examples).
- **Dependencies:** Parsed by `readconf` flow used in `ssh.c`.
- **Integration role:** Operational default policy surface for deployments; usually mostly comments unless admins enable directives.
- **Risks:** If uncommented without review, legacy cipher/MAC examples may not match modern hardening goals.
- **Study notes:** Explicitly reminds that first-set value wins; host-specific stanzas should appear early.

## `sources/base-system/openssh-portable/ssh_config.5`
- **Purpose:** Full manual for client configuration grammar, keywords, tokens, env expansion, and semantics.
- **Important symbols/config:** Authoritative behavior docs for `Host`/`Match`, forwarding, crypto lists, `SecurityKeyProvider`, `Control*`, canonicalization, token expansion, and defaults.
- **Dependencies:** Mirrors `readconf`/`ssh.c` implementation and related subsystems.
- **Integration role:** Primary reference for how runtime options are interpreted and in what precedence/order.
- **Risks:** Mismatch between documented defaults and build-time/runtime capabilities can confuse operators; some settings are security-sensitive (`StrictHostKeyChecking`, forwarding, proxy commands, local command execution).
- **Study notes:** Token/env expansion section is essential for understanding path/command interpolation and potential shell-safety pitfalls.

