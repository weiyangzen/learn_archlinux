# Research: sources/base-system/polkit/src/polkitbackend/polkitbackendduktapeauthority.c

Source group: `group-004340-e949d9d46c89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/polkit/src/polkitbackend/50-default.rules`
- **Purpose:** Ships the default admin-identity rule for polkit JS backend.
- **Important symbols/configuration:** `polkit.addAdminRule(...)` returns `["unix-group:wheel"]`; comment warns file is package-managed and overwritten on update.
- **Dependencies:** Requires JS runtime object `polkit` from `init.js`.
- **Integration role:** Baseline fallback for admin authentication identity selection when no higher-priority custom rule overrides.
- **Risks:** Broad privilege implication if `wheel` membership is too permissive in a deployment.
- **Study notes:** Pair with rule load order (`/etc` vs `/usr`) in backend code to understand override behavior.

## FILE: `sources/base-system/polkit/src/polkitbackend/init.js`
- **Purpose:** Defines JS-side policy API primitives (`Action`, `Subject`, rule registration/execution).
- **Important symbols/configuration:** `polkit.addRule`, `polkit.addAdminRule`, `_runRules`, `_runAdminRules`, `_deleteRules`, `polkit.Result` constants.
- **Dependencies:** Called by C backend (Duktape/MozJS) after embedding this script into runtime.
- **Integration role:** Contract layer between C authority code and rule files (`*.rules`).
- **Risks:** First-match-wins semantics can hide later rules; return types are loosely enforced by JS.
- **Study notes:** `Subject.isInNetGroup()` bridges to native `_userIsInNetGroup`; admin rules return CSV string via join in `_runAdminRules`.

## FILE: `sources/base-system/polkit/src/polkitbackend/meson.build`
- **Purpose:** Build/install definition for polkit backend library and `polkitd`.
- **Important symbols/configuration:** Generates `initjs.h` from `init.js` via `toarray.pl`; compile defs include `_POLKIT_BACKEND_COMPILATION`, `PACKAGE_*_DIR`; JS engine switch (`duktape` vs `mozjs`); session monitor switch by `enable_logind`.
- **Dependencies:** `expat`, `libpolkit-gobject`, JS engine dep, optional `logind`, plus `libm/thread` for Duktape path.
- **Integration role:** Produces static backend lib and daemon executable; installs `50-default.rules` into package rules dir.
- **Risks:** Engine-specific code paths can diverge; wrong compile-time dirs affect runtime rule discovery.
- **Study notes:** Backend API is explicitly unstable; consumers must opt in via compile define.

## FILE: `sources/base-system/polkit/src/polkitbackend/polkitbackend.h`
- **Purpose:** Umbrella public backend header.
- **Important symbols/configuration:** Enforces unstable API acknowledgment (`POLKIT_BACKEND_I_KNOW_API_IS_SUBJECT_TO_CHANGE`); includes core backend type headers.
- **Dependencies:** `polkit/polkit.h` and backend subheaders.
- **Integration role:** Single include entry for backend API consumers.
- **Risks:** Build break by design if macro gate not set.
- **Study notes:** `_POLKIT_BACKEND_INSIDE_POLKIT_BACKEND_H` guard controls direct-inclusion policy of subheaders.

## FILE: `sources/base-system/polkit/src/polkitbackend/polkitbackendactionlookup.c`
- **Purpose:** Implements `PolkitBackendActionLookup` GType interface plumbing and wrappers.
- **Important symbols/configuration:** `polkit_backend_action_lookup_get_type()`, wrapper dispatchers `get_message/get_icon_name/get_details`.
- **Dependencies:** GLib type system; `PolkitDetails`; `PolkitActionDescription`.
- **Integration role:** Lets extension modules customize auth dialog text/icon/details without backend core changes.
- **Risks:** Interface implementations must not block/perform IO (documented requirement); violations can stall auth UX.
- **Study notes:** Wrapper functions are null-safe and return `NULL` if vfunc is not implemented.

## FILE: `sources/base-system/polkit/src/polkitbackend/polkitbackendactionlookup.h`
- **Purpose:** Declares action-lookup interface and extension-point constant.
- **Important symbols/configuration:** `POLKIT_BACKEND_ACTION_LOOKUP_EXTENSION_POINT_NAME`, `PolkitBackendActionLookupIface` vtable (`get_message`, `get_icon_name`, `get_details`), deprecated annotations when warning macro not set.
- **Dependencies:** GLib object macros; polkit core types.
- **Integration role:** ABI/API contract for loadable lookup extensions.
- **Risks:** Deprecation path suggests migration pressure; third-party modules may lag.
- **Study notes:** Header is not meant for direct inclusion except via `polkitbackend.h`.

## FILE: `sources/base-system/polkit/src/polkitbackend/polkitbackendactionpool.c`
- **Purpose:** Loads/parses `.policy` XML action definitions and serves localized `PolkitActionDescription` objects.
- **Important symbols/configuration:** `PolkitBackendActionPool` with `directory` property and `changed` signal; parser state machine (`STATE_*`); caches `parsed_actions` and `parsed_files`; localization helper `_localize`.
- **Dependencies:** Expat XML parser, GIO file APIs/monitoring, polkit action/authorization types.
- **Integration role:** Source of registered action metadata used by authority methods like `EnumerateActions`.
- **Risks:** XML parse failures silently drop files with warnings; monitor invalidation clears all caches (reload storms possible); icon-name validation is basic.
- **Study notes:** Locale fallback uses `g_get_locale_variants`; default implicit auth is `NOT_AUTHORIZED` unless XML overrides.

