# Research: sources/base-system/systemd/src/shared/plymouth-util.h

Source group: `group-008821-0505947cbd92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/shared/pkcs11-util.c`
- **Purpose**: Core PKCS#11 runtime helper layer for token discovery, login/PIN flow, key/cert extraction, decryption (RSA/ECDH), and RNG mixing.
- **Important symbols/config**
  - `pkcs11_uri_valid()` does lightweight RFC7512-style syntax gating.
  - `dlopen_p11kit()` + `sym_p11_kit_*` dynamic symbols gate all p11-kit usage.
  - `pkcs11_token_login()` handles protected auth path, `PIN` env var, interactive ask-password, retry logic (3 tries), and updates token flags after failures.
  - `pkcs11_token_find_private_key()` tightens URI matching to `CKO_PRIVATE_KEY` and enforces uniqueness/suitability (`CKA_DECRYPT` for RSA, `CKA_DERIVE` for EC).
  - `pkcs11_token_decrypt_data_*()` supports RSA decrypt (`CKM_RSA_PKCS`) and EC derive (`CKM_ECDH1_DERIVE`).
  - OpenSSL-gated paths parse public keys/certs and reconstruct `EVP_PKEY` where `CKA_PUBLIC_KEY_INFO` is unavailable.
- **Dependencies**
  - p11-kit (`HAVE_P11KIT`), OpenSSL (`HAVE_OPENSSL`), systemd ask-password/logging/entropy helpers.
  - Heavy use of PKCS#11 `CK_FUNCTION_LIST` ops and token/object attributes.
- **Integration role**
  - Backend for token-related operations used by higher-level systemd features (encrypted key unlock, public key acquisition, token listing/autoselection).
- **Risks**
  - PIN retry behavior is safety-critical (lockout risk); code avoids caching PINs intentionally.
  - URI check is intentionally superficial; full parse relies on p11-kit.
  - Module/slot scanning suppresses many per-module errors as `-EAGAIN`; can hide root causes unless debug logs are enabled.
  - EC path complexity (compressed/uncompressed conversion, parameter reconstruction) is error-prone and highly token/firmware dependent.
- **Study notes**
  - Read alongside callers of `pkcs11_crypt_device_callback()` and `pkcs11_acquire_public_key()` to understand boot/unlock flow end-to-end.

## FILE: `sources/base-system/systemd/src/shared/pkcs11-util.h`
- **Purpose**: Public interface for PKCS#11 helpers and callback data types.
- **Important symbols/config**
  - Exposes dynamic p11-kit symbol declarations under `HAVE_P11KIT`.
  - Defines `pkcs11_find_token_callback_t` and `pkcs11_crypt_device_callback_data`.
  - Conditional OpenSSL APIs: `pkcs11_token_read_public_key()`, `pkcs11_acquire_public_key()`.
- **Dependencies**: p11-kit headers, ask-password API, dlfcn helpers.
- **Integration role**: Contract used by consumers performing token discovery/login/decrypt/list flows.
- **Risks/study notes**
  - Many APIs are compile-time optional; callers must handle `-EOPNOTSUPP`.
  - `systemd_pkcs11_plugin_params` hints plugin-facing integration.

## FILE: `sources/base-system/systemd/src/shared/pkcs7-util.c`
- **Purpose**: Extract signer issuer/serial tuples from PKCS#7 DER signatures.
- **Important symbols/config**
  - `SIGNERS_MAX=32` caps complexity.
  - `pkcs7_extract_signers()` parses DER with OpenSSL and returns heap-owned `Signer[]`.
  - `signer_free_many()` handles nested iovec cleanup.
- **Dependencies**: OpenSSL via `dlopen_libcrypto()`, iovec/memory/log utilities.
- **Integration role**: Signature metadata extraction for trust/identity workflows.
- **Risks**
  - No cryptographic verification here; extraction only.
  - Unsupported build (`!HAVE_OPENSSL`) returns `-EOPNOTSUPP`.
