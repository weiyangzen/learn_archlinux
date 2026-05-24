# Research: sources/base-system/systemd/src/shared/log-assert-critical.c

Source group: `group-008817-9741829a178a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/shared/libfido2-util.c`
- **Purpose:** Runtime FIDO2 support layer for systemd: dynamic load of `libfido2`, token capability checks, credential enrollment, HMAC-secret retrieval, device listing/discovery.
- **Important symbols/configuration:** `dlopen_libfido2()`, `verify_features()`, `fido2_use_hmac_hash()`, `fido2_generate_hmac_hash()`, `fido2_list_devices()`, `fido2_find_device_auto()`, `Fido2EnrollFlags`; guarded by `#if HAVE_LIBFIDO2`; fallback define for `FIDO_ERR_UV_BLOCKED`.
- **Dependencies:** Heavy use of `dlfcn-util` (`DLSYM_PROTOTYPE` + `sym_*` calls), libfido2 API objects (`fido_dev_t`, `fido_assert_t`, `fido_cred_t`), systemd helpers (`ask_password_auto`, plymouth helpers, string/strv/iovec/log utilities).
- **Integration role:** Bridges higher-level enrollment/unlock logic to hardware tokens while mapping libfido2 errors to errno/log semantics and handling compatibility quirks (UP/PIN/UV retry paths, non-standard token behavior).
- **Risks:** Many token-specific branches and retries; subtle behavior differences when UV/UP/PIN flags interact; pre-flight checks intentionally skip some UV paths; relies on runtime symbol availability and permissive handling of some authenticator spec deviations.
- **Study notes:** Error-mapping helpers and retry loops are central; compare enrollment path vs unlock path carefully (they differ in when PIN is collected and when UP/UV gets forced).

### `sources/base-system/systemd/src/shared/libfido2-util.h`
- **Purpose:** Public/shared interface for FIDO2 helpers and flag definitions.
- **Important symbols/configuration:** `FIDO2_SALT_SIZE`, `Fido2EnrollFlags`, APIs `fido2_use_hmac_hash()`, `fido2_generate_hmac_hash()`, `fido2_list_devices()`, `fido2_find_device_auto()`, `fido2_have_device()`, `parse_fido2_algorithm()`.
- **Dependencies:** `shared-forward.h`; under `HAVE_LIBFIDO2` includes `<fido.h>` and `dlfcn-util.h`, declares all imported libfido2 symbols.
- **Integration role:** Defines stable contract for other systemd components while isolating optional libfido2 linkage behind conditional compilation.
- **Risks:** ABI/API expectations depend on matching symbol list with `.c`; compile-time `HAVE_LIBFIDO2` changes behavior significantly (`-EOPNOTSUPP` fallbacks).

### `sources/base-system/systemd/src/shared/libmount-util.c`
- **Purpose:** Runtime-loaded libmount utilities for parsing mount tables and checking mount-tree relationships.
- **Important symbols/configuration:** `dlopen_libmount()`, `libmount_parse_full()`, `libmount_parse_fstab()`, `libmount_is_leaf()`; all under `HAVE_LIBMOUNT`.
- **Dependencies:** `sd-dlopen`/`dlfcn-util` symbol loading, libmount iter/table APIs, `fstab_path()` from `fstab-util.h`, systemd logging.
- **Integration role:** Lets callers use mount parsing uniformly without hard-linking libmount at build/runtime in unsupported setups.
- **Risks:** Parse path/source selection has nuanced behavior (`mnt_table_parse_mtab` only when both null); error codes are mostly raw libmount negatives, so caller handling must be consistent.

### `sources/base-system/systemd/src/shared/libmount-util.h`
- **Purpose:** Header contract for dynamic libmount symbol access and parsing helper APIs.
- **Important symbols/configuration:** `extern DLSYM_PROTOTYPE(...)` declarations; cleanup helpers `mnt_free_tablep`/`mnt_free_iterp`; inline wrappers `libmount_parse_mountinfo()` and `libmount_parse_with_utab()`.
- **Dependencies:** Under `HAVE_LIBMOUNT` includes `<libmount.h>` and `dlfcn-util.h`; provides stub for `sym_mnt_unref_monitor` when unavailable.
- **Integration role:** Centralizes optional-libmount boundary and RAII patterns for callers.
- **Risks:** Header ordering note (“after sys/mount.h”) is important; misuse can cause type conflicts.

