# Research: sources/desktop/gnome-control-center/panels/system/users/cc-enterprise-login-dialog.blp

Source group: `group-010128-7a2354372f74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/system/users/cc-add-user-dialog.blp`
- **Purpose:** Blueprint UI for local account creation, with a main details page and a second password page.
- **Key symbols/config:** `Adw.NavigationView` with `password_page` tag, `add_button`/`password_page_add_button`, `account_type_switch`, `password_radio`, shared `Adw.Spinner`.
- **Dependencies/integration:** Binds directly to C callbacks like `dialog_validate`, `add_button_clicked_cb`, `create_user`, password validation handlers.
- **Risks/study notes:** Two-stage flow relies on C logic for sensitivity and navigation correctness; mismatched sensitivity targets are easy to introduce.

### `sources/desktop/gnome-control-center/panels/system/users/cc-add-user-dialog.c`
- **Purpose:** Implements add-user workflow: validate name/username, optionally collect password, create user via AccountsService, emit `user-added`.
- **Key symbols/config:** `PASSWORD_CHECK_TIMEOUT`, `ActUserPasswordMode`, async chain `act_user_manager_create_user_async` → `create_user_done` → `user_loaded_cb`; permission gate via `GPermission`.
- **Dependencies/integration:** Uses `user-utils` (`is_valid_username_async`, `is_valid_name`), `pw-utils` (`pw_strength`, `pw_generate`), `CcEntryFeedback`, template widgets from `.blp`.
- **Risks/study notes:** `username_row` is declared `AdwActionRow*` while template uses `Adw.EntryRow` (type mismatch risk). `password_page_validate()` updates `self->add_button` instead of `password_page_add_button` (likely wrong target). `password_hint_text` is replaced with `g_strdup()` repeatedly without freeing old value (leak pattern). Username async validation may race and apply stale feedback.

### `sources/desktop/gnome-control-center/panels/system/users/cc-add-user-dialog.h`
- **Purpose:** Public API for `CcAddUserDialog`.
- **Key symbols/config:** `CC_TYPE_ADD_USER_DIALOG`, constructor `cc_add_user_dialog_new(GPermission*)`, accessor `cc_add_user_dialog_get_user()`.
- **Dependencies/integration:** Exposes `ActUser` and `AdwDialog`-derived type for users panel integration.
- **Risks/study notes:** Minimal API surface; behavior details are signal-driven (`user-added`) from `.c`.

### `sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.blp`
- **Purpose:** Popover UI for avatar selection.
- **Key symbols/config:** `FlowBox` of stock avatars plus “Select a File…” button.
- **Dependencies/integration:** `clicked => cc_avatar_chooser_select_file(template)` hands control to C.
- **Risks/study notes:** Accessibility label exists for stock avatar group; selection behavior entirely implemented in `.c`.

### `sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.c`
- **Purpose:** Loads stock avatars, supports file selection + crop dialog, writes chosen avatar to user account.
- **Key symbols/config:** `AVATAR_CHOOSER_PIXEL_SIZE`, `setup_photo_popup()`, `add_faces_from_dirs()`, crop pipeline `cc_avatar_chooser_crop()` → `crop_dialog_response()`.
- **Dependencies/integration:** Uses `cc-crop-area`, `user-utils` (`set_user_icon_data`), GSettings `org.gnome.desktop.interface/avatar-directories`, `AdwAvatar`.
- **Risks/study notes:** In `file_dialog_open_cb`, decode errors still proceed toward orientation/crop path, so null-image handling is fragile. Face directory enumeration trusts filesystem contents and symlink targets except `legacy/` filter.

### `sources/desktop/gnome-control-center/panels/system/users/cc-avatar-chooser.h`
- **Purpose:** Public API for avatar chooser popover.
- **Key symbols/config:** `cc_avatar_chooser_new()`, `cc_avatar_chooser_set_user()`.
- **Dependencies/integration:** Used by user page to attach avatar popover to edit button.
- **Risks/study notes:** Requires `set_user()` before actions to avoid updating null/incorrect user.

