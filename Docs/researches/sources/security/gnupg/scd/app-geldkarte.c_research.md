# Research: sources/security/gnupg/scd/app-geldkarte.c

Source group: `group-026475-5a0f40f72fe6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/scd/ChangeLog-2011`
- **Purpose:** Historical maintenance log for `scd` (scdaemon) changes from 2002–2011; after 2011-12-01 it explicitly declares migration to Git commit logs.
- **Important symbols/configuration:** No code symbols; key signal is process change: ChangeLog no longer manually maintained.
- **Dependencies:** Documents cross-file evolution (`apdu.c`, `iso7816.c`, `command.c`, app modules, build files, Assuan/PCSC/CCID integration).
- **Integration role:** Primary provenance map for why interfaces and behavior in current files look the way they do (PIN-pad APIs, extended APDU handling, reader reset/status, app dispatch growth).
- **Risks:** Easy to misread as current behavior source; entries are historical snapshots and may be superseded.
- **Study notes:** Use this file to trace intent and regression history, then confirm in current code and git history for final truth.

## FILE: `sources/security/gnupg/scd/Makefile.am`
- **Purpose:** Automake definition for building `scdaemon` and selecting source units/libraries.
- **Important symbols/configuration:** `card_apps`, `scdaemon_SOURCES`, `scdaemon_LDADD`, `AM_CFLAGS`, `AM_CPPFLAGS`, `EXTRA_DIST`; W32 resource object conditional.
- **Dependencies:** `libcommonpth`, `libgcrypt`, `ksba`, `libassuan`, `npth`, `libusb`, `libgpg-error`, `libintl`, `dl`, `net`, `iconv`.
- **Integration role:** Declares the compiled application modules (`app-openpgp`, `app-piv`, `app-nks`, `app-dinsig`, `app-p15`, `app-geldkarte`, `app-sc-hsm`) and low-level transport stack (`apdu`, `ccid-driver`, `iso7816`).
- **Risks:** Feature availability is compile-time gated (`HAVE_W32_SYSTEM`, `HAVE_LIBUSB` in code); link-order/library mismatch can break platform builds.
- **Study notes:** Good entry for architecture scope and module inventory before reading C files.

## FILE: `sources/security/gnupg/scd/apdu.c`
- **Purpose:** Core smartcard transport layer: reader discovery/open/close, slot state, APDU framing, backend dispatch (PC/SC, CCID, optional RAPDU), pinpad operations.
- **Important symbols/configuration:** `MAX_READER`, global `reader_table`, `struct reader_table_s` function-pointer backend vtable, `pcsc` global context, `send_le` (central APDU path), `apdu_send_direct`, `apdu_get_status_internal`, `apdu_connect/disconnect/reset`.
- **Dependencies:** `iso7816.h`, `apdu.h`, `ccid-driver.h`, optional `rapdu.h`, `npth` mutexes, dynamic PC/SC loading via `dlopen/dlsym`, global options from `scdaemon.h` (`opt.*`, debug flags, callbacks).
- **Integration role:** Boundary between application logic (`app-*.c`/`iso7816.c`) and concrete reader transports; normalizes error/status and provides thread-safe slot operations.
- **Risks:** Concurrency complexity (global and per-slot locks), transport-specific behavior divergence, APDU extended/chaining edge cases, large/sensitive PIN flows, dynamic driver ABI mismatch, hotplug state transitions.
- **Study notes:** Focus first on `send_le` decision matrix (short APDU vs extended vs chaining), then backend-specific `*_send_apdu`/`*_get_status`, then lifecycle APIs (`apdu_dev_list_*`, `apdu_open_reader`, `apdu_prepare_exit`).

## FILE: `sources/security/gnupg/scd/apdu.h`
- **Purpose:** Public interface and status-code contract for APDU/reader operations.
- **Important symbols/configuration:** ISO SW constants (`SW_SUCCESS`, `SW_MORE_DATA`, etc.), host pseudo-status codes (`SW_HOST_*`), card status bits (`APDU_CARD_*`), API entry points (`apdu_send*`, `apdu_connect`, pinpad helpers, reader enumeration).
- **Dependencies:** Types from higher-level headers (`gpg_error_t`, `pininfo_t`, callbacks) and implementation in `apdu.c`.
- **Integration role:** Defines stable transport API consumed by `iso7816.c` and app modules; centralizes host-to-card error vocabulary.
- **Risks:** Pseudo-status values are non-card values; callers must not treat all status words as on-card SW1/SW2.
- **Study notes:** Keep this header open while reading `iso7816.c` to track error mapping and command semantics.