### `sources/base-system/systemd/src/shared/libshared.sym`
- **Purpose:** Linker version script for shared library symbol visibility.
- **Important symbols/configuration:** `SD_SHARED { global: *; };`
- **Dependencies:** Toolchain/linker behavior.
- **Integration role:** Exports all symbols in this map scope.
- **Risks:** Broad export (`*`) can enlarge ABI surface and make symbol hygiene/versioning harder.

### `sources/base-system/systemd/src/shared/local-addresses.c`
- **Purpose:** Netlink-based discovery of local interface addresses, default gateways, and likely outbound source addresses.
- **Important symbols/configuration:** `local_addresses()`, `local_gateways()`, `local_outbounds()`, `address_compare()`, dedup via `suppress_duplicates()`, multipath parsing via `parse_nexthops()`.
- **Dependencies:** `sd-netlink` route/address APIs, netlink attribute parsing, socket helpers (`socket_set_unicast_if`, `socket_bind_to_ifindex`), address utilities.
- **Integration role:** Provides normalized/sorted/de-duplicated address sets used by higher-level networking logic.
- **Risks:** Complex route parsing (`RTA_GATEWAY`, `RTA_VIA`, `RTA_MULTIPATH`) and kernel-behavior workarounds; outbound inference depends on connect/getsockname heuristics and privileges.
- **Study notes:** Understand filtering rules (deprecated/tentative addresses, default-route-only, AF handling) and why `prefsrc` is preferred before probing sockets.

### `sources/base-system/systemd/src/shared/local-addresses.h`
- **Purpose:** Declares local networking address model and query APIs.
- **Important symbols/configuration:** `struct local_address` fields (`ifindex`, `scope`, `priority`, `weight`, `family`, `address`, `prefsrc`); APIs for add/query/gateway/outbound sets.
- **Dependencies:** `sd_netlink` forward types and `in_addr_union`.
- **Integration role:** Shared data contract for callers consuming discovered address/gateway/outbound lists.
- **Risks:** Caller must respect ownership/allocation conventions and handle returned counts vs pointers correctly.

### `sources/base-system/systemd/src/shared/locale-setup.c`
- **Purpose:** Locale context loading/merging/saving and environment setup from cmdline, `/etc/locale.conf`, environment, and EFI `PlatformLang`.
- **Important symbols/configuration:** `LocaleContext` lifecycle (`locale_context_clear/load/save/build_env/merge/take/equal`), `locale_setup()`, `etc_locale_conf()`, `etc_vconsole_conf()`, `locale_lang_from_efi()`.
- **Dependencies:** env file parsing/writing, proc cmdline parsing, locale utilities, EFI variable access, stat caching (`stat_inode_unmodified`), string/strv helpers.
- **Integration role:** Central locale policy layer used during early userspace/service setup to construct effective locale environment.
- **Risks:** Source precedence is subtle (`proc` > `locale.conf` > env per load path); caching and “unchanged inode” optimization can surprise if file replacement semantics differ; EFI language conversion is intentionally narrow (`xx-XX` only).
- **Study notes:** `locale_context_load()` finalization behavior (clears on none/error) and optional simplification are key to understanding downstream env output.

### `sources/base-system/systemd/src/shared/locale-setup.h`
- **Purpose:** Public declarations for locale context and EFI-derived locale helpers.
- **Important symbols/configuration:** `LocaleContext`, `LocaleLoadFlag`, `LocaleLangFromEfiFlags`, and all locale setup APIs.
- **Dependencies:** `locale-util.h`, `shared-forward.h`, `struct stat`.
- **Integration role:** Defines stable interface for components that manipulate locale state and persisted locale config paths.
- **Risks:** Flag combinations materially change load behavior; callers must provide correctly sized locale arrays (`_VARIABLE_LC_MAX`).