- **Study notes**: Track downstream code that validates signer identities against cert stores.

## FILE: `sources/base-system/systemd/src/shared/pkcs7-util.h`
- **Purpose**: API/types for PKCS#7 signer extraction.
- **Important symbols**: `Signer` (`issuer`, `serial` as DER blobs), `pkcs7_extract_signers()`, `signer_free_many()`.
- **Integration role**: Minimal ownership contract for callers processing signer metadata.
- **Risk/study note**: Callers must free with `signer_free_many()` to avoid leaks.

## FILE: `sources/base-system/systemd/src/shared/plymouth-util.c`
- **Purpose**: Minimal client for Plymouth daemon communication over abstract UNIX socket.
- **Important symbols/config**
  - Socket path: `"\0/org/freedesktop/plymouthd"`.
  - `plymouth_send_msg()` sends message protocol frame and optional spinner pause/resume markers.
  - `plymouth_hide_splash()` sends `"H\0"`.
- **Dependencies**: socket/io/fd/log utilities.
- **Integration role**: Boot-time UX messaging/splash control.
- **Risks**
  - Protocol framing is literal/low-level; format mismatches can silently fail.
  - Failures are usually logged and ignored, especially “no plymouth” cases.
- **Study notes**: Useful to pair with boot path callers to see when non-blocking behavior matters.

## FILE: `sources/base-system/systemd/src/shared/plymouth-util.h`
- **Purpose**: Plymouth helper API + errno classifier.
- **Important symbols**
  - `ERRNO_IS_NO_PLYMOUTH()` treats `EAGAIN`, `ENOENT`, disconnect errors as expected absence.
- **Integration role**: Allows callers to down-level logging when Plymouth is unavailable.
- **Risk/study note**: Classifier drives log severity and user-visible noise.

## FILE: `sources/base-system/systemd/src/shared/polkit-agent.c`
- **Purpose**: Manage lifecycle of a helper `pkttyagent` process for local polkit auth prompts.
- **Important symbols/config**
  - `ENABLE_POLKIT` compile gate.
  - `polkit_agent_open()` skips for root, checks `shall_fork_agent()`, finds `pkttyagent`, forks with `--notify-fd` and `--fallback`, waits for readiness via pipe HUP.
  - `polkit_agent_open_if_enabled()` gates on local bus transport + ask-password intent.
- **Dependencies**: exec/path/pidref/bus/io utilities.
- **Integration role**: Centralized polkit agent startup/teardown for CLI/systemctl-like flows.
- **Risks**
  - If `pkttyagent` missing, behavior silently degrades to no agent.
  - Global static `agent_pidref` means singleton semantics.
- **Study notes**: Review `shall_fork_agent()` behavior in related file for policy details.

## FILE: `sources/base-system/systemd/src/shared/polkit-agent.h`
- **Purpose**: Public API for opening/closing conditional polkit agent.
- **Integration role**: Entry point for commands that may require interactive local authorization.
- **Risk/study note**: `open_if_enabled` requires correct caller transport/ask-password flags.

## FILE: `sources/base-system/systemd/src/shared/portable-util.c`
- **Purpose**: Resolve portable profile search directories and profile file locations by runtime scope.
- **Important symbols/config**
  - `portable_profile_dirs()` switches by `RuntimeScope` (system/user/global), includes XDG config/runtime paths for user scope.
  - `find_portable_profile()` maps `(name, unit)` to `name/<unit-suffix>.conf` across dirs.
- **Dependencies**: XDG path lookup, `strv`, `access_nofollow()`.
- **Integration role**: Locator for portable service profile configs.
- **Risks**
  - Requires unit with `.` suffix (assert); malformed unit names are programmer errors.
  - User runtime dir may be absent (`-ENXIO`) and is intentionally tolerated.
