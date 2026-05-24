# Research: sources/base-system/systemd/src/shared/verb-log-control.c

Source group: `group-008828-c7509193a078`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/shared/vconsole-util.c`
- **Purpose:** Converts and serializes keyboard settings between Linux virtual console (`VCContext`) and X11 (`X11Context`), plus language/EFI fallback lookups.
- **Important symbols/config:** `X11Context`/`VCContext` lifecycle helpers; `vconsole_convert_to_x11()`, `x11_convert_to_vconsole()`, `find_converted_keymap()`, `find_legacy_keymap()`, `find_vconsole_keymap_for_bcp47()`, `vconsole_keymap_from_efi()`, `vconsole_serialize()`.
- **Configuration inputs:** `SYSTEMD_KBD_MODEL_MAP`, `SYSTEMD_LANGUAGE_FALLBACK_MAP`; optional 6th column (BCP47 tags) in kbd map; EFI `LoaderKeyboardLayout`.
- **Dependencies:** file parsing (`read_stripped_line`, `strv_split_full`), keymap directory discovery (`keymap_directories`), EFI helpers, string safety helpers.
- **Integration role:** Shared conversion backend used by components that synchronize `/etc/vconsole.conf`-style values with XKB settings and boot-time firmware hints.
- **Risks:** Heuristic matching can pick “best effort” rather than exact intent; malformed map rows are skipped silently (debug log only); fallback defaults (`microsoftpro`, `terminate:ctrl_alt_bksp`) may be surprising.

## FILE: `sources/base-system/systemd/src/shared/vconsole-util.h`
- **Purpose:** Public API for vconsole/X11 context types and conversion helpers.
- **Important symbols/config:** `X11Context`, `VCContext`, `X11VerifyCallback`, conversion/find/serialize function declarations.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Contract layer used by callers in shared/system tools.
- **Risks:** Callers must manage ownership correctly (copy/clear/replace APIs are manual).

## FILE: `sources/base-system/systemd/src/shared/verb-log-control.c`
- **Purpose:** Common implementation for `*-log-level` / `*-log-target` verbs over D-Bus `org.freedesktop.LogControl1`.
- **Important symbols/config:** `verb_log_control_common()`, `BusLocator` to `/org/freedesktop/LogControl1`; property names `LogLevel` / `LogTarget`.
- **Dependencies:** sd-bus, bus property helpers, log-level parser.
- **Integration role:** Reusable command verb backend across systemd CLI tools.
- **Risks:** Verb suffix detection (`endswith`) is string-convention based; wrong verb naming can misroute behavior.

## FILE: `sources/base-system/systemd/src/shared/verb-log-control.h`
- **Purpose:** Declaration for shared log-control verb helper.
- **Important symbols/config:** `verb_log_control_common(...)`.
- **Integration role:** Include point for tools exposing log-control verbs.

## FILE: `sources/base-system/systemd/src/shared/verbs.c`
- **Purpose:** Generic verb dispatch/help framework for command-line subcommands.
- **Important symbols/config:** `running_in_chroot_or_offline()`, `should_bypass()`, `verbs_find_verb()`, `_dispatch_verb()`, `_verbs_get_help_table()`.
- **Dependencies:** env parsing, table formatting, fuzzy closest-match (`strv_find_closest`), chroot detection.
- **Integration role:** Central execution path for many systemd-style CLIs with consistent argument validation and help rendering.
- **Risks:** `min_args`/`max_args` are checked against argv count including verb token; group-marker metadata must be arranged correctly in verb arrays.

## FILE: `sources/base-system/systemd/src/shared/verbs.h`
- **Purpose:** Verb model/macros and linker-section registration mechanism.
- **Important symbols/config:** `Verb`, `VerbFlags`, `VERB*` macros, `VERB_GROUP`, section bounds `__start_SYSTEMD_VERBS`/`__stop_SYSTEMD_VERBS`.
- **Dependencies:** compiler/linker attributes via macros.
- **Integration role:** Declarative verb registration used at compile/link time.
- **Risks:** Section-order assumptions and macro misuse can hide verbs or break grouping/help visibility.

## FILE: `sources/base-system/systemd/src/shared/vlan-util.c`
- **Purpose:** VLAN ID/range parsing and config-parser hooks.
- **Important symbols/config:** `parse_vlanid()`, `parse_vid_range()`, `config_parse_vlanid()`, `config_parse_default_port_vlanid()`.
- **Dependencies:** numeric parsers (`safe_atou16`, `parse_range`), logging (`log_syntax`).
- **Integration role:** Shared parser for network config stanzas.
- **Risks:** Parser logs and ignores invalid values (non-fatal), which can mask misconfiguration unless logs are monitored.

## FILE: `sources/base-system/systemd/src/shared/vlan-util.h`
- **Purpose:** VLAN constants/validation and parser declarations.
- **Important symbols/config:** `VLANID_MAX=4094`, `VLANID_INVALID`, `vlanid_is_valid()`.
- **Integration role:** Shared header for networking components requiring VLAN parsing.

## FILE: `sources/base-system/systemd/src/shared/volatile-util.c`
- **Purpose:** Reads `systemd.volatile` kernel cmdline and maps to `VolatileMode`.
- **Important symbols/config:** `query_volatile_mode()`, string table for `no|yes|state|overlay`.
- **Dependencies:** proc cmdline reader and string-table macros.
- **Integration role:** Boot-time mode selection for volatile root/state behavior.
- **Risks:** Invalid mode propagates as error; “key present without value” maps to `VOLATILE_YES`.

## FILE: `sources/base-system/systemd/src/shared/volatile-util.h`
- **Purpose:** Enum/API for volatile mode handling.
- **Important symbols/config:** `VolatileMode` enum and lookup declarations.
- **Integration role:** Shared type contract for consumers of volatile mode policy.

## FILE: `sources/base-system/systemd/src/shared/vpick.c`
- **Purpose:** Versioned-path picker for `.v` layouts and wildcard patterns, selecting best candidate by version/arch/tries/type.
- **Important symbols/config:** `path_pick()`, `path_pick_update_warn()`, `path_uses_vpick()`, `pick_result_compare()`, `.v` pattern logic (`NAME.SFX.v`, `NAME___.SFX`), tries suffix parsing (`+left[-done]`).
- **Dependencies:** path/chase/stat helpers, directory recursion, architecture/version parsers, logging.
- **Integration role:** Core resolver for versioned images/artifacts (raw images, directories, `.mstack`), enabling robust “latest/best” selection.
- **Risks:** Complex precedence rules can be non-obvious; selection is heuristic under underspecified filters; behavior depends on filename validity/version grammar and architecture parsing.

## FILE: `sources/base-system/systemd/src/shared/vpick.h`
- **Purpose:** Public interface for vpick resolver.
- **Important symbols/config:** `PickFlags` (`PICK_ARCHITECTURE`, `PICK_TRIES`, `PICK_RESOLVE`), `PickFilter`, `PickResult`, predefined filters (`pick_filter_image_raw/dir/mstack/any`).
- **Integration role:** API used by callers that need dynamic artifact selection.
- **Risks:** Callers must clean `PickResult` with `pick_result_done()` to avoid leaks/fd retention.

## FILE: `sources/base-system/systemd/src/shared/wall.c`
- **Purpose:** Broadcasts wall messages to logged-in terminals via utmp or logind session enumeration.
- **Important symbols/config:** `wall()`, `wall_utmp()`, `wall_logind()`, terminal write timeout `TIMEOUT_USEC=50ms`.
- **Dependencies:** utmp/logind APIs, tty/path/user/time helpers.
- **Integration role:** Shared broadcast primitive for administrative/system messages.
- **Risks:** Best-effort delivery; per-tty writes can fail; behavior compiled out unless `ENABLE_UTMP || ENABLE_LOGIND`.

## FILE: `sources/base-system/systemd/src/shared/wall.h`
- **Purpose:** Declares wall API, with no-op inline fallback when feature flags are disabled.
- **Important symbols/config:** Conditional `wall(...)` declaration/inline.
- **Integration role:** Stable callsite API independent of build toggles.

## FILE: `sources/base-system/systemd/src/shared/watchdog.c`
- **Purpose:** Manages hardware watchdog lifecycle: open/configure/ping/pretimeout/governor/report/close.
- **Important symbols/config:** global state (`watchdog_fd`, device, timeout/pretimeout, ping timestamps), `watchdog_setup()`, `watchdog_ping()`, `watchdog_setup_pretimeout[_governor]()`, `watchdog_report_if_missing()`, `watchdog_close()`.
- **Dependencies:** Linux watchdog ioctls, sysfs (`/sys/dev/char/.../pretimeout_governor`), ratelimiting, structured logging with message IDs.
- **Integration role:** Shared watchdog backend for PID1/runtime supervision loops.
- **Risks:** Stateful singleton (not reentrant/thread-safe); ioctl/sysfs support is driver-dependent; repeated ping failures trigger automatic close after threshold; timing logic changes when pretimeout is active.

## FILE: `sources/base-system/systemd/src/shared/watchdog.h`
- **Purpose:** Public watchdog control/query API.
- **Important symbols/config:** device getter/setter, setup/ping/close, `watchdog_runtime_wait()`, last-ping timestamp APIs.
- **Integration role:** Interface boundary for consumers needing watchdog servicing.

## FILE: `sources/base-system/systemd/src/shared/web-util.c`
- **Purpose:** Lightweight validators for URLs and selected HTTP header fields.
- **Important symbols/config:** `http_url_is_valid()`, `file_url_is_valid()`, `documentation_url_is_valid()`, `http_header_valid()`, `http_etag_is_valid()`.
- **Dependencies:** ASCII/string helpers only.
- **Integration role:** Input sanitation for metadata/config fields referencing docs/web resources.
- **Risks:** Intentionally shallow checks (not full RFC parsing); accepts structurally simple but semantically dubious values.

## FILE: `sources/base-system/systemd/src/shared/web-util.h`
- **Purpose:** Declarations for web/documentation/header validation helpers.
- **Important symbols/config:** `_pure_` validator prototypes.
- **Integration role:** Shared header for callers needing low-cost URL/header checks.

## FILE: `sources/base-system/systemd/src/shared/wifi-util.c`
- **Purpose:** Queries wifi interface/station metadata over `nl80211` generic netlink.
- **Important symbols/config:** `wifi_get_interface()` (iftype + SSID), `wifi_get_station()` (BSSID), large string tables for `nl80211_iftype` and command names.
- **Dependencies:** `sd-netlink`/genl, nl80211 constants, ether address helpers.
- **Integration role:** Shared runtime probe layer for network status/introspection.
- **Risks:** Graceful “no data” fallbacks may hide capability gaps (e.g., WEXT/non-nl80211); SSID rejected if NUL-containing or zero-length.

## FILE: `sources/base-system/systemd/src/shared/wifi-util.h`
- **Purpose:** Wifi query and nl80211 lookup declarations.
- **Important symbols/config:** interface/station getters; string-table lookup declarations.
- **Integration role:** Shared include for components that need wireless state.

## FILE: `sources/base-system/systemd/src/shared/xml.c`
- **Purpose:** Tokenizer for a simplified XML/HTML-like subset (not full XML parser).
- **Important symbols/config:** `xml_tokenize()`, tokenizer states (`STATE_TEXT`, `STATE_TAG`, `STATE_ATTRIBUTE`), token kinds (`XML_*` in header).
- **Dependencies:** string helpers; no external XML library.
- **Integration role:** Minimal parsing utility for internal formats where full XML compliance is unnecessary.
- **Risks:** No entities/namespaces/full XML semantics; malformed or edge-case markup may error or parse differently than standards-compliant parsers.

## FILE: `sources/base-system/systemd/src/shared/xml.h`
- **Purpose:** Token constants and tokenizer API declaration.
- **Important symbols/config:** `XML_END`, `XML_TEXT`, `XML_TAG_OPEN`, `XML_TAG_CLOSE`, `XML_TAG_CLOSE_EMPTY`, `XML_ATTRIBUTE_NAME`, `XML_ATTRIBUTE_VALUE`; `xml_tokenize(...)`.
- **Integration role:** Public contract for simple token-stream consumers.