### `sources/base-system/systemd/src/shared/log-assert-critical.c`
- **Purpose:** Controls whether `assert_return`-style failures are treated as critical, with env override.
- **Important symbols/configuration:** static `assert_return_is_critical` defaulting to `BUILD_MODE_DEVELOPER`; setters/getter; env key `SYSTEMD_ASSERT_RETURN_IS_CRITICAL`.
- **Dependencies:** `secure_getenv_bool()`, logging utilities.
- **Integration role:** Small runtime policy switch to adjust assertion severity without rebuilding.
- **Risks:** Cached env parse result (`static cached`) means later env changes in-process are ignored.

### `sources/base-system/systemd/src/shared/log-assert-critical.h`
- **Purpose:** Declarations for assert-critical runtime toggles.
- **Important symbols/configuration:** `log_set_assert_return_is_critical()`, `log_set_assert_return_is_critical_from_env()`.
- **Dependencies:** `basic-forward.h`.
- **Integration role:** Exposes assertion policy controls across modules.
- **Risks:** No getter declared here (getter exists in `.c`), so include-site expectations must match available declarations elsewhere.

### `sources/base-system/systemd/src/shared/log-link.h`
- **Purpose:** Logging macros that attach interface/link metadata (`INTERFACE=`) to log entries.
- **Important symbols/configuration:** `log_interface_*`, `log_link_*`, `LOG_LINK_MESSAGE`, `LOG_LINK_INTERFACE`; `_zerook` vs non-zero error variants.
- **Dependencies:** `log.h`; assumes a `Link` struct with `ifname`.
- **Integration role:** Standardizes network-link-scoped logging format across components.
- **Risks:** Macro contract on `Link` shape is implicit; misuse with wrong type/member names will fail at compile time or log bad metadata.

### `sources/base-system/systemd/src/shared/logs-show.c`
- **Purpose:** Core journal rendering/filtering engine for multiple output modes (short/verbose/export/json/cat), unit/invocation/boot matching, and ID discovery.
- **Important symbols/configuration:** `show_journal_entry()`, `show_journal()`, mode dispatch table `output_funcs[]`; parsers (`parse_field[v]`), formatters (`output_short/verbose/export/json/cat`), JSON builder (`journal_entry_to_json()`), match helpers (`add_matches_for_*`), ID traversal (`discover_next_id()`, `journal_find_log_id()`, `journal_get_log_ids()`).
- **Dependencies:** `sd-journal`, `sd-json`, `sd-id128`, terminal/url/color helpers, sets/hashmaps, timestamp utilities, journal internals.
- **Integration role:** Shared implementation behind `journalctl`-like viewing behavior and programmatic log querying by unit/boot/invocation.
- **Risks:** Very stateful and mode-dependent; many corruption-tolerant branches (`-EBADMSG`, `-EADDRNOTAVAIL`) can hide malformed entries by design; ID discovery across corrupted journals is complex and easy to regress.
- **Study notes:** The boot/invocation traversal logic (`set_matches_for_discover_id` + `discover_next_id`) is the highest-value area for correctness review.

### `sources/base-system/systemd/src/shared/logs-show.h`
- **Purpose:** Public API for journal display, matching, JSON conversion, and log-id navigation.
- **Important symbols/configuration:** `LogId`, `LogIdType`, output/show functions, match helpers, `MatchUnitFlag`, discovery APIs, convenience inline wrappers (`journal_find_boot`, `journal_get_boots`), `journal_browse_prepare()`.
- **Dependencies:** `sd-id128.h`, `shared-forward.h`.
- **Integration role:** Defines the contract consumed by tools/components that need structured journal viewing and boot/invocation navigation.
- **Risks:** API has many optional parameters with mode/type-dependent requirements; misuse (e.g., missing `unit` for invocation queries) can lead to hard-to-debug failures.