- **Study notes**: Pair with portable-service consumers to see how profile precedence is handled.

## FILE: `sources/base-system/systemd/src/shared/portable-util.h`
- **Purpose**: Declarations + `PORTABLE_PROFILE_DIRS` macro (`CONF_PATHS_NULSTR`).
- **Integration role**: Shared profile discovery contract.
- **Risk/study note**: Scope handling is core to config precedence; ensure callers pass correct `RuntimeScope`.

## FILE: `sources/base-system/systemd/src/shared/pretty-print.c`
- **Purpose**: Terminal presentation toolkit: clickable links, config cat output formatting, separators, progress bars, tint heuristics.
- **Important symbols/config**
  - `urlify_enabled()` (`SYSTEMD_URLIFY` / color fallback), OSC8 safety checks (`url_suitable_for_osc8`).
  - `cat_file*()` family: colored rendering with section/comment/directive treatment and TLDR mode.
  - `conf_files_cat()` infers config layout/type via `guess_type()`.
  - Progress functions emit Windows Terminal OSC progress and styled bars.
  - Tint controls via `terminal_tint_color()` and `shall_tint_background()` (`SYSTEMD_TINT_BACKGROUND`).
- **Dependencies**: terminal/color/conf-file/path/utf8/fileio/env helpers.
- **Integration role**: Reused by many command-line tools for consistent readable output.
- **Risks**
  - ANSI/OSC behavior differs across terminals.
  - `guess_type()` embeds policy/special cases; missing new config families risks wrong discovery.
- **Study notes**: Follow `CatFlags` flows to understand TLDR/section interactions.

## FILE: `sources/base-system/systemd/src/shared/pretty-print.h`
- **Purpose**: Exposes formatting/URL/progress APIs and helper macros for color marks and buffered output.
- **Important symbols**
  - `CatFlags`, `RED_CROSS_MARK()/GREEN_CHECK_MARK()`, `WITH_BUFFERED_STDERR/STDOUT`.
- **Integration role**: Shared formatting contract.
- **Risk/study note**: Buffering helpers change stream mode temporarily; intended mostly for stderr output bursts.

## FILE: `sources/base-system/systemd/src/shared/printk-util.c`
- **Purpose**: Read/write `kernel.printk` sysctl current console loglevel.
- **Important symbols**
  - `sysctl_printk_read()` reads first token only from `kernel/printk`.
  - `sysctl_printk_write(int)` writes target level.
- **Dependencies**: sysctl, parsing, logging helpers.
- **Integration role**: Used where temporary loglevel adjustments are needed.
- **Risks**
  - Requires privileges; failures logged at debug.
  - Parsing assumes standard sysctl format with first field numeric.
- **Study notes**: Check call sites for restore-on-exit patterns.

## FILE: `sources/base-system/systemd/src/shared/printk-util.h`
- **Purpose**: Tiny API declaration header for printk sysctl helpers.
- **Integration role**: Narrow dependency surface for callers.
- **Risk/study note**: Return conventions are errno-style; caller must distinguish value vs error.

## FILE: `sources/base-system/systemd/src/shared/prompt-util.c`
- **Purpose**: Interactive prompting framework with completion/menu/list selection, terminal “chrome”, and console muting via varlink.
- **Important symbols/config**
  - `prompt_loop()` supports skip/list hints, numeric menu selection, validation callback, refresh callback, fuzzy closest suggestion.
  - `PromptFlags` drive UX behavior.
  - `chrome_show()/chrome_hide()` manage top/bottom colored bars and terminal scroll region.
  - `mute_console()` keeps a varlink connection to `io.systemd.MuteConsole` service to maintain mute state.
- **Dependencies**: ask-string/menu utilities, os-release parsing, varlink/event/json helpers, terminal utilities.
- **Integration role**: Shared UI layer for TTY-driven setup/selection flows.
- **Risks**
  - Terminal control sequences can misbehave on non-compliant terminals.
  - `chrome_visible` global state implies non-reentrant behavior.
