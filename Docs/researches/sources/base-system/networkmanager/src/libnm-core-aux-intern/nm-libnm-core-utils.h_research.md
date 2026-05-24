# Research: sources/base-system/networkmanager/src/libnm-core-aux-intern/nm-libnm-core-utils.h

Source group: `group-004010-e6d275f6323e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-core-aux-intern/README.md`
- **Purpose:** Defines `libnm-core-aux-intern` as a static helper library that extends `libnm-core-impl` while only using public `libnm` API.
- **Important symbols/config:** Usage rule: include headers via full path (for example `libnm-core-aux-intern/...`) and do **not** add this directory globally to include paths.
- **Dependencies:** Conceptually depends on `libnm-core-impl`/`libnm-core-public` API surface.
- **Integration role:** Shared utility layer usable both inside `libnm-core-impl` and by other static users; contrasted with `libnm-core-aux-extern`.
- **Risks:** Misconfigured include paths could leak internal headers unintentionally and blur API boundaries.
- **Study notes:** This file is the architecture contract for linkage and header visibility.

### `sources/base-system/networkmanager/src/libnm-core-aux-intern/meson.build`
- **Purpose:** Build definition for `nm-core-aux-intern` static library.
- **Important symbols/config:** `static_library('nm-core-aux-intern', ...)` with sources `nm-auth-subject.c`, `nm-libnm-core-utils.c`; local include dir `include_directories('.')`.
- **Dependencies:** `libnm_core_public_dep`, `glib_dep`.
- **Integration role:** Produces the archive linked into internal/core consumers.
- **Risks:** Source list is explicit; new helper files must be manually added or they won’t build.
- **Study notes:** Confirms this module is intentionally static-only.

### `sources/base-system/networkmanager/src/libnm-core-aux-intern/nm-auth-subject.c`
- **Purpose:** Implements `NMAuthSubject` GObject encapsulating requestor identity for auth/polkit flows (internal, unix process, unix session).
- **Important symbols/config:** `NMAuthSubjectPrivate`, construct-only properties (`subject-type`, process/session fields), constructors (`nm_auth_subject_new_*`), `nm_auth_subject_unix_to_polkit_gvariant()`, `constructed()` validation logic.
- **Dependencies:** GLib/GObject, process APIs (`getpid`, `getuid`, `kill`), NM utils (`nm_utils_get_start_time_for_pid`), GVariant for polkit subject payloads.
- **Integration role:** Canonical identity object used to serialize auth subjects toward policy checks and internal permission decisions.
- **Risks:**  
  - Type consistency relies on bitwise-or validation in `set_property`; malformed construction trips `g_return_if_fail`.  
  - UNIX process subjects may fail creation if PID disappeared; behavior differs when `/proc` visibility is restricted (`hidepid`) and start-time becomes `0`.  
  - `nm_auth_subject_unix_to_polkit_gvariant()` assumes only unix-session/process types.
- **Study notes:** `constructed()` is the key correctness gate; read it first when debugging auth-subject creation failures.

### `sources/base-system/networkmanager/src/libnm-core-aux-intern/nm-auth-subject.h`
- **Purpose:** Public declaration of `NMAuthSubject` type and APIs for this internal-aux library.
- **Important symbols/config:** Type macros, `NMAuthSubjectType` bit values (`INTERNAL=1`, `UNIX_PROCESS=2`, `UNIX_SESSION=4`), property-name constants, constructors/getters, polkit-variant conversion API.
- **Dependencies:** GType/GVariant ecosystem.
- **Integration role:** Consumer-facing contract for creating and introspecting auth subjects.
- **Risks:** Enum values are bit-flags while semantic use is “single type”; misuse could create invalid combined states.
- **Study notes:** Property-name macros must match class property registration in `.c`.

### `sources/base-system/networkmanager/src/libnm-core-aux-intern/nm-common-macros.h`
- **Purpose:** Central string/macro constants for auth permission names and shared special-token checks.
- **Important symbols/config:** `NM_AUTH_PERMISSION_*` strings, cloned-MAC keywords (`preserve`, `random`, `stable`, etc.), IAID keywords, inline validators `NM_CLONED_MAC_IS_SPECIAL()` and `NM_IAID_IS_SPECIAL()`.
- **Dependencies:** NM helper macros like `NM_IN_STRSET`.
- **Integration role:** Single source of truth for permission IDs and accepted special literals across utils/settings parsing.
- **Risks:** String drift here can break permission mapping/parsing elsewhere.
- **Study notes:** This header feeds tables in `nm-libnm-core-utils.c`; keep them synchronized.

### `sources/base-system/networkmanager/src/libnm-core-aux-intern/nm-libnm-core-utils.c`
- **Purpose:** Large utility implementation hub for settings normalization, parsing, validation, permission mapping, DNS URI handling, and route/gateway diagnostics.
- **Important symbols/config:**  
  - Bond helpers and enum string parsers (`_nm_setting_bond_*_from_string`, `_to_string`).  
  - VLAN priority parser `nm_utils_vlan_priority_map_parse_str`.  
  - Permission maps: `nm_auth_permission_names_by_idx`, `nm_auth_permission_sorted`, `{to,from}_string`.  
  - Validation functions for DHCP/DSCP/shared DHCP range/lease/user permission token.  
  - Connection helpers `_nm_connection_{ensure,new}_setting`.  
  - `nm_mptcp_flags_normalize`.  
  - DNS URI pipeline: `nm_dns_uri_parse`, `_plain`, `_normalize`.  
  - OVS other-config key/value validators.  
  - Unreachable gateway detection/warning APIs.
- **Dependencies:** GLib, NM core/public setting and connection types, inet/parsing helpers, Linux/net headers, i18n error strings.
- **Integration role:** Shared behavioral core used by libnm/libnm-core paths to keep parsing/validation semantics consistent across daemon and client-facing tools.
- **Risks:**  
  - Multiple string↔enum tables must stay aligned with enum definitions.  
  - DNS parser has nuanced grammar (scheme, IPv6 brackets, scope-id, optional SNI); edge-case regressions are easy.  
  - Unreachable-gateway logic is policy-sensitive and may affect user warnings/activation behavior changes.
- **Study notes:** For onboarding, study by domains: bond parsing, auth-permission mapping, DNS URI parser/normalizer, gateway reachability checks.

### `sources/base-system/networkmanager/src/libnm-core-aux-intern/nm-libnm-core-utils.h`
- **Purpose:** Declaration surface for the shared utils in this module plus related constants and small inline helpers.
- **Important symbols/config:**  
  - Auto-unref helper macros for many NM object types.  
  - Bond-related enums/parsers and option helpers.  
  - VLAN priority helpers, interface flag aggregate, OVS ID constants.  
  - DHCP/permission/lease validation APIs and constants.  
  - MPTCP flag masks/defaults and normalizer declaration.  
  - DNS URI structs/enums/API (`NMDnsServer`, `NMDnsUriScheme`).  
  - Gateway warning APIs and Wi‑Fi frequency/channel bounds.
- **Dependencies:** Broad set of NM setting headers and GLib/NM macro infrastructure.
- **Integration role:** Consolidated internal utility API consumed across components that link this static library.
- **Risks:** Header is dense and cross-cutting; changes can create wide compile/runtime impact. Constant/table consistency with `.c` is critical.
- **Study notes:** Treat as the index of capabilities; jump from prototypes here into `.c` implementations for behavior details.

