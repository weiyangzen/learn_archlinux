# Research: sources/security/gnupg/agent/protect-tool.c

Source group: `group-026413-c6bba3eebafc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `protect-tool.c`
**Purpose**
- Standalone CLI (`gpg-protect-tool`) for exercising agent key operations: protect/unprotect, shadow conversion, shadow info extraction, keygrip display, and S2K calibration output.

**Important symbols / configuration**
- CLI options via `gpgrt_opt_t opts[]` (`--protect`, `--unprotect`, `--shadow`, `--show-shadow-info`, `--show-keygrip`, `--s2k-calibration`, `--armor`, `--canonical`, `--passphrase`, `--prompt`, `--agent-program`).
- Core flows: `read_and_protect`, `read_and_unprotect`, `read_and_shadow`, `show_shadow_info`, `show_keygrip`, `show_file`.
- S-expression conversion helpers: `make_canonical`, `make_advanced`.
- Passphrase path: `get_passphrase` + `release_passphrase`.
- Stubs to satisfy agent linkage in tool mode: `agent_key_available`, `agent_get_cache`, `agent_askpin`, `agent_write_private_key`.

**Dependencies**
- Agent internals (`agent.h`) and functions from `protect.c`/related modules (`agent_protect`, `agent_unprotect`, `agent_shadow_key`, `agent_get_shadow_info`, `get_standard_s2k_count`).
- Libgcrypt S-expression and keygrip APIs.
- Common GnuPG init/i18n/passphrase utilities.

**Integration role**
- Debug/test harness around production protection logic, not the daemon path.
- Useful for manual inspection of canonical vs advanced S-expressions and protection metadata (`protected-at`).

**Risks**
- `--passphrase` exposes secrets via process args/history.
- Test stubs can differ from full agent behavior (cache/pinentry/key availability), so tool results are approximate for some flows.
- Reads full input into memory; large inputs are unbounded.

**Study notes**
- Good entry point for understanding end-to-end protected key format without full Assuan agent flow.
- `read_and_unprotect` invokes `fixup_when_ecc_private_key`, linking to ECC canonicalization quirks in `sexp-secret.c`.

---

## `protect.c`
**Purpose**
- Core implementation for private-key protection/unprotection and shadow-key metadata handling in gpg-agent.

**Important symbols / configuration**
- Protection defaults: `PROT_CIPHER = AES-128`, mode string `"openpgp-s2k3-ocb-aes"`.
- Algorithm parameter map: `protect_info[]` defines which S-expression fields are encrypted per key type (`rsa`, `dsa`, `elg`, `ecc` variants, `kyber*`).
- S2K calibration state: `s2k_calibration_time`, `s2k_calibrated_count`; APIs `set_s2k_calibration_time`, `get_standard_s2k_count`, `get_standard_s2k_count_rfc4880`.
- Core crypto paths:
- `agent_protect` + `do_encryption` (OCB AEAD, AAD over public parts + timestamp expression).
- `agent_unprotect` + `do_decryption` + `merge_lists` (+ MIC checks for legacy CBC mode).
- Key typing/introspection: `agent_private_key_type`.
- Shadow-key utilities: `make_shadow_info`, `agent_shadow_key_type`, `agent_get_shadow_info_type`, `parse_shadow_info`, `agent_is_tpm2_key`.

**Dependencies**
- `agent.h`, `sexp-parse.h`, `cvt-openpgp.h`, OpenPGP S2K defs, libgcrypt cipher/KDF/sexp APIs.
- Optional conversion path for `"openpgp-native"` keys via `convert_from_openpgp_native`.

**Integration role**
- Security-critical transformation layer between clear private-key S-expressions and persisted protected/shadowed representations.
- Shared utility layer used by command handlers and test/tool binaries.

**Risks**
- Complex manual S-expression parsing; ECC “hack” paths are explicitly called out as fragile in comments.
- Legacy CBC+SHA1 MIC compatibility path increases code complexity and attack surface compared to pure AEAD.
- Parsing/merge correctness is critical; subtle offset mistakes can corrupt keys or bypass integrity assumptions.

**Study notes**
- Start with `agent_protect` and `agent_unprotect`; they define canonical format transitions.
- Compare OCB path (AAD + tag) vs CBC path (post-decrypt MIC) to understand backward compatibility behavior.

---

## `sexp-secret.c`
**Purpose**
- Normalizes secret-key S-expressions for ECC private key compatibility before libgcrypt scanning.

**Important symbols / configuration**
- `fixup_when_ecc_private_key`: removes leading `0x00` from ECC private `d` for non-EdDSA/X448 curves, updates length fields in-place.
- `sexp_sscan_private_key`: canonical scan wrapper that applies fixup, scans with `gcry_sexp_sscan`, then wipes input buffer.

**Dependencies**
- `agent.h`, `sexp-parse.h`, libgcrypt S-expression APIs.

**Integration role**
- Defensive compatibility shim for ECC private key encoding differences (signed MPI prefix vs opaque MPI expectation).

**Risks**
- In-place buffer mutation with length recalculation is error-prone; malformed length handling could break parse or leave inconsistent buffers.
- Curve-name allowlist logic is specific; future curve additions may require updates.

**Study notes**
- This is a targeted fixup layer, not a general S-expression rewriter.
- Important for understanding why unprotect output sometimes needs post-processing before scan/import.

---

## `t-protect.c`
**Purpose**
- Unit-style module test scaffold for `protect.c` functionality, with meaningful coverage mainly for `agent_protect`.

**Important symbols / configuration**
- `test_agent_protect` runs fixed vectors (valid/invalid RSA, valid ECDSA) against expected `gpg_err_code`.
- Other test functions are stubs/placeholders.
- Local stub `convert_from_openpgp_native` returns `GPG_ERR_BUG` for linkage.

**Dependencies**
- `agent.h`, libgcrypt control init (`GCRYCTL_DISABLE_SECMEM`), `agent_protect`.

**Integration role**
- Regression guard for parsing/protect error behavior, but currently minimal breadth.

**Risks**
- Large untested surface (`agent_unprotect`, shadow handling, shared-secret flows, trust interactions).
- Commented-out NULL-input test notes a historical segfault risk (“disabled, this segfaults”).

**Study notes**
- Good signal on expected error codes for malformed S-expressions.
- Test suite needs expansion for modern OCB, shadow protocols, and ECC edge cases.

---

## `trans.c`
**Purpose**
- Minimal translation shim returning original strings (`trans(text) -> text`).

**Important symbols / configuration**
- Single function `trans` with identity behavior.
- Comment indicates deliberate avoidance of external gettext loading.

**Dependencies**
- `agent.h`; standard C headers included but effectively unused for logic.

**Integration role**
- Keeps translation call sites linkable without runtime catalog dependencies.

**Risks**
- No localization; UX/messages remain untranslated.
- Security tradeoff is intentional: reduced external file/parsing exposure.

**Study notes**
- Architectural choice favors simplicity/hardening over i18n richness in this path.

---

## `trustlist.c`
**Purpose**
- Maintains trusted root certificate/key list for agent trust decisions, listing, and interactive trust marking.

**Important symbols / configuration**
- Data model: `trustitem_s` with fingerprint and flags (`for_pgp`, `for_smime`, `relax`, `cm`, `qual`, `de_vs`, `noconsent`, `disabled`).
- Global cache: `trusttable`, `trusttablesize`, mutex `trusttable_lock`.
- File loading: `read_one_trustfile`, `read_trustfiles`, `include-default` support.
- Query APIs: `agent_istrusted`, `agent_listtrusted`, internal `istrusted_internal`.
- Mutation API: `agent_marktrusted` (pinentry confirmations + append to `trustlist.txt`), `agent_reload_trustlist`.

**Dependencies**
- `npth` mutexes, Assuan status/data emitters, i18n/pinentry confirmation paths, filesystem helpers in agent/common code.

**Integration role**
- Central policy gate for trust decisions in S/MIME/PGP certificate handling and related UI/status reporting.

**Risks**
- Parser accepts line continuations only via fixed line reads; malformed input handling is robust but still a policy-critical parser.
- `agent_marktrusted` relies on user interaction correctness; social-engineering risk remains external.
- Duplicate entries are not deduplicated/sorted (explicit FIXME), which can complicate policy interpretation/debugging.

**Study notes**
- Flag semantics differ for user vs system trustlist (`qual`, `noconsent`, `de-vs` only honored for system trust).
- Lazy-load cache + explicit reload strategy is key to runtime behavior.

---

## `w32main.c`
**Purpose**
- Windows-specific entrypoint and lightweight taskbar/event-loop support for gpg-agent.

**Important symbols / configuration**
- `WinMain` builds `argv` from raw command line and delegates to `w32_main`.
- `build_argv`: custom Windows quoting/backslash parser (Wine-derived logic).
- Taskbar support: `w32_setup_taskbar` creates thread running `handle_taskbar`, registers window class, installs notify icon (`Shell_NotifyIcon`).
- Event hook stubs: `w32_poll_events` currently mostly disabled.

**Dependencies**
- Win32 API (`CreateThread`, window/message APIs, notify icon API), `util.h`, local `w32main.h`.

**Integration role**
- Adapts Unix-style main/argv behavior to Windows GUI subsystem process model and optional tray presence.

**Risks**
- `build_argv` memory ownership is manual (plain malloc buffer + argv pointers); lifetime/cleanup discipline must be external.
- Threaded GUI loop has sparse message handling; limited resilience/feature coverage.
- Uses debug `fprintf` in GUI loop paths.

**Study notes**
- Keep focus on quoting rules in `build_argv`; correctness here affects all CLI option parsing on Windows.
- Tray support is intentionally minimal “life sign” functionality, not full UI.

---

## `w32main.h`
**Purpose**
- Header declaring Windows-specific agent entry and taskbar/event APIs.

**Important symbols / configuration**
- `int w32_main(int argc, char **argv);`
- `int w32_setup_taskbar(void);`
- `void w32_poll_events(void);`

**Dependencies**
- Consumed by Windows build units; guarded by `AGENT_W32MAIN_H`.

**Integration role**
- Boundary between platform-specific bootstrap (`w32main.c`) and core agent main implementation.

**Risks**
- None in logic; stability depends on implementations in `w32main.c` and callers.

**Study notes**
- Small but important for keeping Windows entrypoint decoupled from portable main flow.