- **Study notes**: Follow varlink reply handler (`vl_on_reply`) to understand mute lifetime semantics.

## FILE: `sources/base-system/systemd/src/shared/prompt-util.h`
- **Purpose**: Prompt/chrome/mute API and `PromptFlags`.
- **Integration role**: Defines extensible prompt loop hooks (`is_valid`, `refresh`) used by higher-level interactive commands.
- **Risk/study note**: Flags interplay can hide validation/help messages; callers should choose UX intentionally.

## FILE: `sources/base-system/systemd/src/shared/ptyfwd.c`
- **Purpose**: Stateful PTY forwarder bridging stdin/stdout and PTY master with event-driven nonblocking IO, escape hotkeys, and ANSI sequence rewriting (background tint/title policy).
- **Important symbols/config**
  - `PTYForward` state machine tracks IO readiness, buffers, hangups, ANSI parsing states, title/background settings.
  - Escape protocol: triple `^]` within 1s exits; `^]^]<letter>` hotkey dispatch.
  - `pty_forward_ansi_process()` parses ESC/CSI/OSC, patches reset/background/title sequences.
  - `pty_forward_new()` sets up fd modes, termios raw handling, SIGWINCH forwarding, event sources.
  - `pty_forward_drain()` completes when buffers and kernel PTY queues are empty.
- **Dependencies**: `sd-event`, terminal/ANSI/hostname/time/io/fd utilities.
- **Integration role**: Underpins interactive exec/shell forwarding behavior for systemd tooling.
- **Risks**
  - Complex buffering/state transitions; subtle races on hangup/drain/partial writes.
  - ANSI parser deliberately bounded but still security-sensitive for hostile output streams.
  - Terminal mode restoration must succeed to avoid user session side effects.
- **Study notes**
  - Review `do_shovel()` loop and `pty_forward_done()` cleanup for lifecycle correctness.
  - Flags `IGNORE_VHANGUP` and `TRANSPARENT` significantly alter behavior.

## FILE: `sources/base-system/systemd/src/shared/ptyfwd.h`
- **Purpose**: PTY forwarder public API, flags, and callback hooks.
- **Important symbols**
  - `PTYForwardFlags`, `pty_forward_signals`, setters for hangup/hotkey/size/background/title.
- **Integration role**: Control surface for interactive process front-ends.
- **Risk/study note**: Some setters (`set_title`) are invalid after shoveling starts (`-EBUSY`).

## FILE: `sources/base-system/systemd/src/shared/qmp-client.c`
- **Purpose**: Async/sync QEMU QMP JSON client over `JsonStream` with command slot tracking, event callbacks, future/fiber integration, and disconnect handling.
- **Important symbols/config**
  - `QmpClient` state: running/disconnected; `slots` indexed by request id.
  - `qmp_client_process()` pump order: write → dispatch → parse → read → disconnect test.
  - `qmp_client_send()` assigns monotonic ids, enqueues JSON (+ optional FD passing), creates `QmpSlot`.
  - Synchronous path: `qmp_client_call()` uses slot with `callback=NULL`; async path: `qmp_client_invoke()`.
  - Future path: `qmp_client_call_future()` + `future_get_qmp_reply()`.
  - On connect, eagerly queues `qmp_capabilities`; failure forces disconnect.
  - Unexpected disconnect triggers fail-pending + synthetic `SHUTDOWN` event.
- **Dependencies**: `sd-event`, `sd-future`, `sd-json`, `json-stream`, set/siphash utilities.
- **Integration role**: Foundation for VM management components speaking QMP.
- **Risks**
  - Concurrency/lifetime complexity (floating vs non-floating slots, callback reentrancy).
  - Distinguishing transport errors vs QMP-level errors (`-EIO + desc`) is subtle.
  - Backpressure cap (`-ENOBUFS`) is intentionally non-disconnecting but must be handled by callers.
