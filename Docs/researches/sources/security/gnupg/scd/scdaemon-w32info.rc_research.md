# Research: sources/security/gnupg/scd/scdaemon-w32info.rc

Source group: `group-026480-410724ee59fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/scd/atr.h`
- **Purpose**: Minimal ATR utility interface; exposes `atr_dump(const void *buffer, size_t buflen)` for human-readable decoding of ISO 7816 ATR bytes.
- **Important symbols/config**: Single function prototype, include guard `ATR_H`.
- **Dependencies**: Uses `size_t`; implementation expected elsewhere and consumed by command/APDU paths.
- **Integration role**: Used by command handling (`APDU --dump-atr`) to present ATR diagnostics to clients.
- **Risks**: Header-only visibility; behavior/memory ownership of returned `char *` must be known from implementation to avoid leaks/misuse.
- **Study notes**: Track down `atr_dump` implementation to confirm format, allocator (`malloc`/`es_*`), and caller-free contract.

## `sources/security/gnupg/scd/ccid-driver.c`
- **Purpose**: Full internal CCID-over-USB transport for scdaemon via `libusb`; fallback/minimal reader driver with T=1/APDU/TPDU handling and pinpad secure messaging.
- **Important symbols/config**:  
  `struct ccid_driver_s` (runtime state), `struct ccid_dev_table` (scan results), `CCID_MAX_BUF`, `CCID_CMD_TIMEOUT`, `CCID_MAX_DEVICE`, debug macros, CCID message type enums, `CCID_COMMAND_FAILED`, `CCID_ERROR_CODE`.
- **Dependencies**: `libusb`, optional `npth`, `scdaemon.h`, `iso7816.h`, `ccid-driver.h`; uses GnuPG logging/status hooks when built in-tree.
- **Integration role**:  
  Device discovery (`ccid_dev_scan`, `ccid_get_reader_list`), open/close lifecycle, ATR/powerup (`ccid_get_atr`), APDU exchange (`ccid_transceive`, `ccid_transceive_secure`, `ccid_transceive_escape`), status polling/interrupt callbacks for card removal.
- **Risks**:  
  Large stateful protocol engine with retries/resync paths; subtle sequencing/threading risks around async interrupt transfer and `ccid_usb_thread_is_alive`.  
  Vendor quirks hardcoded (SCM/Cherry/Omnikey/etc.), so regressions are likely when adding new hardware.  
  `compute_edc(..., use_crc)` has CRC path stubbed (`return 0x42`), so CRC-based T=1 is effectively unsupported.  
  Error/timeout handling includes retries and abort sequences; incomplete edge-case coverage can desync host/reader.
- **Study notes**:  
  Map call flow from `ccid_open_reader` → `parse_ccid_descriptor` → `ccid_get_atr` → `ccid_transceive`.  
  Review how APDU-level vs TPDU-level decision is made (`handle->apdu_level`, Omnikey escape hack).  
  Validate callback assumptions (`prompt_cb`/`progress_cb`) and lifetime.

## `sources/security/gnupg/scd/ccid-driver.h`
- **Purpose**: Public interface for the CCID backend and vendor/product IDs used for quirks.
- **Important symbols/config**:  
  Vendor/product constants under `CCID_DRIVER_INCLUDE_USB_IDS`; `ccid_driver_t`; API surface (`scan/open/status/transceive/...`); host/USB/UI error code namespace (`CCID_DRIVER_ERR_*`).
- **Dependencies**: Exposes `gpg_error_t`, `pininfo_t` (from ISO layer), and size types.
- **Integration role**: Contract between higher APDU/scdaemon layers and USB transport implementation.
- **Risks**:  
  `#define CCID_DRIVER_ERR_INCOMPLETE_CARD_RESPONSE = 0x10003` contains `=` and is invalid macro syntax (likely a bug/typo).  
  Declares `ccid_shutdown_reader` but this function is not visible in the provided `.c` snippet, suggesting API drift or missing implementation.
- **Study notes**: Cross-check this header against `apdu.h`/`apdu.c` expected status values and ensure one-to-one mapping with `iso7816.c::map_sw`.