## FILE: `sources/base-system/polkit/src/polkitbackend/polkitbackendactionpool.h`
- **Purpose:** Private header for action pool object API.
- **Important symbols/configuration:** Constructor `polkit_backend_action_pool_new`, query methods `get_action`, `get_all_actions`.
- **Dependencies:** GObject + polkit action description types.
- **Integration role:** Internal service used by backend authority implementations.
- **Risks:** Marked private; external use is intentionally unsupported.
- **Study notes:** Class reserves padding slots for future ABI evolution.

## FILE: `sources/base-system/polkit/src/polkitbackend/polkitbackendauthority.c`
- **Purpose:** Implements abstract backend authority base behavior plus D-Bus server registration/dispatch.
- **Important symbols/configuration:** vfunc wrappers (`enumerate_actions`, `check_authorization`, agent registration, temporary auth ops), D-Bus introspection XML for `org.freedesktop.PolicyKit1.Authority`, cancellation tracking map keyed by `sender-cancellation_id`, `polkit_backend_authority_get()` default-instantiates JS authority.
- **Dependencies:** GLib/GObject/GIO D-Bus, polkit core types, syslog.
- **Integration role:** Main bridge between system bus API and backend implementation vfuncs; emits `Changed` signal to clients.
- **Risks:** D-Bus surface is broad; wrong variant marshaling or subject parsing causes security/availability issues; cancellation-id uniqueness handled per sender but misuse returns runtime D-Bus errors.
- **Study notes:** Logging uses both syslog and optional colored stdout; startup logs switch from `LOG_DAEMON` to `LOG_AUTHPRIV`.

## FILE: `sources/base-system/polkit/src/polkitbackend/polkitbackendauthority.h`
- **Purpose:** Declares `PolkitBackendAuthority` abstract class, vtable, and exported control APIs.
- **Important symbols/configuration:** Required vfuncs for action enumeration/check auth; optional vfuncs for auth agents and temporary authorizations; register/unregister D-Bus helpers.
- **Dependencies:** GLib object system + polkit types.
- **Integration role:** Core extensibility contract for authority backends (e.g., JS authority).
- **Risks:** Missing required vfuncs degrade into runtime `NOT_SUPPORTED` errors.
- **Study notes:** Includes large reserved function-pointer block for forward ABI compatibility.

## FILE: `sources/base-system/polkit/src/polkitbackend/polkitbackendcommon.c`
- **Purpose:** Shared backend utilities: async process spawning, rule-dir monitor callback, common JS authority class wiring, signal-name mapping, PIDFD-to-systemd-unit lookup.
- **Important symbols/configuration:** `polkit_backend_common_spawn*` lifecycle, timeout/cancel handling, `RUNAWAY_KILLER_TIMEOUT` interactions, `polkit_backend_common_rules_file_name_cmp` (`/etc` precedence), `polkit_backend_common_pidfd_to_systemd_unit`.
- **Dependencies:** GLib main loop/sources, POSIX process/signals, GDBus/systemd manager API.
- **Integration role:** Reused by JS backend implementations for safe helper execution, reload behavior, and process metadata hardening.
- **Risks:** Complex async cleanup paths (fds/sources/pid) are error-prone; PIDFD/systemd path is best-effort and can fail closed to “no unit context”.
- **Study notes:** PIDFD path explicitly avoids PID reuse attacks and checks `NoNewPrivileges` when unit is resolved.

## FILE: `sources/base-system/polkit/src/polkitbackend/polkitbackendcommon.h`
- **Purpose:** Shared internal declarations/types for backend common helpers.
- **Important symbols/configuration:** `UtilsSpawnData`, `SpawnData`, spawn API, rule-monitor callback, JS-authority common hooks that concrete backends must implement/call.
- **Dependencies:** GLib/GIO, polkit private APIs, optional systemd headers, POSIX/group/netgroup headers.
- **Integration role:** Contract layer linking generic backend logic with engine-specific JS authority implementations.
- **Risks:** Mixes public-looking and backend-private interfaces; misuse outside backend compilation guards is blocked.
- **Study notes:** `PROP_RULES_DIRS` property ID is centralized here for both JS backends.

## FILE: `sources/base-system/polkit/src/polkitbackend/polkitbackendduktapeauthority.c`
- **Purpose:** Duktape-based `PolkitBackendJsAuthority` implementation for loading/evaluating `.rules` and executing policy decisions.
- **Important symbols/configuration:** Duktape heap setup, injected `polkit` JS functions (`log`, `spawn`, `_userIsInNetGroup`), runtime glue (`push_subject`, `push_action_and_details`), runaway script control via pthread timeout/cancel (`RUNAWAY_KILLER_TIMEOUT`), reload + directory monitors.
- **Dependencies:** Duktape, pthreads, GLib/GIO, POSIX user/group lookup, optional systemd session/unit metadata.
- **Integration role:** Concrete backend used by `polkit_backend_authority_get()`; executes JS rules and maps results to `PolkitImplicitAuthorization` / admin identities.
- **Risks:** Thread-cancel around JS VM is delicate; timeout path intentionally kills runaway execution but could mask rule bugs; subject enrichment includes race checks for PID changes and may fail authorization on instability.
- **Study notes:** If JS evaluation fails or times out, code biases toward deny (`NOT_AUTHORIZED`) and falls back admin identity list to `root` when rule output is unusable.