### `sources/desktop/gnome-control-center/panels/system/users/cc-crop-area.c`
- **Purpose:** Custom GTK widget for circular/square crop selection over an image.
- **Key symbols/config:** Region enums (`TOP_LEFT`, `INSIDE`, etc.), drag handlers, `cc_crop_area_create_pixbuf()` render path via `GtkSnapshot` + `GskRenderer`.
- **Dependencies/integration:** Embedded in avatar chooser’s crop dialog; receives `GdkPaintable`, returns cropped `GdkPixbuf`.
- **Risks/study notes:** Complex coordinate math (paintable vs widget coords) is sensitive to rounding/state drift. Rendering depends on renderer realization; failure returns `NULL`. Minimum crop/initial crop logic should be regression-tested with tiny/odd-aspect images.

### `sources/desktop/gnome-control-center/panels/system/users/cc-crop-area.h`
- **Purpose:** API for crop widget creation, configuration, and output extraction.
- **Key symbols/config:** `cc_crop_area_new`, `cc_crop_area_set_paintable`, `cc_crop_area_set_min_size`, `cc_crop_area_create_pixbuf`.
- **Dependencies/integration:** Consumed by avatar chooser only.
- **Risks/study notes:** API assumes valid paintable before crop creation.

### `sources/desktop/gnome-control-center/panels/system/users/cc-enterprise-login-dialog.blp`
- **Purpose:** Multi-page enterprise login dialog UI (offline, main credentials, enroll-admin).
- **Key symbols/config:** `Adw.NavigationView`, `toast_overlay`, delayed domain checking feedback, separate add/enroll spinners/buttons.
- **Dependencies/integration:** Callback wiring to validation and enrollment handlers in `.c`.
- **Risks/study notes:** UX depends heavily on async state transitions and button sensitivity coordination.

### `sources/desktop/gnome-control-center/panels/system/users/cc-enterprise-login-dialog.c`
- **Purpose:** Orchestrates realmd-based enterprise account registration: domain discovery, realm login, optional domain enrollment, login policy update, AccountsService cache.
- **Key symbols/config:** `DOMAIN_CHECK_TIMEOUT`, `CcRealmManager`, `cc_realm_login`, `cc_realm_join_as_user/admin`, `cc_realm_common_call_change_login_policy`.
- **Dependencies/integration:** Uses `cc-realm-manager`, `ActUserManager`, `GNetworkMonitor`, `CcEntryFeedback`, `AdwToastOverlay`.
- **Risks/study notes:** Domain validation callback calls `cc_realm_manager_discover_finish(..., NULL)` but then checks an unused `error` variable, so discover errors may be dropped. `selected_realm` lifecycle across domain edits needs careful review to avoid stale realm usage during rapid typing/clicking.

### `sources/desktop/gnome-control-center/panels/system/users/cc-enterprise-login-dialog.h`
- **Purpose:** Public constructor for enterprise login dialog.
- **Key symbols/config:** `CC_TYPE_ENTERPRISE_LOGIN_DIALOG`, `cc_enterprise_login_dialog_new()`.
- **Dependencies/integration:** Presented from users panel when enterprise login is enabled.
- **Risks/study notes:** All substantive behavior lives in `.c`.

### `sources/desktop/gnome-control-center/panels/system/users/cc-entry-feedback.blp`
- **Purpose:** Reusable icon+caption row for inline validation/feedback.
- **Key symbols/config:** `Image` + wrapped `Label` styled as `"caption"`.
- **Dependencies/integration:** Used across add-user, password, and enterprise dialogs.
- **Risks/study notes:** Presentation-only; semantics set in `.c`.

### `sources/desktop/gnome-control-center/panels/system/users/cc-entry-feedback.c`
- **Purpose:** Implements feedback widget state updates (icon/text/default), loading spinner icon mode, and accessibility announcements.
- **Key symbols/config:** Properties `icon-name`, `text`, `default-*`, construct-only `entry`; sentinel `CC_ENTRY_LOADING`.
- **Dependencies/integration:** Uses `AdwSpinnerPaintable`; announces via `gtk_accessible_announce` tied to entry focus CSS class changes.
- **Risks/study notes:** Focus detection via CSS class `"focused"` is implementation-sensitive. Spinner/icon class swapping is stateful; regressions likely if icon-name conventions change.

### `sources/desktop/gnome-control-center/panels/system/users/cc-entry-feedback.h`
- **Purpose:** Public API for feedback widget.
- **Key symbols/config:** `CC_ENTRY_LOADING`, `cc_entry_feedback_reset`, `cc_entry_feedback_update`.
- **Dependencies/integration:** Shared utility in users panel dialogs.
- **Risks/study notes:** Callers must supply user-visible localized text; no internal message policy.

