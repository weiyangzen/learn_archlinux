# Research: sources/base-system/networkmanager/src/core/nm-hostname-manager.c

Source group: `group-003940-dd63a15ca386`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `nm-hostname-manager.c`
- **Purpose:** Implements `NMHostnameManager`, a singleton `GObject` that tracks and updates system hostname (static + transient), preferring `systemd-hostnamed` over direct file access.
- **Key symbols/config:** `HOSTNAMED_SERVICE_*`, distro-specific `HOSTNAME_FILE` selection (`/etc/hostname`, `/etc/HOSTNAME`, Gentoo `/etc/conf.d/hostname`), `NM_HOSTNAME_MANAGER_STATIC_HOSTNAME` property, async setters (`nm_hostname_manager_set_static_hostname`, `nm_hostname_manager_set_transient_hostname`).
- **Dependencies:** GLib/GObject/GIO (`GDBusProxy`, `GTask`, `GFileMonitor`), NM utils (`nm_utils_*`, task helpers), optional SELinux labeling (`selabel_lookup`, `setfscreatecon`), platform file APIs (`lstat`, symlink resolution).
- **Integration role:** Bridges hostname state into NM core + D-Bus-exposed settings property; reacts to hostnamed property changes or file monitor events; emits property notify on effective static hostname changes.
- **Risks/edge cases:** Encoding sanitization is defensive but may alter invalid hostnames; symlink monitoring supports only one indirection with warning; hostnamed/file fallback paths must remain behaviorally equivalent; SUSE dynamic-hostname gate (`DHCLIENT_SET_HOSTNAME`) can suppress updates.
- **Study notes:** Track lifecycle: `constructed()` chooses backend, `dispose()` tears down watchers/proxy; static writes use hostnamed when possible, else idle file write with SELinux context preservation and symlink-safe overwrite.

## `nm-hostname-manager.h`
- **Purpose:** Public interface for hostname manager object and APIs used by core components.
- **Key symbols/config:** Type macros, singleton getter `nm_hostname_manager_get()`, property name macro `NM_HOSTNAME_MANAGER_STATIC_HOSTNAME`, callback typedef `NMHostnameManagerSetHostnameCb`.
- **Dependencies:** GLib async types (`GCancellable`, `GAsyncResult`, `GAsyncReadyCallback`) and GObject type system.
- **Integration role:** Defines the contract used by callers to read current static hostname, set static hostname asynchronously, set/get transient hostname via hostnamed-backed path.
- **Risks/edge cases:** API exposes transient hostname getters/setters even when hostnamed is unavailable (implementation returns failure); callers must handle async finish path and nullable hostname semantics.
- **Study notes:** Treat this as a narrow façade; behavior details (fallbacks, monitoring, SELinux) are entirely in `.c`.

## `nm-ip-config.c`
- **Purpose:** Implements abstract `NMIPConfig` plus concrete `NMIP4Config`/`NMIP6Config` D-Bus objects that expose live L3 state (addresses, routes, DNS, gateway, CLAT).
- **Key symbols/config:** Property sets for generic/IP4/IP6 (`AddressData`, `RouteData`, `Gateway`, `DnsPriority`, deprecated legacy properties), notify rate limit `NOTIFY_PLATFORM_RATELIMIT_MSEC=333`, D-Bus interface descriptors (`interface_info_ip4_config`, `interface_info_ip6_config`).
- **Dependencies:** `NML3Cfg` notifications, `NML3ConfigData` getters, NM platform object iteration, D-Bus object export framework (`NMDBusObject`), variant helpers and route/address serialization utils.
- **Integration role:** Converts kernel+policy L3 data into stable D-Bus-visible properties; listens to pre-commit config changes and platform change events; minimizes churn via diffing cached variants and batched notify.
- **Risks/edge cases:** Complex change detection paths can miss/over-notify if property comparison assumptions drift; rate-limiting may delay client-visible updates; IPv4/IPv6 behavior diverges (deprecated formats, DNS URI parsing, CLAT/pref64 fields).
- **Study notes:** Core flow is `_l3cfg_notify_cb` → `_handle_l3cd_changed`/`_handle_platform_change`; best default route selection is metric-based on main-table unicast default route.

## `nm-ip-config.h`
- **Purpose:** Declares `NMIPConfig` base type, private storage layout, constructor helpers, and inline accessors.
- **Key symbols/config:** `NM_IP_CONFIG_L3CFG` construct-only property key, `_NMIPConfigPrivate` cache fields (`v_address_data`, `v_route_data`, `best_default_route`, notify rate-limit state).
- **Dependencies:** `nm-dbus-object.h`, `nm-l3cfg.h`, platform multi-index access through inline helpers.
- **Integration role:** Defines structural contract consumed by `nm-ip-config.c` and subclasses; provides addr-family and ifindex access used broadly in update/serialization code paths.
- **Risks/edge cases:** Private struct is in header (not opaque), so ABI/internal coupling is tight across core compilation units; incorrect class `addr_family` setup would break many family-conditional branches.
- **Study notes:** `nm_ip_config_new()` chooses subtype by family; `nm_ip_config_take_and_unexport_on_idle()` indicates lifecycle is tied to DBus export teardown safety.

