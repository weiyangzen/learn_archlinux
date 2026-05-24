# Research: sources/security/gnupg/tools/gpg-authcode-sign.sh

Source group: `group-026509-61a1f008a135`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/tools/ChangeLog-2011`
- **Purpose**: Historical change ledger for `tools/` (2003–2011), then explicitly deprecated in favor of Git log generation at release time.
- **Important symbols/config**: Documents evolution of `gpgconf`, `gpg-connect-agent`, `gpgtar`, `watchgnupg`, `symcryptrun`, `gpg-card`-adjacent tooling, platform guards (`W32`, `W32CE`, etc.).
- **Dependencies**: Indirectly shows coupling to Assuan, libgcrypt fallback layer (`no-libgcrypt.c`), estream migration, and build-system conditionals.
- **Integration role**: High-value map of feature lineage and compatibility decisions; useful to trace why interfaces look the way they do.
- **Risks**: Not authoritative post-2011; easy to misread as current behavior.
- **Study notes**: Use it for archaeology and regression context, then verify against current code/Git history.

### `sources/security/gnupg/tools/Makefile.am`
- **Purpose**: Primary Automake build manifest for `tools/`.
- **Important symbols/config**: `bin_PROGRAMS`, `libexec_PROGRAMS`, `noinst_PROGRAMS`, feature gates (`BUILD_GPGTAR`, `BUILD_WKS_TOOLS`, `HAVE_W32_SYSTEM`, `DISABLE_TESTS`), per-target `_SOURCES/_CFLAGS/_LDADD`, Windows RC object wiring, wrapper install for `gpg-wks-client`.
- **Dependencies**: `libcommon`, `libcommonpth`, Assuan, libgcrypt, gpg-error, readline, iconv, net libs, regexp libs, Windows socket/resource bits.
- **Integration role**: Defines which tools ship on which platform and how they link into shared common infrastructure.
- **Risks**: Conditional complexity can hide platform-specific breakage; duplicate/ordering issues in link flags can cause subtle build/link regressions.
- **Study notes**: Start here when adding/removing tool binaries or resolving target-specific link errors.

### `sources/security/gnupg/tools/Manifest`
- **Purpose**: Legacy file listing for the directory.
- **Important symbols/config**: Contains obsolete entry `gpgconf-list.c` and `$names$` placeholder.
- **Dependencies**: None runtime; packaging/reference metadata.
- **Integration role**: Historical artifact; not a reliable source of current tree truth.
- **Risks**: Misleading for onboarding/automation if treated as canonical.
- **Study notes**: Prefer `Makefile.am` and actual tree state for current inventory.

### `sources/security/gnupg/tools/README.gpgconf`
- **Purpose**: Backend protocol note for `gpgconf` (`--gpgconf-list` format).
- **Important symbols/config**: Record format `NAME:FLAGS:DEFAULT:ARGDEF`, semantics for flag bits (`default`, `default desc`, `no arg desc`), optional argument handling.
- **Dependencies**: Contract between `gpgconf` frontend and backend tools (`gpg`, `gpgsm`, `dirmngr`, etc.).
- **Integration role**: Defines wire-format expectations that `gpgconf-comp.c` parsing depends on.
- **Risks**: Contains TODOs and may lag code behavior.
- **Study notes**: Useful for protocol interpretation when debugging option listing/changing.

### `sources/security/gnupg/tools/addgnupghome`
- **Purpose**: Admin shell utility to create `.gnupg` homes for users from `/etc/skel/.gnupg`.
- **Important symbols/config**: `one_user`, `cat_passwd` fallback (`getent` vs `/etc/passwd`), `umask 0077`, ownership/group propagation.
- **Dependencies**: `awk`, `find`, `mkdir`, `cp`, `chown`, `chgrp`, `id`, system passwd/group databases.
- **Integration role**: Provisioning helper for system-wide GnuPG deployment.
- **Risks**: No robust quoting for some variable expansions; assumes conventional Unix account/home semantics; root-required operations.
- **Study notes**: Review for shell-hardening if reused in modern automated provisioning.

### `sources/security/gnupg/tools/applygnupgdefaults`
- **Purpose**: Root-run script to execute `gpgconf --apply-defaults` for eligible users.
- **Important symbols/config**: Temp `errorfile` with trap cleanup, login-shell filtering via `/etc/shells`, skips uid 0, success detection via `echo SUCCESS`.
- **Dependencies**: `getent`, `su`, `tail`, `grep`, `wc`, global `/etc/gnupg/gpgconf.conf`.
- **Integration role**: Bulk policy rollout across existing user homes.
- **Risks**: Success parsing via shell pipeline is brittle; shell/path assumptions (`/bin/sh`, `tail`) matter; privilege-sensitive.
- **Study notes**: Good model for conservative bulk operations with per-user isolation and error aggregation.

### `sources/security/gnupg/tools/call-dirmngr.c`
- **Purpose**: Dirmngr IPC wrapper for WKD and keyserver retrieval flows.
- **Important symbols/config**: `set_dirmngr_options`, `connect_dirmngr`, `wkd_get_submission_address`, `wkd_get_policy_flags`, `wkd_get_key`, `wkd_dirmngr_ks_get`; Assuan callbacks for data/status handling.
- **Dependencies**: libassuan, `start_new_dirmngr` from common asshelp, estream memory buffers, mailbox validation utilities.
- **Integration role**: Shared helper consumed by tools needing WKD/domain-key lookup via dirmngr.
- **Risks**: Command-line length limits (`ASSUAN_LINELENGTH`), partial status interpretation duplication, callback-driven error propagation complexity.
- **Study notes**: Clear reference implementation of safe Assuan transact + streamed response handling.

### `sources/security/gnupg/tools/call-dirmngr.h`
- **Purpose**: Public interface for dirmngr helper module.
- **Important symbols/config**: Option setter + WKD retrieval APIs + KS iterator callback API.
- **Dependencies**: GnuPG error and estream types.
- **Integration role**: Decouples callers from Assuan command construction details.
- **Risks**: Thin API; behavior contract mostly implicit from `.c`.
- **Study notes**: Read together with implementation for ownership/lifetime rules of returned buffers/streams.

### `sources/security/gnupg/tools/card-call-scd.c`
- **Purpose**: Major IPC layer between `gpg-card` and `gpg-agent/scdaemon`.
- **Important symbols/config**: Persistent `agent_ctx`; `start_agent`; rich status parser `learn_status_cb`; card operations (`scd_learn`, `scd_getattr`, `scd_setattr`, `scd_apdu`, `scd_genkey`, `scd_readkey`, `scd_writekey`, `scd_change_pin`, etc.); status mapping via `status_sc_op_failure`.
- **Dependencies**: Assuan, common utilities (`asshelp`, status framework, OpenPGP defs, host/net helpers), card model structs in `gpg-card.h`.
- **Integration role**: Core transport/control plane for almost all smartcard features in `gpg-card`.
- **Risks**: Large, stateful parser surface; many protocol branches and backward-compatibility paths; errors can be nuanced across agent/scdaemon/card layers.
- **Study notes**: Central file for card behavior debugging; follow status-keyword parsing paths first.

### `sources/security/gnupg/tools/card-keys.c`
- **Purpose**: Key discovery/export helpers used by `gpg-card` for OpenPGP/CMS associations.
- **Important symbols/config**: LRU `keyblock_cache`; `get_matching_keys` invoking external `gpg/gpgsm` with `--with-colons --with-keygrip`; parsers for `pub/sub/fpr/grp/uid`; `get_minimal_openpgp_key`.
- **Dependencies**: External tool execution (`gnupg_exec_tool_stream`), `ccparray`, parsing/string helpers.
- **Integration role**: Bridges card keygrips to local keyring identities and exportable material.
- **Risks**: Depends on stable machine-readable output format; cache ownership semantics require careful lifecycle handling.
- **Study notes**: Useful example of robust-enough colon-format parsing with explicit validation and error codes.

### `sources/security/gnupg/tools/card-misc.c`
- **Purpose**: Small utility helpers for `gpg-card`.
- **Important symbols/config**: `find_kinfo`, `hex_to_buffer`, `send_apdu` (maps APDU SW codes to GPG errors).
- **Dependencies**: `card-call-scd` API and common utility/error helpers.
- **Integration role**: Convenience glue reducing duplicated parsing and APDU error interpretation.
- **Risks**: `send_apdu` pseudo-command/special-status behavior must stay aligned with callers’ expectations.
- **Study notes**: Good entry point before diving into larger card command implementations.

### `sources/security/gnupg/tools/card-yubikey.c`
- **Purpose**: YubiKey-specific subcommands for `gpg-card` (list/enable/disable interfaces/apps).
- **Important symbols/config**: `struct ykapps_s` bitfields, TLV parsing (`parse_ul_config_value`), config rewrite (`set_ul_config_value`), command handler `yubikey_commands`.
- **Dependencies**: APDU transport via `send_apdu`, TLV helpers, tty output.
- **Integration role**: Vendor-specific extension atop generic card IPC layer.
- **Risks**: Firmware/protocol assumptions (especially combined USB+NFC config write); potential to disable desired app transports if misused.
- **Study notes**: Pay attention to safeguard that preserves at least one CCID transport.

### `sources/security/gnupg/tools/ccidmon.c`
- **Purpose**: USB CCID trace decoder for usbmon/Sniffusb logs.
- **Important symbols/config**: Parsers `parse_line`/`parse_line_sniffusb`, message dissectors for PC_to_RDR and RDR_to_PC types, `--skip-escape`, optional BUS:DEV filtering.
- **Dependencies**: Standard C only; no GnuPG runtime libs required for core parsing.
- **Integration role**: Diagnostic tooling for smartcard transport debugging.
- **Risks**: Hand-rolled parsing; malformed input can trigger noisy errors or partial decode; fixed buffer ceilings.
- **Study notes**: Valuable for low-level protocol troubleshooting before touching card IPC code.

### `sources/security/gnupg/tools/clean-sat.c`
- **Purpose**: Tiny stdin filter removing leading newlines.
- **Important symbols/config**: Minimal `main`, rejects args.
- **Dependencies**: stdio only.
- **Integration role**: Standalone helper; likely legacy/testing utility.
- **Risks**: Very narrow behavior; easy to misuse if expecting more sanitization.
- **Study notes**: Historical small utility, low strategic importance.

### `sources/security/gnupg/tools/convert-from-106`
- **Purpose**: Legacy migration script for upgrading keyring/trustdb semantics from GnuPG 1.0.6-era installs.
- **Important symbols/config**: Iterates secret keys, applies trusted-key pass, rebuilds keydb caches, checks trustdb.
- **Dependencies**: `gpg`, shell tools (`grep`, `cut`), interactive prompt.
- **Integration role**: One-time migration aid; mostly historical now.
- **Risks**: Obsolete assumptions about keyring formats and workflows.
- **Study notes**: Useful only for historical compatibility context.

### `sources/security/gnupg/tools/crlf.c`
- **Purpose**: Stream converter normalizing line endings toward CRLF-style transitions.
- **Important symbols/config**: Character-by-character state machine using previous char `lc`.
- **Dependencies**: stdio only.
- **Integration role**: Utility filter, likely for mail/test artifact handling.
- **Risks**: Simplistic logic may alter mixed/binary inputs unexpectedly.
- **Study notes**: Legacy helper; validate behavior before modern reuse.

### `sources/security/gnupg/tools/decrypt.bat`
- **Purpose**: Windows batch automation to decrypt files recursively from input tree to output dir.
- **Important symbols/config**: `INDIR/OUTDIR/INSUFFIX/OUTSUFFIX/LOGFILE`, delayed expansion, `gpg --batch --yes --require-compliance`.
- **Dependencies**: Windows `cmd`, `gpg`, filesystem permissions.
- **Integration role**: Operational convenience script outside core library/tooling logic.
- **Risks**: Filename collision risk (`%%~ni` strips directories/extensions); compliance mode may reject non-compliant data; hardcoded paths.
- **Study notes**: If adapted, improve output-path uniqueness and error handling.

### `sources/security/gnupg/tools/der-to-pem`
- **Purpose**: Simple DER/BER to PEM wrapper.
- **Important symbols/config**: Emits certificate PEM headers and uses `mimencode` on input.
- **Dependencies**: `mimencode` availability; shell.
- **Integration role**: Utility conversion script.
- **Risks**: Assumes cert payload type and tool presence; minimal validation.
- **Study notes**: Replace/augment with modern portable tooling if production-critical.

### `sources/security/gnupg/tools/gpg-auth.c`
- **Purpose**: Smartcard-based authentication tool integrating scdaemon/gpg-agent and authorized_keys filtering.
- **Important symbols/config**: CLI parser options (`--use-scdaemon-directly`, `--status-fd`, debug flags), key list pipeline (`KEYINFO --list=auth` + `READKEY --format=ssh` + authorized_keys match), interactive PIN inquiry protocol, `PKAUTH --challenge-response`.
- **Dependencies**: Assuan IPC, common init/status/session-env/membuf helpers, PAM user env (direct mode), filesystem parsing of `~/.ssh/authorized_keys`.
- **Integration role**: Bridges GnuPG card auth keys with SSH-style authorization semantics.
- **Risks**: Authentication UX/protocol is custom and sensitive to stdin/stdout framing; authorized_keys parsing is simplistic; security-critical path requires careful review.
- **Study notes**: Start with `authenticate` flow and inquiry callbacks to understand control/data boundaries.

### `sources/security/gnupg/tools/gpg-authcode-sign.sh`
- **Purpose**: Authenticode signing wrapper (osslsigncode or remote Windows signtool), with build-type defaults and stamp support.
- **Important symbols/config**: Reads `~/.gnupg-autogen.rc`; modes via `GPG_AUTHCODE_SIGN_MODE`; supports card/p12/raw key/remote host flows; retry backoff for timestamp HTTP 500; cleanup trap.
- **Dependencies**: `osslsigncode`, optional PKCS#11/scute, ssh/scp, config variables (`AUTHENTICODE_*`, `OSSLSIGNCODE`, etc.).
- **Integration role**: Release engineering helper for Windows binary signing in GnuPG build/release pipeline.
- **Risks**: Heavy environment dependence; parsing config via `grep|cut|sed` can be brittle; signing failures may be intermittent (timestamping).
- **Study notes**: Critical operational script; validate config and dry-run path before release signing.

### `sources/security/gnupg/tools/gpg-card-w32info.rc`
- **Purpose**: Windows resource metadata for `gpg-card.exe` (icon, version info, manifest).
- **Important symbols/config**: Includes shared `w32info-rc.h` macros, `VERSIONINFO` blocks, localized string table, manifest binding.
- **Dependencies**: Windows resource compiler, shared common RC header, manifest file.
- **Integration role**: Packaging/metadata layer for Windows binary identity.
- **Risks**: Metadata drift (description/version) if not kept in sync with build/version macros.
- **Study notes**: Touch when Windows packaging/version branding changes, not runtime logic.

