# Research: sources/base-system/polkit/src/polkit/polkitcheckauthorizationflags.c

Source group: `group-004337-0123024a9e7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/polkit/src/polkit/meson.build`
- **Purpose:** Builds and installs `libpolkit-gobject-<api>` plus headers, pkg-config metadata, and optional GIR introspection.
- **Important symbols/config:** `enable_logind` selects `polkitunixsession-systemd.c` vs `polkitunixsession.c`; `_POLKIT_COMPILATION` controls internal header visibility; `gnome.mkenums_simple()` generates `polkitenumtypes`.
- **Dependencies/integration:** Links against `glib/gio/gio-unix`; optional `logind_dep`; installs public and currently “private” headers under `polkit/`.
- **Risks/study notes:** Installing `polkitprivate.h` creates ABI pressure on internals; enum generation and GIR must stay in sync with header enums and API version variables.

### `sources/base-system/polkit/src/polkit/polkit.h`
- **Purpose:** Umbrella public include for the Polkit client API.
- **Important symbols/config:** Defines `_POLKIT_INSIDE_POLKIT_H` to permit guarded subheaders.
- **Dependencies/integration:** Central aggregation point for all major types (`Authority`, `Subject`, `Identity`, `Permission`, etc.).
- **Risks/study notes:** Header ordering matters for type declarations; changes here affect all downstream consumers.

### `sources/base-system/polkit/src/polkit/polkitactiondescription.c`
- **Purpose:** Implements `PolkitActionDescription`, a GObject carrying action metadata and implicit authorization policy.
- **Important symbols/config:** Fields for `action_id`, localized text fields, three `PolkitImplicitAuthorization` values, annotation hash; GVariant codecs use `(ssssssuuu@a{ss})` and `(ssssssuuua{ss})`.
- **Dependencies/integration:** Consumed by `PolkitAuthority` action enumeration; uses GLib hash tables and private conversion helpers.
- **Risks/study notes:** `annotation_keys` cache is lazy and never invalidated (safe only if annotations immutable post-construction); code uses GCC `?:` extension for string fallback.

### `sources/base-system/polkit/src/polkit/polkitactiondescription.h`
- **Purpose:** Public API for reading action description metadata.
- **Important symbols/config:** Include guard enforces inclusion via `polkit.h`; exposes getters only (construction remains internal/private API).
- **Dependencies/integration:** Depends on `PolkitImplicitAuthorization` and core `polkittypes`.
- **Risks/study notes:** Opaque struct pattern is intentional ABI boundary; avoid assuming mutability.

### `sources/base-system/polkit/src/polkit/polkitauthority.c`
- **Purpose:** Core client-side proxy to `org.freedesktop.PolicyKit1.Authority` over system D-Bus.
- **Important symbols/config:** Singleton-ish `the_authority` with lock; GInitable/GAsyncInitable init path; `changed` signal bridge; async+sync pairs for all key operations (`CheckAuthorization`, agent register/unregister, temp auth enumerate/revoke).
- **Dependencies/integration:** Heavy `GDBusProxy`/`GVariant` use; integrates `PolkitSubject`, `PolkitIdentity`, `PolkitDetails`, `PolkitAuthorizationResult`, `PolkitTemporaryAuthorization`.
- **Risks/study notes:** Uses deprecated `GSimpleAsyncResult`; synchronous wrappers run nested main loop (`CallSyncData`) and can block badly on UI/service threads; cached backend properties (`name/version`) may become stale if backend changes after first read.

### `sources/base-system/polkit/src/polkit/polkitauthority.h`
- **Purpose:** Public contract for authority discovery and authorization workflow APIs.
- **Important symbols/config:** Exposes both sync and async variants; marks `polkit_authority_get()` deprecated in favor of `get_sync`.
- **Dependencies/integration:** Central entrypoint used by daemons/clients; ties together most other object types.
- **Risks/study notes:** API surface is large and mostly RPC wrappers, so wire-level compatibility and error domain handling are key.