## `nm-keep-alive.c`
- **Purpose:** Implements `NMKeepAlive`, a small state machine that tracks whether an entity should be considered alive based on D-Bus client presence and/or connection visibility transitions.
- **Key symbols/config:** `alive` property, arm/disarm lifecycle (`nm_keep_alive_arm`, `nm_keep_alive_disarm`), DBus watch setup (`nm_keep_alive_set_dbus_client_watch`), connection visibility watch (`nm_keep_alive_set_settings_connection_watch_visible`).
- **Dependencies:** `NMSettingsConnection` flags/signals, D-Bus helper calls for `GetNameOwner` and NameOwnerChanged subscription, GLib object/cancellable/signal primitives.
- **Integration role:** Provides reusable liveness gating primitive for core objects that should outlive short operations but terminate when controlling client disappears or profile visibility drops after being visible.
- **Risks/edge cases:** Liveness semantics are intentionally nontrivial (authoritative DBus watch can override visibility logic); async name-owner confirmation race/cancel paths must be correct to avoid false alive/dead transitions.
- **Study notes:** Important invariants: unarmed always alive; disarmed freezes state and frees watches; owner pointer is non-owning and must be explicitly set/cleared by owner lifecycle.

## `nm-keep-alive.h`
- **Purpose:** Public header for constructing and driving keep-alive behavior.
- **Key symbols/config:** Type macros, `NM_KEEP_ALIVE_ALIVE` property name, APIs for arm/disarm/destroy, DBus/connection watch registration, owner accessors including internal `_nm_keep_alive_set_owner`.
- **Dependencies:** GObject type system and forward-declared NM settings/D-Bus types.
- **Integration role:** Contract layer used by owner components to bind keep-alive to session/client/profile events.
- **Risks/edge cases:** `_nm_keep_alive_set_owner` is intentionally restricted; misuse (reassigning owner, not clearing owner before dispose) violates asserts in implementation.
- **Study notes:** Header is minimal; semantics (especially “visible once then invisible => dead”) must be understood from implementation comments.

## `nm-l3-config-data.c`
- **Purpose:** Core mutable/then-sealed L3 configuration container handling addresses, routes, DNS, DHCP lease, proxy, CLAT, MTU, and policy metadata, with dedup indexing and merge/comparison logic.
- **Key symbols/config:** `struct _NML3ConfigData`, add flags (`MERGE`, `EXCLUSIVE`, `APPEND_FORCE`), merge flags (`NO_ROUTES`, `NO_DEFAULT_ROUTES`, `NO_DNS`, `CLONE`), DNS priority flags, best-default-route tracking, sealed ref-counted lifecycle.
- **Dependencies:** NM platform object model (`NMPObject`, route/address comparators), dedup multi-index infra, NM settings parsers, DHCP lease helpers, enum/string utility and checksum/hash utilities.
- **Integration role:** Serves as the canonical data model exchanged between config sources (connection, platform, DHCP, runtime synthesis) and consumers like `NML3Cfg`/`NMIPConfig`/DNS manager; supports deterministic merging and diff/comparison.
- **Risks/edge cases:** Very high complexity; subtle ordering and equality semantics (metric tie-breakers, object-id vs full compare, per-family defaults) can impact route/DNS convergence; mutable cache fields on “const/sealed” objects are intentional but easy to misuse mentally.
- **Study notes:** Anchor on major pipelines: creation (`new_from_connection`/`new_from_platform`), mutation (`add_*`, setters), composition (`merge`), emission helpers (`hash_dns`, logging), and route helpers (dependent onlink/device routes, blacklist generation).

## `nm-l3-config-data.h`
- **Purpose:** Full API surface for `NML3ConfigData` lifecycle, mutation, querying, merge/compare, and iteration macros.
- **Key symbols/config:** Enums for data/add/merge/compare flags, sealed reset helpers (`nm_l3_config_data_reset*`), iterator macros over dedup entries, broad getter/setter family across DNS/routes/MTU/proxy/CLAT/NDISC/DHCP.
- **Dependencies:** Dedup multi API, NM settings enums/types, platform object types.
- **Integration role:** Central contract used across NM core for building and consuming normalized L3 state; also exposes testing helpers (`nmtst_*` accessors).
- **Risks/edge cases:** Large API surface increases misuse risk (wrong addr family, mutating sealed objects, inconsistent merge flags); many functions rely on assertions rather than runtime error handling.
- **Study notes:** Keep a mental split between identity-bearing objects (address/route dedup entries) and side-channel properties (DNS/proxy/flags). Iteration macros are key for performance and consistency across callers.