### `sources/desktop/gnome-control-center/panels/system/users/cc-fingerprint-dialog.blp`
- **Purpose:** Full fingerprint management/enrollment UI.
- **Key symbols/config:** Stack pages (no device, device chooser, prints manager, enrollment), popover for “add print”, destructive delete action.
- **Dependencies/integration:** Template callbacks map to device selection, enrollment actions, deletion, and navigation controls in `.c`.
- **Risks/study notes:** Stateful UI with multiple views; correctness depends on synchronization with fprintd async states.

### `sources/desktop/gnome-control-center/panels/system/users/cc-fingerprint-dialog.c`
- **Purpose:** State machine for fingerprint device claiming, print listing, enrollment lifecycle, and deletion through fprintd D-Bus proxies.
- **Key symbols/config:** `DialogState` bitmask, `FINGER_IDS`, `EnrollState`, `dbus_error_to_human()`, `claim/release`, `enroll_start/stop`, signal handler for `EnrollStatus`.
- **Dependencies/integration:** Consumes `CcFingerprintManager` for device discovery/user context; uses generated `cc-fprintd-*` proxies and translated fprintd strings.
- **Risks/study notes:** High async complexity and bitmask transitions are race-prone (disconnect/reconnect/enroll-stop paths). `close_attempt` uses sync stop call (`enroll_stop_sync`) which can block UI under daemon/device issues.

### `sources/desktop/gnome-control-center/panels/system/users/cc-fingerprint-dialog.h`
- **Purpose:** Public constructor for fingerprint dialog.
- **Key symbols/config:** `cc_fingerprint_dialog_new(CcFingerprintManager*)`.
- **Dependencies/integration:** Invoked from user page fingerprint row.
- **Risks/study notes:** Requires manager lifetime/ownership discipline from caller.

### `sources/desktop/gnome-control-center/panels/system/users/cc-fingerprint-manager.c`
- **Purpose:** Backend manager for fingerprint capability/state detection and device proxy caching.
- **Key symbols/config:** `CcFingerprintState`, `current_task` single-flight update model, cached devices with daemon-owner invalidation, async `get_devices`/`update_state`.
- **Dependencies/integration:** Uses generated fprintd manager/device proxies and `ActUser` context.
- **Risks/study notes:** `update_state` asserts no concurrent run (`priv->current_task == NULL`), so callers must serialize. Cache invalidation monitors only first device owner (assumes shared daemon owner).

### `sources/desktop/gnome-control-center/panels/system/users/cc-fingerprint-manager.h`
- **Purpose:** Public API for fingerprint state/device querying.
- **Key symbols/config:** `CcFingerprintState` enum, `cc_fingerprint_manager_update_state`, `cc_fingerprint_manager_get_devices(_finish)`.
- **Dependencies/integration:** Used by `CcUserPage` and `CcFingerprintDialog`.
- **Risks/study notes:** Async API requires cancellable/error handling in UI layer.

### `sources/desktop/gnome-control-center/panels/system/users/cc-password-dialog.blp`
- **Purpose:** UI for password change/set-at-next-login workflow.
- **Key symbols/config:** Current/new/verify rows, strength `LevelBar`, feedback widget, optional mode toggles for admins editing other users.
- **Dependencies/integration:** Hooks into password validation/auth callbacks in `.c`.
- **Risks/study notes:** Two validation timers (`old` and `new`) mean UX relies on debounce timing and focus events.

### `sources/desktop/gnome-control-center/panels/system/users/cc-password-dialog.c`
- **Purpose:** Implements password change logic for self and other users, including old-password auth, strength checks, mode switching, and passwd backend integration.
- **Key symbols/config:** `PASSWORD_CHECK_TIMEOUT`, `PasswdHandler` (`passwd_authenticate`, `passwd_change_password`), AccountsService setters for non-self users.
- **Dependencies/integration:** Uses `pw-utils`, `run-passwd`, `CcEntryFeedback`, `ActUser`.
- **Risks/study notes:** `password_hint_text` is reassigned via `g_strdup()` without freeing old content (leak pattern). Debounced async old-password auth may report stale status if responses return out of order.

