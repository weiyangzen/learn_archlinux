# Research: sources/desktop/gnome-control-center/panels/system/secure-shell/org.gnome.controlcenter.remote-login-helper.policy.in.in

Source group: `group-010127-a51dbf74510f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/system/secure-shell/cc-secure-shell-page.blp`
- **Purpose**: Blueprint UI template for a `CcSecureShellPage` dialog that exposes SSH enable/disable and a copyable login command.
- **Important symbols/config**: `secure_shell_row` (`Adw.SwitchRow`, initially `sensitive: false`), `hostname_row` (`Adw.ActionRow` with copy button), `toast_overlay` for feedback, translatable labels via `_()`.
- **Dependencies**: GTK4 + libadwaita (`Gtk`, `Adw`), template callbacks bound in C (`on_copy_ssh_command_button_clicked`).
- **Integration role**: Defines widget IDs consumed by `gtk_widget_class_bind_template_child()` in `cc-secure-shell-page.c`; serves as the view layer for service state/control logic.
- **Risks**: UI marks switch insensitive by default and depends on runtime state sync; if backend fetch fails, toggle may remain unusable or stale. Copy action assumes subtitle is always valid command text.
- **Study notes**: Good separation of static layout vs runtime logic; inspect generated `.ui` if callback wiring issues occur.

## FILE: `sources/desktop/gnome-control-center/panels/system/secure-shell/cc-secure-shell-page.c`
- **Purpose**: Controller/behavior for the Secure Shell dialog: initializes template, reflects SSH service state, handles toggle changes, and copy-to-clipboard UX.
- **Important symbols/config**: `CcSecureShellPage` struct fields (`hostname_row`, `secure_shell_row`, `toast_overlay`, `cancellable`), `on_copy_ssh_command_button_clicked()`, `secure_shell_row_activate()`, `dispose()` cancel path.
- **Dependencies**: `cc_secure_shell_get_enabled()/set_enabled()` from `cc-secure-shell.c`; hostname from `cc_hostname_get_static_hostname()`; GTK clipboard + Adw toast.
- **Integration role**: Bridges UI rows from `.blp` with backend service/polkit control; constructs visible `ssh <hostname>` command for user.
- **Risks**:  
  - `g_strdup_printf("ssh %s", hostname)` behavior depends on hostname validity; null/empty hostname can produce poor UX.  
  - `gtk_widget_class_bind_template_callback(...secure_shell_row_activate)` appears redundant because runtime signal is connected manually (`notify::active`).  
  - Includes like `cc-list-row.h` / `cc-systemd-service.h` look unused (possible maintenance drift).
- **Study notes**: Lifecycle handling is solid (`GCancellable` cancelled in `dispose`), and toast feedback is immediate and localized.

## FILE: `sources/desktop/gnome-control-center/panels/system/secure-shell/cc-secure-shell-page.h`
- **Purpose**: Public type declaration for `CcSecureShellPage` as a final `AdwDialog`.
- **Important symbols/config**: `CC_TYPE_SECURE_SHELL_PAGE`, `G_DECLARE_FINAL_TYPE(...)`.
- **Dependencies**: libadwaita (`<adwaita.h>`), GLib type macros.
- **Integration role**: Exposes GType and struct identity for panel code and template instantiation.
- **Risks**: `G_DECLARE_FINAL_TYPE` 4th argument appears atypical (`CC_TYPE_SECURE_SHELL_PAGE` token usage) and is worth verification against expected naming conventions.
- **Study notes**: Minimal header by design; almost all behavior is private in `.c`.

## FILE: `sources/desktop/gnome-control-center/panels/system/secure-shell/cc-secure-shell.c`
- **Purpose**: Backend service control for SSH enablement state and privileged toggling via polkit + systemd unit management.
- **Important symbols/config**:  
  - Service constants: `SSHD_SERVICE` (`sshd.service`), optional `SSHD_SOCKET` (`ssh.socket`) under `HAVE_SSH_SOCKET_ACTIVATION`.  
  - Public API: `cc_secure_shell_get_enabled()`, `cc_secure_shell_set_enabled()`.  
  - Privilege flow: `polkit_permission_new_sync("org.gnome.controlcenter.remote-login-helper", ...)` + `g_permission_acquire_async(...)`.
- **Dependencies**: `gio`, `polkit`, internal `cc-systemd-service` helpers (`cc_get_service_state`, `cc_enable_service`, `cc_disable_service`).
- **Integration role**: Core policy-enforced state machine behind the UI switch; interprets active state and applies systemd unit/socket changes.
- **Risks**:  
  - `permission` object is not explicitly unreffed after async call (possible leak unless externally managed).  
  - `disable_ssh_service()` returns early if disabling `sshd.service` fails, potentially skipping socket disable path.  
  - `on_permission_acquired()` returns early after attempted enable/disable without checking operation error to resync switch state.  
  - `"set-from-dbus"` guard relies on out-of-file data contract; fragile if caller behavior changes.
- **Study notes**: Socket-activation fallback is pragmatic: prefer socket enable, fall back to service enable with warning.

## FILE: `sources/desktop/gnome-control-center/panels/system/secure-shell/cc-secure-shell.h`
- **Purpose**: Public function declarations for querying and setting SSH state from UI code.
- **Important symbols/config**: `cc_secure_shell_get_enabled(AdwSwitchRow*)`, `cc_secure_shell_set_enabled(GCancellable*, AdwSwitchRow*)`.
- **Dependencies**: libadwaita types.
- **Integration role**: Thin interface between page controller and privileged service operations.
- **Risks**: API is widget-centric (`AdwSwitchRow*`) rather than model-centric, increasing coupling between backend logic and UI toolkit.
- **Study notes**: Keep in mind this module is not generic SSH control; it is tightly tailored to GNOME control-center UI semantics.

## FILE: `sources/desktop/gnome-control-center/panels/system/secure-shell/meson.build`
- **Purpose**: Build/install wiring for Secure Shell panel UI blueprint compilation and polkit policy generation/localization.
- **Important symbols/config**:  
  - `blueprint_compiler batch-compile` from `.blp` to `.ui`.  
  - Policy file chain: `.policy.in.in` → configured `.in` (`libexecdir`) → localized installed `.policy`.
- **Dependencies**: Meson `fs` module, blueprint compiler tool, i18n merge pipeline, project vars (`control_center_libexecdir`, `po_dir`, `control_center_datadir`).
- **Integration role**: Ensures runtime resources exist at expected paths (UI resource and policy action metadata).
- **Risks**: Any mismatch between compiled resource path and `gtk_widget_class_set_template_from_resource(...)` in C will break template loading.
- **Study notes**: Policy is translation-aware, so auth prompt text is localizable through normal PO flow.

## FILE: `sources/desktop/gnome-control-center/panels/system/secure-shell/org.gnome.controlcenter.remote-login-helper.policy.in.in`
- **Purpose**: Polkit action definition for privileged remote-login (SSH) enable/disable operations.
- **Important symbols/config**:  
  - Action ID: `org.gnome.controlcenter.remote-login-helper` (must match C string).  
  - Defaults: `allow_active=auth_admin_keep`, others `no`.  
  - Implied permissions: `org.freedesktop.systemd1.manage-units` and `...manage-unit-files`.
- **Dependencies**: PolicyKit infrastructure; installed by Meson merge step.
- **Integration role**: Security gate that authorizes UI-triggered service changes in `cc-secure-shell.c`.
- **Risks**: Incorrect action ID or missing install breaks privilege acquisition path; overly broad implied permissions should be periodically reviewed.
- **Study notes**: Auth model is admin-authenticated and session-aware, matching expected system settings behavior.

