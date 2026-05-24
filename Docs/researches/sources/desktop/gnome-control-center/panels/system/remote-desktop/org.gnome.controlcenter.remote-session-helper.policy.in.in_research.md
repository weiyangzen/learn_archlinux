# Research: sources/desktop/gnome-control-center/panels/system/remote-desktop/org.gnome.controlcenter.remote-session-helper.policy.in.in

Source group: `group-010126-903ba17b41f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-desktop-sharing-page.blp`
- Purpose: Blueprint UI for per-user “Desktop Sharing” (session RDP) settings and credentials.
- Important symbols/configuration: `desktop_sharing_row`, `remote_control_row`, `hostname_row`, `port_row`, `username_entry`, `password_entry`, keyring unlock `Adw.Banner`, copy buttons, generate/verify button rows.
- Dependencies: GTK4 + libadwaita template/callback binding.
- Integration role: Declares widget tree and callback hooks consumed by `cc-desktop-sharing-page.c`.
- Risks: UX exposes password copy action; controls depend on runtime sensitivity logic in C.
- Study notes: Good map of IDs for tracing `gtk_widget_class_bind_template_child/callback`.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-desktop-sharing-page.c`
- Purpose: Implements desktop-sharing controller for user session RDP, credentials, TLS cert handling, and service toggling.
- Important symbols/configuration: `GNOME_REMOTE_DESKTOP_RDP_SCHEMA_ID`, `REMOTE_DESKTOP_STORE_CREDENTIALS_TIMEOUT_S=1`, DBus name watch for `org.gnome.Mutter.RemoteDesktop`, RDP proxy `org.gnome.RemoteDesktop.User`, certificate paths under `~/.local/share/gnome-remote-desktop/certificates`.
- Dependencies: GSettings, libsecret helpers (`cc_grd_*`), systemd service helpers (`cc_enable_service/cc_disable_service`), DBus-generated proxy (`GsdRemoteDesktopRdpServer`), TLS helper (`bonsai_tls_certificate_*`), hostname helper.
- Integration role: Core logic behind desktop sharing UI; binds settings↔widgets, stores credentials, generates/loads TLS cert, exposes fingerprint dialog.
- Risks: Existing invalid configured cert aborts enable path; password copied to clipboard; async timing between settings/service/proxy state can desync UI briefly.
- Study notes: Key flows to trace are `on_desktop_sharing_active_changed()`, `enable_gnome_desktop_sharing()`, and keyring gating via `setup_login_details_group()`.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-desktop-sharing-page.h`
- Purpose: Public type declaration for `CcDesktopSharingPage`.
- Important symbols/configuration: `CC_TYPE_DESKTOP_SHARING_PAGE`, final type deriving from `AdwBin`.
- Dependencies: libadwaita type system macros.
- Integration role: Header used by parent/container pages and template type ensuring.
- Risks: None visible.
- Study notes: Pure declaration; behavior is entirely in `.c` + `.blp`.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-encryption-fingerprint-dialog.blp`
- Purpose: Blueprint UI for displaying TLS fingerprint split into two label blocks.
- Important symbols/configuration: `fingerprint_left_label`, `fingerprint_right_label`, compact `Adw.StatusPage`.
- Dependencies: GTK4 + libadwaita dialog primitives.
- Integration role: Presentation layer used by both desktop sharing and remote login pages.
- Risks: Assumes formatting done in C layer; no fallback text.
- Study notes: Styles `tls-cert-verification` / `tls-cert-fingerprint` imply external CSS dependency.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-encryption-fingerprint-dialog.c`
- Purpose: Formats and displays certificate fingerprint in dialog.
- Important symbols/configuration: `cc_encryption_fingerprint_dialog_set_certificate()`, `cc_encryption_fingerprint_dialog_set_fingerprint()`, SHA-256 via GCR.
- Dependencies: GCR (`gcr_simple_certificate_new`, `gcr_certificate_get_fingerprint_hex`), `GTlsCertificate`.
- Integration role: Shared verification UI component called from both page controllers.
- Risks: Hard `g_return_if_fail(g_strv_length(...) == 32)` can abort on unexpected fingerprint format.
- Study notes: Two code paths exist: space-separated fingerprint (from cert) and colon-separated (from daemon property).

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-encryption-fingerprint-dialog.h`
- Purpose: API for fingerprint dialog type and setters.
- Important symbols/configuration: `CC_TYPE_ENCRYPTION_FINGERPRINT_DIALOG`, `GCR_API_SUBJECT_TO_CHANGE`, setter prototypes.
- Dependencies: libadwaita + GCR headers.
- Integration role: Consumed by remote pages for fingerprint verification action.
- Risks: Explicitly opts into unstable GCR API surface.
- Study notes: Callers can bypass cert parsing and provide raw fingerprint string + separator.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-gnome-remote-desktop.c`
- Purpose: libsecret-backed storage/lookup of per-user RDP credentials.
- Important symbols/configuration: Secret schema name `org.gnome.RemoteDesktop.RdpCredentials`, attribute key `"credentials"`, payload stored as serialized `a{sv}` variant text.
- Dependencies: libsecret, GLib `GVariant`.
- Integration role: Backend utility used by desktop-sharing page for credential persistence.
- Risks: Uses synchronous secret-service APIs on UI-triggered paths; potential latency/stall.
- Study notes: Username/password lookups duplicate parse logic; candidates for shared helper if refactoring.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-gnome-remote-desktop.h`
- Purpose: Declarations for credential schema/store/lookup helpers.
- Important symbols/configuration: `cc_grd_store_rdp_credentials`, `cc_grd_lookup_rdp_username/password`.
- Dependencies: libsecret public types.
- Integration role: Thin interface consumed by desktop sharing controller.
- Risks: None in header.
- Study notes: API intentionally narrow (RDP-only).

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-remote-desktop-page.blp`
- Purpose: Top-level remote desktop page with tabbed stack for Desktop Sharing and Remote Login.
- Important symbols/configuration: `Adw.ViewStack`, `Adw.ViewSwitcher`, breakpoint at `max-width: 450sp`, visibility bound to `desktop_sharing_page.visible`.
- Dependencies: GTK4/libadwaita, child templates `CcDesktopSharingPage` and `CcRemoteLoginPage`.
- Integration role: Navigation/container composition for both feature subpages.
- Risks: Global page visibility tied only to desktop sharing availability; may hide remote login even if available.
- Study notes: Responsive behavior handled entirely in blueprint via breakpoint setters.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-remote-desktop-page.c`
- Purpose: Minimal controller for top-level navigation page template.
- Important symbols/configuration: `g_type_ensure(CC_TYPE_DESKTOP_SHARING_PAGE/CC_TYPE_REMOTE_LOGIN_PAGE)`, cancellable lifecycle.
- Dependencies: child page types, GTK template system.
- Integration role: Instantiates container page and child bindings.
- Risks: `GtkCssProvider` local declared but unused (cleanup relic); low-impact maintenance smell.
- Study notes: Logic is intentionally light; behavior lives in child pages.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-remote-desktop-page.h`
- Purpose: Type declaration for `CcRemoteDesktopPage`.
- Important symbols/configuration: `CC_TYPE_REMOTE_DESKTOP_PAGE`, `G_DECLARE_FINAL_TYPE(...)`.
- Dependencies: libadwaita.
- Integration role: Public API for container page type.
- Risks: The `G_DECLARE_FINAL_TYPE` 4th token appears malformed (`CC_TYPE_REMOTE_DESKTOP_PAGE` used as obj-name token), likely a macro-definition bug.
- Study notes: Cross-check generated symbols if building this snapshot.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-remote-login-page.blp`
- Purpose: Blueprint UI for system-level “Remote Login” (headless/login-session RDP) controls.
- Important symbols/configuration: `permission_infobar`, `remote_login_row`, connection info rows, credential rows, generate/verify actions.
- Dependencies: GTK4/libadwaita, custom `CcPermissionInfobar`.
- Integration role: UI shell bound to privileged configuration logic in C.
- Risks: Password copy action; visibility/sensitivity depends heavily on permission sync path.
- Study notes: Group sensitivity binding (`credentials_group.sensitive`) is key to action-row enablement behavior.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-remote-login-page.c`
- Purpose: Implements privileged remote-login management via system DBus config service + polkit.
- Important symbols/configuration: DBus service `org.gnome.RemoteDesktop.Configuration`, object `/org/gnome/RemoteDesktop/Configuration`, polkit action `org.gnome.controlcenter.remote-session-helper`, credential debounce `2s`, TLS import through Unix FD passing.
- Dependencies: Polkit `GPermission`, DBus-generated `GsdRemoteDesktopConfigurationRdpServer`, TLS generator helper, hostname helper, permission infobar component.
- Integration role: Bridges UI to system daemon: enable/disable service, read/write credentials, import generated cert, enforce authorization UX.
- Risks: Temp cert/key files are written to disk before import; failure cleanup is best-effort only. Async state + permission changes can race with row sensitivity and credential writes.
- Study notes: Critical paths are `enable_remote_login()` and `fetch_remote_desktop_rdp_server_configuration()`; study blocking/unblocking activation guards.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-remote-login-page.h`
- Purpose: Type declaration for `CcRemoteLoginPage`.
- Important symbols/configuration: `CC_TYPE_REMOTE_LOGIN_PAGE`, final type declaration.
- Dependencies: libadwaita macros.
- Integration role: Public type header for remote login page.
- Risks: Declares parent as `AdwNavigationPage` while implementation defines `ADW_TYPE_BIN`; this mismatch is a high-risk ABI/type bug in this snapshot.
- Study notes: Verify header/implementation alignment before downstream use.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-tls-certificate.c`
- Purpose: TLS cert/key generation/loading utilities (self-signed RSA), sync+async APIs.
- Important symbols/configuration: `DEFAULT_KEY_SIZE=4096`, ~5-year expiration, subject `C`/`CN` inputs, `bonsai_is_tls_hash()`, `bonsai_tls_certificate_get_hash()`.
- Dependencies: GnuTLS x509 APIs, GLib GTask/threading, Gio `GTlsCertificate`, filesystem helpers.
- Integration role: Shared crypto utility used by both desktop sharing and remote login flows.
- Risks: Self-signed cert trust model relies on manual fingerprint verification; writes key material to filesystem paths provided by caller.
- Study notes: Uses worker-thread generation and explicit cleanup helpers; good reference for GLib async patterns with crypto.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/cc-tls-certificate.h`
- Purpose: Public API for TLS generation/load/hash helper module.
- Important symbols/configuration: async/sync generate and load-or-generate functions, hash validation helper.
- Dependencies: Gio (`GTlsCertificate`, `GCancellable`, async callback types).
- Integration role: Utility interface consumed by remote desktop pages.
- Risks: None in header itself.
- Study notes: API supports both explicit paths and convenience user-path creation.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/meson.build`
- Purpose: Build wiring for this panel: DBus codegen, blueprint compilation, polkit policy installation with i18n merge.
- Important symbols/configuration: `gnome.gdbus_codegen(... namespace: 'Gsd')`, `blueprint_compiler batch-compile`, policy action file `org.gnome.controlcenter.remote-session-helper.policy`.
- Dependencies: Meson GNOME module, blueprint compiler, gettext/i18n tooling.
- Integration role: Produces generated proxy sources and UI `.ui` artifacts consumed at runtime.
- Risks: DBus XML compatibility changes directly affect generated proxy API; blueprint compiler availability/version can break build.
- Study notes: Generated `Gsd*` proxy types seen in C files originate from this stanza.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/org.gnome.RemoteDesktop.xml`
- Purpose: DBus introspection contract for remote desktop status/configuration and RDP handover flows.
- Important symbols/configuration: interfaces `Rdp.Server`, `Configuration.Rdp.Server`, methods `Enable/Disable/GetCredentials/SetCredentials/ImportCertificate`, properties like `Port`, `TlsCert`, `TlsFingerprint`.
- Dependencies: Consumed by `gdbus-codegen` to create `Gsd` client proxies.
- Integration role: Defines IPC boundary between control-center UI and remote desktop daemons.
- Risks: Explicitly states no compatibility guarantees between versions; client code must tolerate failures/missing behavior.
- Study notes: `ImportCertificate` uses Unix FD annotation; required for secure key transfer without path-only trust.

### `sources/desktop/gnome-control-center/panels/system/remote-desktop/org.gnome.controlcenter.remote-session-helper.policy.in.in`
- Purpose: Polkit policy template authorizing remote-session enable/disable operations.
- Important symbols/configuration: action id `org.gnome.controlcenter.remote-session-helper`, defaults `allow_active=auth_admin_keep`, implied permissions for systemd unit management and GRD configuration.
- Dependencies: Polkit and meson `configure_file` + `i18n.merge_file` pipeline.
- Integration role: Authorization gate used by `polkit_permission_new_sync()` in remote-login page.
- Risks: Broad implied permissions increase impact if action is misgranted.
- Study notes: Security posture intentionally requires admin auth for active sessions; no inactive/any access.

