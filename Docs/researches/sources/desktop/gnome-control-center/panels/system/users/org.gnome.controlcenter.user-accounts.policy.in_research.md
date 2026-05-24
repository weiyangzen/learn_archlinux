# Research: sources/desktop/gnome-control-center/panels/system/users/org.gnome.controlcenter.user-accounts.policy.in

Source group: `group-010129-8386b8ce6b90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/system/users/cc-users-page.c`
- **Purpose**: Implements `CcUsersPage` (an `AdwNavigationPage`) for the Users panel main view: list users, open per-user pages, add local/enterprise users, and react to account DB changes.
- **Important symbols/config**:
  - `USER_ACCOUNTS_PERMISSION = "org.gnome.controlcenter.user-accounts.administration"`.
  - Core callbacks: `add_user`, `add_enterprise_user`, `on_user_row_activated`, `on_user_added/removed/changed`, `users_loaded`.
  - Sorting via `sort_users`: current UID first, then locale-aware name sort (`g_utf8_collate_key`).
  - `check_realmd()` probes DBus activatable names and reveals enterprise-login row if `org.freedesktop.realmd` exists.
- **Dependencies**:
  - UI stack: GTK4 + libadwaita (`AdwNavigationView`, `AdwActionRow`, `AdwAvatar`).
  - Accounts: `accountsservice` (`ActUserManager`, `ActUser`).
  - Authz: polkit (`polkit_permission_new_sync`).
  - Internal modules: `cc-user-page`, add-user/enterprise dialogs, `user-utils`.
- **Integration role**:
  - Hub page between panel navigation, AccountsService events, and dialogs.
  - Binds permission `allowed` -> add-user row sensitivity.
  - Uses template resource `cc-users-page.ui`.
- **Risks**:
  - `self->navigation` is lazily set in `map`; callbacks assuming navigation existence depend on widget lifecycle correctness.
  - Frequent `g_list_store_sort` on change may be costlier with large user lists (likely acceptable in practice).
  - `check_realmd` only checks activatable service presence, not operability/permissions.
- **Study notes**:
  - Good example of GTK model binding (`gtk_list_box_bind_model`) + reactive `items-changed`.
  - Shows pattern for opening detail pages and refreshing active/open detail views on backend changes.

## `sources/desktop/gnome-control-center/panels/system/users/cc-users-page.h`
- **Purpose**: Public type declaration for `CcUsersPage`.
- **Important symbols/config**:
  - `CC_TYPE_USERS_PAGE`.
  - `G_DECLARE_FINAL_TYPE(..., AdwNavigationPage)`.
- **Dependencies**: libadwaita headers/types.
- **Integration role**: Enables construction/type checks from other panel sources/UI templates.
- **Risks**: Minimal; ABI surface intentionally small.
- **Study notes**: Standard GNOME final-type header pattern.

## `sources/desktop/gnome-control-center/panels/system/users/fingerprint-strings.h`
- **Purpose**: Header-only helper mapping fprintd DBus finger/status identifiers to translatable user-facing prompts.
- **Important symbols/config**:
  - `fingers[]` table maps DBus finger IDs (`left-thumb`, etc.) to place/swipe generic/specific strings.
  - `finger_str_to_msg`, `verify_result_str_to_msg`, `enroll_result_str_to_msg`.
  - Uses `TR(...)`/`N_(...)` macros expected from includer translation context.
- **Dependencies**:
  - C stdlib (`strcmp`, `strdup`, `asprintf`), translation macros from surrounding build.
  - Intended sync with upstream `fprintd` header.
- **Integration role**: Shared message normalization layer for fingerprint enroll/verify UI.
- **Risks**:
  - Global non-`static const` `fingers[]` in header can create duplicate definitions if included in multiple C units without care.
  - String matching is exact and DBus-status-name dependent; new upstream statuses may show no message.
  - Relies on external macro definitions (`TR`, `N_`), so include-order/config sensitivity.
- **Study notes**:
  - Explicitly documents unhandled cases (`verify-match`, `enroll-completed`).
  - Disables `-Wformat-nonliteral` around `asprintf` format strings.

## `sources/desktop/gnome-control-center/panels/system/users/gnome-users-panel.desktop.in`
- **Purpose**: Desktop entry metadata for launching/opening Users panel in control-center.
- **Important symbols/config**:
  - `Exec=gnome-control-center system users`.
  - `NoDisplay=true` (panel entry, not standalone app launcher focus).
  - Search `Keywords` include login/password/fingerprint/parental terms.