### `sources/desktop/gnome-control-center/panels/system/users/cc-password-dialog.h`
- **Purpose:** Public constructor for password dialog.
- **Key symbols/config:** `cc_password_dialog_new(ActUser*)`.
- **Dependencies/integration:** Opened from `CcUserPage` password row.
- **Risks/study notes:** Behavior differs significantly for current user vs other users (passwd path vs ActUser path).

### `sources/desktop/gnome-control-center/panels/system/users/cc-realm-manager.c`
- **Purpose:** Wrapper around realmd + Kerberos operations: discover realms, compute login format, perform kinit, and join realm as user/admin.
- **Key symbols/config:** `CcRealmManager` (object manager client), `cc_realm_manager_discover`, `cc_realm_login` (threaded `kinit_thread_func`), `cc_realm_join_as_user/admin`.
- **Dependencies/integration:** Uses generated realmd proxies (`cc-realm-generated.h`) and `libkrb5`; consumed by enterprise login dialog.
- **Risks/study notes:** `kinit_thread_func` has fragile file-handling path: cache-file read failure does not clearly guard returned buffer variables; success path depends on temporary file logic and should be audited carefully. Error mapping from DBus/Kerberos is centralized and user-visible.

### `sources/desktop/gnome-control-center/panels/system/users/cc-realm-manager.h`
- **Purpose:** Public API and error enum for realm discovery/login/join helpers.
- **Key symbols/config:** `CcRealmErrors`, async constructors/discover/login/join APIs, helpers `cc_realm_is_configured`, `cc_realm_calculate_login`.
- **Dependencies/integration:** Core backend contract for enterprise dialog.
- **Risks/study notes:** Callers must treat join helpers as capability-checked (`G_GNUC_WARN_UNUSED_RESULT`).

### `sources/desktop/gnome-control-center/panels/system/users/cc-user-page.blp`
- **Purpose:** Per-user settings page UI (avatar, name, password, fingerprint, autologin, admin flag, language, removal).
- **Key symbols/config:** Permission-driven sensitivity/tooltips, avatar edit/remove overlay buttons, destructive remove dialog with “Delete Files and Settings”.
- **Dependencies/integration:** Hooks to many page callbacks (`change_password`, `change_fingerprint`, `account_type_changed`, etc.).
- **Risks/study notes:** Unlock/permission semantics are spread across multiple bindings; easy to drift from policy if callbacks bypass sensitivity checks.

### `sources/desktop/gnome-control-center/panels/system/users/cc-user-page.c`
- **Purpose:** Main controller for one user’s settings; binds model (`ActUser`) to rows and launches subordinate dialogs/managers.
- **Key symbols/config:** `update_editable_state`, `would_demote_only_admin`, `get_password_mode_text`, `cc_user_page_set_user`, fingerprint integration via `CcFingerprintManager`.
- **Dependencies/integration:** Integrates avatar chooser, password dialog, fingerprint dialog, language chooser, permission infobar, optional malcontent parental controls.
- **Risks/study notes:** In `autologin_changed`, loop logic appears to disable autologin on `self->user` when iterating other users (likely intended to disable others). `cc_user_page_set_user` adds permission bindings/signals each call without explicit unbind tracking. Fingerprint manager is created once and not refreshed if page is rebound to a different user.

### `sources/desktop/gnome-control-center/panels/system/users/cc-user-page.h`
- **Purpose:** Public API for user page setup/access.
- **Key symbols/config:** `cc_user_page_set_user`, `cc_user_page_get_user`, `cc_user_page_util_ensure_avatar`.
- **Dependencies/integration:** Consumed by users container page/controller.
- **Risks/study notes:** API assumes caller manages correct permission/user pairing before presentation.

### `sources/desktop/gnome-control-center/panels/system/users/cc-users-page.blp`
- **Purpose:** Top-level “Users” navigation page with current user section, “Other Users” list, and add-user actions.
- **Key symbols/config:** Embeds `CcUserPage current_user_page`, `user_list` activation callback, separate rows for local and enterprise account addition.
- **Dependencies/integration:** Delegates most behavior to `CcUserPage` and page-level callbacks (`add_user`, `add_enterprise_user`, row activation).
- **Risks/study notes:** This file is structural/compositional; state and policy logic live in associated C controllers not shown here.

