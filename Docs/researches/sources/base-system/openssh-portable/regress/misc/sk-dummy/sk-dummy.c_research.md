# Research: sources/base-system/openssh-portable/regress/misc/sk-dummy/sk-dummy.c

Source group: `group-004293-e3bdd65040de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/regress/misc/sk-dummy/Makefile`

- Purpose: Builds a shared-object dummy security-key provider (`sk-dummy.so`) for OpenSSH regression tests.
- Important symbols/configuration:
  - `PROG=sk-dummy.so`, custom link rule uses `-shared`.
  - `SSHREL=../../../../../usr.bin/ssh` and `.PATH` pull sources from the main ssh tree.
  - `SRCS=sk-dummy.c fatal.c` plus `ed25519-openssl.c` from `usr.bin/ssh`.
  - `OPENSSL?=yes`; when enabled adds `-DWITH_OPENSSL`, `-lcrypto`, `${LIBCRYPTO}`.
  - Hardening/diagnostics: `-fPIC`, `-fstack-protector-all`, debug `-g`, extensive `-W...` with `-Werror`.
- Dependencies:
  - BSD make infrastructure (`bsd.own.mk`, `bsd.obj.mk`, `bsd.prog.mk`).
  - OpenSSL (optional in variable form, but effectively required for included ed25519 OpenSSL source path here).
- Integration role: Produces a test plugin artifact used by `regress/misc` SK tests, reusing selected production ssh crypto source.
- Risks:
  - `-Werror` can make portability brittle across compilers/toolchains.
  - OpenSSL coupling may fail in minimal/non-OpenSSL build environments.
  - Relative path dependency on `usr.bin/ssh` layout is fragile for tree reorganizations.
- Study notes:
  - This is a test-only build recipe, but it intentionally enforces strict warnings/hardening like production code.
  - Key interoperability point is matching ssh’s SK ABI while being loadable as a `.so`.

## FILE: `sources/base-system/openssh-portable/regress/misc/sk-dummy/fatal.c`

- Purpose: Minimal logging/fatal implementation used by the dummy SK module without linking full ssh logging subsystem.
- Important symbols/configuration:
  - `sshlogv(...)`: prints optional function prefix, formatted message, optional suffix, newline to `stderr`.
  - `sshlog(...)`: varargs wrapper over `sshlogv`.
  - `sshfatal(...)`: logs via `sshlogv` then terminates with `_exit(1)`.
- Dependencies:
  - Standard C headers (`stdio.h`, `stdarg.h`, etc.).
  - OpenSSH `log.h` types (`LogLevel` and function signatures).
- Integration role: Satisfies expected logging symbols for code shared with ssh components during regress plugin build.
- Risks:
  - `_exit(1)` bypasses stdio flushing/atexit handlers (intentional for fatal path, but abrupt).
  - Ignores metadata parameters (`file`, `line`, `level`) in output formatting, reducing diagnostic detail.
- Study notes:
  - This is a compatibility shim, not feature-complete logging.
  - Behavior is deterministic and sufficient for test harness diagnostics.

## FILE: `sources/base-system/openssh-portable/regress/misc/sk-dummy/sk-dummy.c`

- Purpose: Implements a dummy FIDO/SK provider API for OpenSSH regression testing, including key enrollment and signing for ECDSA/Ed25519.
- Important symbols/configuration:
  - ABI guard: `#if SSH_SK_VERSION_MAJOR != 0x000a0000` hard-fails on API drift.
  - Exported API: `sk_api_version`, `sk_enroll`, `sk_sign`, `sk_load_resident_keys`.
  - Optional symbol remap under `SK_DUMMY_INTEGRATE` to `ssh_sk_*`.
  - `WITH_OPENSSL` path provides SHA256 and ECDSA/OpenSSL routines.
  - Debug helpers gated by `SK_DEBUG` (`skdebug`, `dump`).
  - Enrollment helpers: `pack_key_ecdsa`, `pack_key_ed25519`.
  - Signing helpers: `sig_ecdsa`, `sig_ed25519`.
  - Option handling: `check_options` rejects unknown required options.
- Dependencies:
  - OpenSSH SK interfaces (`sk-api.h`) and crypto wrappers (`crypto_api.h`).
  - OpenSSL ECC/PEM/SHA stack for ECDSA and hashing when enabled.
  - Ed25519 functions from ssh crypto code (`crypto_sign_ed25519_*`).
- Integration role:
  - Acts as a loadable test authenticator backend that mimics SK semantics enough for regress coverage.
  - Key handle intentionally stores private material (PEM EC private key or Ed25519 secret key) to enable deterministic in-process test signing.
- Risks:
  - Not hardware-backed and insecure by design (private key in key handle), so unsuitable beyond testing.
  - ECDSA path depends on OpenSSL ECC availability (`OPENSSL_HAS_ECC`).
  - Fixed signature counter (`0x12345678`) is non-realistic and could hide counter-related bugs.
  - Some cleanup asymmetry: e.g., `pack_key_ed25519` failure path frees `public_key` but does not explicitly zero/free partially allocated `key_handle` in all branches.
- Study notes:
  - Signing logic follows WebAuthn-style composition: `SHA256(application)` + flags + counter + prehashed message.
  - `sk_load_resident_keys` returns `SSH_SK_ERR_UNSUPPORTED`, signaling this dummy only covers enroll/sign paths.
  - Good file to study SK ABI expectations and test-double design choices in OpenSSH.