## `sources/security/gnupg/scd/command.c`
- **Purpose**: Assuan command server for scdaemon sessions; dispatches smartcard operations, manages session/card state, locking, status notifications, and PIN cache IPC.
- **Important symbols/config**:  
  `struct server_local_s` (per-session state), `session_list`, `locked_session`, command handlers (`cmd_*`), helpers (`open_card`, `do_reset`, `pin_cb`, `send_status_*`, `pincache_put/get`), limits (`MAXLEN_*`).
- **Dependencies**: `assuan`, `ksba`, `iso7816`, `apdu`, optional `ccid-driver`, app-layer functions (`app_*`), gcrypt for PIN wrapping.
- **Integration role**: Primary control-plane layer between clients (e.g., gpg-agent/gpg) and card/application backends; centralizes protocol compatibility and multi-session behavior.
- **Risks**:  
  Shared mutable global session/lock state can be fragile under concurrency.  
  Many handlers duplicate parse/copy patterns to protect Assuan line buffer reuse; missed copies can cause subtle bugs.  
  Security-sensitive paths (PIN inquiry/caching) rely on strict length/encoding checks and proper memory wiping.
- **Study notes**:  
  Focus on lifecycle: `scd_command_handler` accept/process loop, `do_reset`, lock semantics (`LOCK/UNLOCK/RESTART`).  
  Trace card-removed propagation (`send_client_notifications`, `card_removed` gating in `open_card`).  
  Review PIN cache crypto boundary (`set_key_for_pincache`) and IPC contract (`PINCACHE_GET/PUT`).

## `sources/security/gnupg/scd/iso7816.c`
- **Purpose**: Mid-level ISO 7816 command wrappers over APDU transport, with status-word to `gpg_error_t` mapping and safe buffer ownership handling.
- **Important symbols/config**:  
  `map_sw`, `iso7816_map_sw`; command wrappers for SELECT/VERIFY/PUT/GET/MSE/PSO/auth/keygen/read/update; constants `CMD_*`.
- **Dependencies**: `apdu.h` transport primitives (`apdu_send*`, `apdu_pinpad_*`, `apdu_send_direct`), GnuPG memory/error helpers.
- **Integration role**: Normalizes APDU semantics for app modules and command handlers, translating transport/status details into consistent GnuPG errors.
- **Risks**:  
  Correctness depends on nuanced SW mapping; wrong mapping changes UX/security behavior (PIN blocked vs wrong PIN, etc.).  
  Extended-length and chunked read paths (`read_binary_ext`) are complex and may truncate/loop incorrectly on unusual cards if edge SW behavior differs.
- **Study notes**:  
  Build a map of functions by category: selection, PIN management, crypto ops, data object IO, transparent/record file IO.  
  Verify callers’ expectations for returned data ownership and whether SW bytes are stripped or preserved.

## `sources/security/gnupg/scd/iso7816.h`
- **Purpose**: Public API and constants for ISO 7816 operations used across scdaemon app backends.
- **Important symbols/config**:  
  Command constants (`ISO7816_VERIFY`, etc.), select flags (`ISO7816_SELECT_*`), verify-status public negative codes, `pininfo_t`, full function prototypes.
- **Dependencies**: `gpg_error_t`, `size_t`; conditional include for legacy GNUPG v1.
- **Integration role**: Stable boundary for application drivers (`app-*.c`) and command layer to perform card operations through APDU.
- **Risks**: Verify-status numeric constants are externally visible (“public interface” per comment); changing them breaks protocol compatibility.
- **Study notes**: Keep this header aligned with `iso7816.c` behavior and `ccid-driver` pinpad expectations (`pininfo_t` semantics).

## `sources/security/gnupg/scd/scdaemon-w32info.rc`
- **Purpose**: Windows resource metadata for `scdaemon.exe` (icon, version info, manifest).
- **Important symbols/config**:  
  Includes `w32info-rc.h`; sets `FILEVERSION/PRODUCTVERSION`, localized string table (`040904b0`), icon `gnupg.ico`, manifest `scdaemon.w32-manifest`.
- **Dependencies**: Windows resource compiler (`afxres.h`) and shared common resource macros.
- **Integration role**: Packaging/build-time artifact for Windows binaries; affects file properties and embedded manifest.
- **Risks**: Version/resource mismatches can cause deployment/signing confusion; localization limited to US English block.
- **Study notes**: Confirm values in shared `w32info-rc.h` during release process and ensure manifest path remains valid.