- **Dependencies**: Desktop-file spec + i18n merge process.
- **Integration role**: Discovery and launch routing in GNOME Settings ecosystem.
- **Risks**: Keyword/localization drift can affect Settings search relevance.
- **Study notes**: `OnlyShowIn=GNOME;Unity;` narrows desktop environments.

## `sources/desktop/gnome-control-center/panels/system/users/meson.build`
- **Purpose**: Build/install orchestration for users panel resources, generated code, policies, and feature flags.
- **Important symbols/config**:
  - Desktop/polkit i18n merge targets.
  - Blueprint compilation (`*.blp` -> `*.ui`) via `blueprint-compiler`.
  - Installs bundled face images into `.../pixmaps/faces`.
  - DBus codegen for realmd and fprintd XML interfaces.
  - Enum codegen from `cc-fingerprint-manager.h`.
  - Kerberos dependency asserted (`krb5` required at configure time).
  - C flags: `GNOMELOCALEDIR`, `HAVE_LIBPWQUALITY`, `UM_PIXMAP_DIR`.
- **Dependencies**:
  - Meson GNOME modules, blueprint compiler, krb5 dev libs, gdbus-codegen pipeline.
- **Integration role**: Connects UI assets and backend protocol bindings into final panel build.
- **Risks**:
  - Hard assert on Kerberos can break builds where krb5 absent.
  - Generated sources tie tightly to XML schema versions.
- **Study notes**: Useful map of feature surface: fingerprints, enterprise realm, password quality, avatar assets.

## `sources/desktop/gnome-control-center/panels/system/users/org.gnome.controlcenter.user-accounts.policy.in`
- **Purpose**: Polkit policy defining authorization for user-account administration in control center.
- **Important symbols/config**:
  - Action ID: `org.gnome.controlcenter.user-accounts.administration`.
  - Defaults: active sessions require `auth_admin_keep`; inactive/any denied.
  - `imply` annotation chains multiple backend permissions (AccountsService, realmd, Malcontent parental controls, Endlessm app-filter actions).
- **Dependencies**: polkit policy framework, translation merge/install.
- **Integration role**: Single high-level permission used in UI gating (e.g., add user button sensitivity).
- **Risks**:
  - Broad implied permission set increases blast radius if action is granted.
  - Upstream backend action ID changes could silently desync implied capabilities.
- **Study notes**: Central security contract between UI and system services.

## `sources/desktop/gnome-control-center/panels/system/users/pw-utils.c`
- **Purpose**: Wrapper around libpwquality for password policy reading, generation, scoring, and user hints.
- **Important symbols/config**:
  - Cached settings via `cc_object_storage` key `CC_OBJECT_PWQ_SETTINGS`.
  - Forces `PWQ_SETTING_MAX_SEQUENCE=4` even when config read succeeds/fails.
  - Exposes `pw_min_length`, `pw_generate`, `pw_strength`.
  - `pw_strength` converts libpwquality return to normalized strength + 0..5 UI level + translated hint.
- **Dependencies**:
  - libpwquality API.
  - GNOME object-storage helper and GLib i18n/utilities.
- **Integration role**: Password dialog policy intelligence and UX feedback source.
- **Risks**:
  - Strength heuristic is custom (0.01 * rv clamp), may not track security expectations exactly.
  - Hinting mixes min-length override and generic error mapping; edge-case messages may be surprising.
- **Study notes**:
  - Resilient fallback path if config parse fails.
  - `enforcing` output directly reads `PWQ_SETTING_ENFORCING`.

## `sources/desktop/gnome-control-center/panels/system/users/pw-utils.h`
- **Purpose**: Public API for password-quality utilities.
- **Important symbols/config**: `pw_min_length`, `pw_generate`, `pw_strength`.
- **Dependencies**: GLib basic types.
- **Integration role**: Consumed by UI logic needing generation/validation feedback.
- **Risks**: API is small; caller must handle nullable outputs/hints carefully.
- **Study notes**: `pw_strength` combines evaluation and UI-facing metadata in one call.

## `sources/desktop/gnome-control-center/panels/system/users/run-passwd.c`
- **Purpose**: Stateful async controller for interacting with `/usr/bin/passwd` through pipes, including auth and password change flow.
- **Important symbols/config**:
  - `PasswdHandler` stores credentials pointers, subprocess channels, queue, watch IDs, state machine, callbacks.
  - State machine: `PASSWD_STATE_NONE/AUTH/NEW/RETYPE/DONE/ERR`.
  - Locale forced to `LC_ALL=C` so prompt/error parsing uses stable English substrings.
  - Key entry points: `passwd_authenticate`, `passwd_change_password`, lifecycle `passwd_init/destroy`.
  - `io_watch_stdout` parses subprocess output fragments and maps to `PasswdError`/messages.