### `sources/base-system/polkit/src/polkit/polkitauthorityfeatures.c`
- **Purpose:** Placeholder translation unit for `PolkitAuthorityFeatures` enum type linkage.
- **Important symbols/config:** No logic, only includes.
- **Dependencies/integration:** Likely present so generated enum type registration and symbol export remain consistent.
- **Risks/study notes:** Empty `.c` files are easy to remove accidentally; build system relies on file list stability.

### `sources/base-system/polkit/src/polkit/polkitauthorityfeatures.h`
- **Purpose:** Defines backend feature flags exposed by authority (`TEMPORARY_AUTHORIZATION` support).
- **Important symbols/config:** `PolkitAuthorityFeatures` bitmask enum.
- **Dependencies/integration:** Returned by `polkit_authority_get_backend_features()`.
- **Risks/study notes:** New bits require coordinated daemon + client support and updated enum type generation.

### `sources/base-system/polkit/src/polkit/polkitauthorizationresult.c`
- **Purpose:** Implements authorization check result object and helpers around details semantics.
- **Important symbols/config:** `is_authorized`, `is_challenge`, `details`; convenience extractors for `polkit.retains_authorization_after_challenge`, `polkit.temporary_authorization_id`, `polkit.dismissed`.
- **Dependencies/integration:** Returned by authority check APIs; serializes as `(bb@a{ss})`.
- **Risks/study notes:** Semantics are encoded in string keys inside `PolkitDetails`; consumers must not assume typed fields beyond documented keys.

### `sources/base-system/polkit/src/polkit/polkitauthorizationresult.h`
- **Purpose:** Public read API for authorization outcome objects.
- **Important symbols/config:** Opaque type + getters for authorization/challenge/details and temporary auth metadata.
- **Dependencies/integration:** Used directly by `PolkitPermission` and clients calling authority APIs.
- **Risks/study notes:** Behavior depends on daemon-provided details dictionary values.

### `sources/base-system/polkit/src/polkit/polkitcheckauthorizationflags.c`
- **Purpose:** Placeholder translation unit for check-authorization flags enum.
- **Important symbols/config:** No runtime logic.
- **Dependencies/integration:** Keeps compilation unit for enum-related symbols/build consistency.
- **Risks/study notes:** Similar maintenance risk as other minimal `.c` stubs.

### `sources/base-system/polkit/src/polkit/polkitcheckauthorizationflags.h`
- **Purpose:** Defines flags controlling authorization checks.
- **Important symbols/config:** `POLKIT_CHECK_AUTHORIZATION_FLAGS_ALLOW_USER_INTERACTION` enables interactive auth path.
- **Dependencies/integration:** Used by authority checks and permission acquire operations.
- **Risks/study notes:** Misuse in non-user-triggered paths can cause long blocking and poor UX/service behavior.

### `sources/base-system/polkit/src/polkit/polkitdetails.c`
- **Purpose:** Key/value container object (`a{ss}` semantics) for policy metadata and result details.
- **Important symbols/config:** Mutable hash table; lookup/insert/get_keys; GVariant codec.
- **Dependencies/integration:** Used across authorization requests and results (`polkit.message`, `polkit.dismissed`, etc.).
- **Risks/study notes:** Stringly-typed contract; callers must coordinate keys exactly and manage potentially absent hash.

### `sources/base-system/polkit/src/polkit/polkitdetails.h`
- **Purpose:** Public API for `PolkitDetails`.
- **Important symbols/config:** Opaque type, CRUD-like methods (`lookup`, `insert`, `get_keys`).
- **Dependencies/integration:** Shared utility type passed into authority APIs.
- **Risks/study notes:** Insertion accepts `NULL` value as delete semantic; this is easy to overlook.

### `sources/base-system/polkit/src/polkit/polkitenumtypes.c.template`
- **Purpose:** Template used by GLib enum generation to register runtime `GType` for enums/flags.
- **Important symbols/config:** `g_once_init_enter/leave` thread-safe lazy registration.
- **Dependencies/integration:** Generated output underpins property/flag introspection and GIR.
- **Risks/study notes:** Template changes can silently alter all generated enum ABI names.