- **Study notes**
  - Key invariants: disconnected is terminal; pending slots drained on disconnect.
  - Fiber-aware call path avoids deadlocks when sharing event loop.

## FILE: `sources/base-system/systemd/src/shared/qmp-client.h`
- **Purpose**: QMP client API/types/macros for callback-driven and synchronous invocation.
- **Important symbols**
  - `qmp_command_callback_t` error contract, `QmpClientArgs` + `QMP_CLIENT_ARGS*` helpers.
  - lifecycle APIs (`connect_fd`, `attach_event`, `process`, `wait`, `is_idle`, `is_disconnected`).
  - future API and `qmp_schema_has_member()`.
- **Integration role**: Primary contract for QMP consumers.
- **Risk/study note**: Ownership/consumption semantics for passed FDs are explicit and important.

## FILE: `sources/base-system/systemd/src/shared/qrcode-util.c`
- **Purpose**: Optional QR code rendering in terminal using `libqrencode`, with Unicode block drawing and optional cursor positioning.
- **Important symbols/config**
  - `dlopen_qrencode()` loads `libqrencode.so.4` or `.3`.
  - `print_qrcode_full()` checks UTF-8 locale and (optionally) color-capable TTY.
  - Renderer packs two QR rows into half-block characters and draws a border.
- **Dependencies**: qrencode (optional), terminal cursor helpers, color/log/locale utilities.
- **Integration role**: UX utility for displaying links/tokens in scannable QR form.
- **Risks**
  - Cursor-position mode assumes terminal dimension/capabilities; bad values can misplace output.
  - Non-UTF8 or no-color environments return `-EOPNOTSUPP`.
- **Study notes**: Header placement and row/column clipping logic is important for full-screen UIs.

## FILE: `sources/base-system/systemd/src/shared/qrcode-util.h`
- **Purpose**: QR printing API with convenience wrapper.
- **Important symbols**
  - `print_qrcode_full(...)`, `print_qrcode(...)`, `dlopen_qrencode()`.
- **Integration role**: Enables call sites to use default/simple or positioned rendering modes.
- **Risk/study note**: Wrapper enforces `check_tty=true`; callers needing file output should use full API.

## FILE: `sources/base-system/systemd/src/shared/quota-util.c`
- **Purpose**: Quota helpers with kernel compatibility fallback and project-id specific operations.
- **Important symbols/config**
  - `quotactl_fd_with_fallback()` uses `quotactl_fd()` when available, else resolves block device node and calls path-based `quotactl()`.
  - `quota_query_proj_id()` returns boolean-ish presence semantics and zeroes output for unsupported/unprivileged/absent cases.
  - `quota_proj_id_set_recursive()` optionally verifies exclusivity (`dqb_curinodes == 1`) before recursive tagging.
  - `quota_dqblk_is_populated()` checks validity bits and non-zero limits/usage/timers.
- **Dependencies**: quota syscalls, block device and project-id helpers (`set_proj_id*`), device name resolution.
- **Integration role**: Shared quota/plumbing for filesystem and resource-management code.
- **Risks**
  - Fallback path relies on device-node resolution; may fail on atypical mounts/devices.
  - Boolean return style (`true/false` as int) requires careful caller checks.
- **Study notes**: Verify call sites interpret `false` vs negative errno correctly.

## FILE: `sources/base-system/systemd/src/shared/quota-util.h`
- **Purpose**: Quota helper declarations plus `QCMD_FIXED()` wrapper.
- **Important symbols/config**
  - `QCMD_FIXED()` documents and encapsulates UB concerns around `QCMD()` integer ranges on 32-bit `int`.
- **Integration role**: Safer quota command construction and shared APIs.
- **Risk/study note**: Wrapper suppresses sanitizer noise but does not eliminate kernel-header UB roots.