- **Dependencies**:
  - GLib spawn, IO channels, main loop, `GError`.
  - System `passwd` binary and PAM messaging behavior.
- **Integration role**: Legacy compatibility path for changing passwords where direct API is unavailable or unsuitable.
- **Risks**:
  - Fragile text parsing against distro/PAM output variations despite `LC_ALL=C`.
  - Hard-coded `/usr/bin/passwd` path.
  - Uses `kill(pid, 9)` in `stop_passwd` (forceful termination).
  - `PasswdHandler` stores raw password pointers from caller; lifetime must outlive async flow.
  - Static buffer logic in `io_watch_stdout` is not instance-local (single static `GString *`), potentially problematic with concurrent handlers.
- **Study notes**:
  - Queue elements are wiped (`memset`) after write, good sensitive-data hygiene.
  - Handles “no existing password” branch by skipping AUTH when prompt indicates new password directly.

## `sources/desktop/gnome-control-center/panels/system/users/run-passwd.h`
- **Purpose**: Public interface/types for passwd subprocess handler.
- **Important symbols/config**:
  - Opaque `PasswdHandler`.
  - `PasswdCallback`.
  - `PasswdError` enum (`REJECTED`, `AUTH_FAILED`, `REAUTH_FAILED`, `BACKEND`, `UNKNOWN`).
  - API: init/destroy/authenticate/change_password.
- **Dependencies**: GLib `GError`, boolean/types.
- **Integration role**: Contract for UI/dialog code orchestrating password changes.
- **Risks**: Callback-driven async API requires careful state/lifetime management by callers.
- **Study notes**: Error taxonomy is higher-level than raw `passwd` output, enabling UI-specific messaging.

## `sources/desktop/gnome-control-center/panels/system/users/user-utils.c`
- **Purpose**: Misc user-related helpers: username/name validation, avatar rendering/storage, optional settings lookup.
- **Important symbols/config**:
  - `get_username_max_length()` from `struct utmpx.ut_user` size.
  - `is_valid_name()` ensures non-empty/non-whitespace and forbids comma.
  - Async username validation:
    - Linux: spawns `/usr/sbin/usermod --login <name> -- <name>` and infers validity from exit codes.
    - FreeBSD path uses `pw usershow`.
    - Result delivered by `GTask`; optional `tip` and normalized `username`.
  - Avatar pipeline:
    - `draw_avatar_to_texture()` snapshots `AdwAvatar` at requested size.
    - `set_user_icon_data()` writes temp PNG with metadata (`IMAGE_SOURCE_KEY`) then `act_user_set_icon_file`.
    - `setup_avatar_for_user()` loads icon and only uses custom image if source is not generated.
  - `settings_or_null()` checks schema existence before `g_settings_new`.
- **Dependencies**:
  - AccountsService, GTK/libadwaita rendering, GdkPixbuf, GLib async/process helpers, system account tools.
- **Integration role**:
  - Utility backbone used across add/edit user flows and avatar UX.
  - Bridges UI rendering with AccountsService icon-file updates.
- **Risks**:
  - Username validation depends on external tool behavior/exit code semantics (“abuse” acknowledged in comment).
  - `set_user_icon_data()` removes temp file immediately after `act_user_set_icon_file`; correctness depends on backend reading/copying synchronously.
  - Validation messages derive from username tail character for bad-arg case; may not always pinpoint actual invalid char.
- **Study notes**:
  - Strong cross-platform conditional handling (Linux vs FreeBSD).
  - `settings_or_null` avoids runtime crash/warnings when optional schemas are missing.

## `sources/desktop/gnome-control-center/panels/system/users/user-utils.h`
- **Purpose**: Declarations/constants for user utility functions and avatar source metadata.
- **Important symbols/config**:
  - `AVATAR_PIXEL_SIZE 512`.
  - Metadata key/values:
    - `IMAGE_SOURCE_KEY`
    - `IMAGE_SOURCE_VALUE_GENERATED`
    - `IMAGE_SOURCE_VALUE_FACE`
    - `IMAGE_SOURCE_VALUE_CUSTOM`
  - Declares validation, avatar, and settings helpers.
- **Dependencies**: AccountsService, GTK/libadwaita, GLib.
- **Integration role**: Shared utility contract used by users panel components/dialogs.
- **Risks**: Metadata value conventions must remain aligned with `setup_avatar_for_user` logic.
- **Study notes**: Encodes semantic distinction between generated vs user-selected avatars for future regeneration behavior.