### `sources/base-system/polkit/src/polkit/polkitenumtypes.h.template`
- **Purpose:** Header template for generated enum `get_type()` declarations/macros.
- **Important symbols/config:** Emits `@ENUMPREFIX@_TYPE_@ENUMSHORT@` macros for each enum.
- **Dependencies/integration:** Included by umbrella header (`polkitenumtypes.h`) and type/property systems.
- **Risks/study notes:** Macro naming consistency is ABI-critical for downstream C code.

### `sources/base-system/polkit/src/polkit/polkiterror.c`
- **Purpose:** Registers Polkit error domain and maps enum codes to D-Bus error names.
- **Important symbols/config:** `polkit_error_entries[]`; `polkit_error_quark()` with static assertion tying enum order to table.
- **Dependencies/integration:** Used across parser/conversion/authority error reporting.
- **Risks/study notes:** Enum/table order mismatch would break remote error mapping; static assert partially guards this.

### `sources/base-system/polkit/src/polkit/polkiterror.h`
- **Purpose:** Public error domain and error code enum declarations.
- **Important symbols/config:** `POLKIT_ERROR` macro and `PolkitError` enum.
- **Dependencies/integration:** Consumed by all APIs returning `GError`.
- **Risks/study notes:** New error codes must be mirrored in `polkit_error_entries`.

### `sources/base-system/polkit/src/polkit/polkitidentity.c`
- **Purpose:** Implements abstract `PolkitIdentity` interface utilities and serialization/parsing.
- **Important symbols/config:** Type registration as GInterface; from/to string for `unix-user`, `unix-group`, `unix-netgroup`; GVariant codec `(s@a{sv})`; helper `lookup_asv`.
- **Dependencies/integration:** Bridges concrete identity classes to D-Bus wire format and policy checks.
- **Risks/study notes:** Parsing is permissive for numeric/name forms; netgroup support is compile-time conditional (`HAVE_SETNETGRENT`); error text includes a minor copy issue (“unix-user” in gid branch).

### `sources/base-system/polkit/src/polkit/polkitidentity.h`
- **Purpose:** Public interface definition for identity objects.
- **Important symbols/config:** `PolkitIdentityIface` vfuncs `hash/equal/to_string`; constructor from string.
- **Dependencies/integration:** Implemented by unix user/group/netgroup classes.
- **Risks/study notes:** Interface contract stability is critical since hashing/equality semantics affect caches/sets.

### `sources/base-system/polkit/src/polkit/polkitimplicitauthorization.c`
- **Purpose:** Converts between internal enum and policy string tokens (`no`, `auth_admin_keep`, `yes`, etc.).
- **Important symbols/config:** `polkit_implicit_authorization_from_string()` and `_to_string()`.
- **Dependencies/integration:** Used by action description/policy parsing and serialization.
- **Risks/study notes:** Unknown strings log warning and map to `UNKNOWN`; callers must handle failed parse paths.

### `sources/base-system/polkit/src/polkit/polkitimplicitauthorization.h`
- **Purpose:** Defines implicit authorization decision enum and conversion API.
- **Important symbols/config:** Enum includes sentinel `UNKNOWN = -1` and retained-auth variants.
- **Dependencies/integration:** Referenced by action descriptions and policy interpretation logic.
- **Risks/study notes:** Public docs state `UNKNOWN` is not returned by public API, but conversion helper can produce it on malformed input.

### `sources/base-system/polkit/src/polkit/polkitpermission.c`
- **Purpose:** Implements `PolkitPermission` as a `GPermission` adapter over authority checks.
- **Important symbols/config:** `action-id` and optional `subject` construct-only properties; `tmp_authz_id` tracks revocable temporary grants; override `acquire/release` sync+async.
- **Dependencies/integration:** Calls `PolkitAuthority` check/revoke APIs; listens to authority `changed` signal to refresh permission state.
- **Risks/study notes:** Uses deprecated `GSimpleAsyncResult`; sync acquire/release can block; logic assumes temporary authorization ID presence for release; on-construction default subject is current process (`pid/getuid`).