## FILE: `sources/security/gnupg/scd/app-common.h`
- **Purpose:** Common card/application abstraction layer for all `app-*.c` modules.
- **Important symbols/configuration:** `card_ctx_s`, `app_ctx_s`, app/card enums (`apptype_t`, `cardtype_t`), operation vtable (`fnc.*`), action/flag constants (`APP_CHANGE_FLAG_*`, `APP_LEARN_FLAG_*`, etc.), helper macros (`APP_CARD`, `app_get_slot`).
- **Dependencies:** `npth`, `ksba`, `ctrl_t` and shared daemon types from `scdaemon.h`, helper modules (`app.c`, `app-help.c`).
- **Integration role:** Contract between core dispatcher (`app.c`/`command.c`) and concrete card applications (OpenPGP, PIV, DINSIG, Geldkarte, etc.).
- **Risks:** State flags (`did_chv*`, `need_reset`, `force_chv1`) are security-sensitive; incorrect app/card switching or ref-count handling can cause stale context use.
- **Study notes:** Treat this as the primary interface spec before reading any individual `app-*.c`.

## FILE: `sources/security/gnupg/scd/app-dinsig.c`
- **Purpose:** DINSIG (DIN V 66291-1 / SigG) application driver: select AID, expose cert/key metadata, read cert, perform signature with PIN verification.
- **Important symbols/configuration:** `app_select_dinsig`, `do_learn_status`, `do_readcert`, `verify_pin`, `do_sign`; hardcoded DINSIG AID and certificate FID `0xC000`; hash-prefix handling for SHA1/RMD160/SHA256.
- **Dependencies:** `iso7816_*` operations, TLV/BER parsing (`parse_ber_header`), cert handling via KSBA, keygrip helper functions from `app-help.c`, user PIN callback.
- **Integration role:** One concrete `app_ctx_s.fnc` implementation plugged into shared app framework.
- **Risks:** Tight assumptions on cert/file layout and single FID; PIN format handling includes fallback encoding heuristics; algorithm/prefix validation is strict and can reject atypical caller input.
- **Study notes:** Verify how `force_chv1=1` interacts with session behavior; compare hash handling with other app drivers for consistency.

## FILE: `sources/security/gnupg/scd/app-geldkarte.c`
- **Purpose:** Read-only Geldkarte app: parses card records and exports descriptive/balance attributes.
- **Important symbols/configuration:** `struct app_local_s` cache, `app_select_geldkarte`, `do_getattr`, `do_learn_status`, `copy_bcd`, `bcd_to_int`; AID for DF_BOERSE_NEU; proprietary `X-*` attribute names.
- **Dependencies:** ISO7816 record/file reads, basic parsing utilities, status output channel.
- **Integration role:** Optional informational app module in unified app framework; no crypto operations, mostly metadata reporting.
- **Risks:** Parsing assumes specific record lengths/encodings; locale strings and numeric formatting are simplistic; values can be missing or malformed on unsupported cards.
- **Study notes:** Good example of lightweight app plugin pattern with local cached state and `GETATTR` dispatch.

## FILE: `sources/security/gnupg/scd/app-help.c`
- **Purpose:** Shared helper utilities for app modules: keygrip extraction, cert-to-pubkey conversion, cert length/header probing, bit counting.
- **Important symbols/configuration:** `app_help_count_bits`, `app_help_get_keygrip_string_pk`, `app_help_get_keygrip_string`, `app_help_pubkey_from_cert`, `app_help_read_length_of_cert`.
- **Dependencies:** `ksba` certificate parsing, `libgcrypt` S-expression/keygrip APIs, BER/TLV parser, `iso7816_read_binary/select_file`.
- **Integration role:** Common glue used across multiple app implementations (notably learn/readkey/readcert flows).
- **Risks:** Certificate wrapper heuristics (SEQUENCE/SET + optional userCertificate container) may fail on nonconforming objects; failure paths must free mixed allocators correctly (`ksba_free` vs `xfree`).
- **Study notes:** Central place for certificate parsing assumptions reused by app drivers; changes here can have broad behavioral impact.