### `sources/base-system/polkit/src/polkit/polkitpermission.h`
- **Purpose:** Public constructor/getter API for `PolkitPermission`.
- **Important symbols/config:** Async and sync constructors, plus subject/action getters.
- **Dependencies/integration:** Integrates Polkit with generic GIO permission-aware UI components.
- **Risks/study notes:** Caller must treat returned object as stateful and authority-driven (can change over time).

### `sources/base-system/polkit/src/polkit/polkitprivate.h`
- **Purpose:** Declares internal-but-exported conversion and constructor helpers used across compilation units.
- **Important symbols/config:** GVariant codecs for subject/identity/details/result/temp auth/action description; warning comment explicitly notes accidental public exposure.
- **Dependencies/integration:** Glue layer between higher APIs and D-Bus marshalling.
- **Risks/study notes:** Although “private”, installed/exported status means ABI changes can break external consumers that improperly depend on it.

### `sources/base-system/polkit/src/polkit/polkitsubject.c`
- **Purpose:** Implements abstract `PolkitSubject` interface helpers and serialization/parsing.
- **Important symbols/config:** Supports `unix-process`, `unix-session`, `system-bus-name`; process parsing accepts multiple legacy forms including `pidfd`; async existence via per-implementation vfuncs; GVariant codec `(s@a{sv})`.
- **Dependencies/integration:** Core subject abstraction used in all authorization requests and temp-auth tracking.
- **Risks/study notes:** Legacy parsing branches with deprecated constructors remain for compatibility; correctness depends on process identity fields (`pid/start-time/uid/pidfd`) matching caller reality.

### `sources/base-system/polkit/src/polkit/polkitsubject.h`
- **Purpose:** Public interface definition for subject objects.
- **Important symbols/config:** Vfunc contract includes `exists` async/sync operations in addition to hash/equal/string conversion.
- **Dependencies/integration:** Implemented by process/session/system-bus-name subject classes.
- **Risks/study notes:** Equality semantics are implementation-defined; docs caution against naïve process equality usage.

### `sources/base-system/polkit/src/polkit/polkitsystembusname.c`
- **Purpose:** Implements `PolkitSystemBusName` subject and credential resolution from D-Bus unique names.
- **Important symbols/config:** Subject vfuncs; `get_process_sync()`/`get_user_sync()`; credential retrieval prefers `GetConnectionCredentials` (with optional `ProcessFD`), falls back to separate user/pid calls.
- **Dependencies/integration:** Depends on system bus, `GUnixFDList`, and `PolkitUnixProcess`/`PolkitUnixUser`; integrates security hardening against PID reuse via pidfd when available.
- **Risks/study notes:** Global `dbus_call_respond_fails` in async fallback is non-thread-safe and shared across calls; complex fallback loop addresses FD leak race (comment references GHSL-2021-077), so regression risk is high if refactored.

### `sources/base-system/polkit/src/polkit/polkitsystembusname.h`
- **Purpose:** Public API for unique system-bus-name subject and resolving associated process/user.
- **Important symbols/config:** Constructor validates unique name; sync-only helper methods for process/user lookup.
- **Dependencies/integration:** Used when authorizing D-Bus callers by bus unique name.
- **Risks/study notes:** Lack of async `get_process` noted in header TODO; sync calls can block on bus round trips.

### `sources/base-system/polkit/src/polkit/polkittemporaryauthorization.c`
- **Purpose:** Implements object representing temporary authorization records and GVariant codec.
- **Important symbols/config:** Fields: `id`, `action_id`, `subject`, `time_obtained`, `time_expires`; wire format `(ss@(sa{sv})tt)`.
- **Dependencies/integration:** Produced by authority temp-auth enumeration; ID consumed by revoke-by-id APIs.
- **Risks/study notes:** Time values are documented as epoch-like but derived from daemon monotonic internals, so wall-clock interpretation may shift with system time changes.

