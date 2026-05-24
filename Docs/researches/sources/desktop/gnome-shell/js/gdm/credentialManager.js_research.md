# Research: sources/desktop/gnome-shell/js/gdm/credentialManager.js

Source group: `group-010234-bf51cabab779`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/js/gdm/authList.js`
- Purpose: Reusable UI list for auth choices (for example PAM/GDM choice queries), with keyboard-focus behavior and smooth scrolling.
- Important symbols/config:
  - `SCROLL_ANIMATION_TIME = 500`
  - `AuthListItem` (`St.Button`) with `activate` signal and `selected` pseudo-class toggling.
  - `AuthList` (`St.BoxLayout`) signals: `activate(key)`, `item-added(item)`.
- Dependencies: `Clutter`, `GLib`, `Meta`, `St`, `GObject`.
- Integration role: Used by `authPrompt.js` to present selectable options and send selected key back to verifier.
- Risks:
  - Focus retry via `Meta.LaterType.BEFORE_REDRAW` can loop until focus becomes valid; expected but subtle.
  - `addItem()` does `removeItem()` first, so key collisions silently replace prior entries.
- Study notes: Pattern mirrors `UserList` in `loginDialog.js`; useful as a generic “focusable, center-on-focus” list widget.

## `sources/desktop/gnome-shell/js/gdm/authPrompt.js`
- Purpose: Core authentication prompt widget/state machine for login/unlock, including text/password entry, choice-list auth, messages, spinner, timed-login indicator, and parental-controls block screen.
- Important symbols/config:
  - Enums: `AuthPromptMode`, `AuthPromptStatus`, `BeginRequestType`.
  - Timing constants: `DEFAULT_BUTTON_WELL_ANIMATION_TIME`, `MESSAGE_FADE_OUT_ANIMATION_TIME`.
  - `ParentalControlsShield` uses Malcontent DBus (`org.freedesktop.MalcontentTimer1.Child`) and `RequestExtensionAsync`.
- Dependencies: `GdmUtil.ShellUserVerifier`, `AuthList`, `Batch.Hold`, `ShellEntry`, `UserWidget`, animation helpers.
- Integration role: `loginDialog.js` orchestrates it via `prompted`, `reset`, `next`, `cancelled`, `failed`; this is the main bridge between GDM backend signals and visible input flow.
- Risks:
  - Many asynchronous paths (`show-message` resolver, choice list fade, verifier reset) can race if external services are slow.
  - Cancel/failure retry accounting (`_cancelledRetries` vs verifier `allowedFailures`) is nontrivial and easy to regress.
- Study notes: The `reset()` logic is central; it computes whether to provide username, reuse username, or skip username based on service preemption.

## `sources/desktop/gnome-shell/js/gdm/batch.js`
- Purpose: Lightweight task orchestration primitives for UI sequencing and async hold/release control.
- Important symbols/config:
  - `Task`, `Hold`, `Batch`, `ConcurrentBatch`, `ConsecutiveBatch`.
  - `Hold` starts acquired (`_acquisitions = 1`) and emits `release` at zero.
- Dependencies: `Signals.EventEmitter`, `GObject.NotImplementedError`.
- Integration role: Used across GDM UI for animation and login sequencing (timed login, fade transitions, staged operations).
- Risks:
  - `Batch.cancel()` uses `splice` + assignment; behavior is correct but not obvious and can confuse maintainers.
  - No explicit exception isolation inside `runTask()`; thrown task errors bubble up.
- Study notes: Conceptually similar to promise chains plus barrier objects; `Hold` is the key primitive to understand usage elsewhere.

## `sources/desktop/gnome-shell/js/gdm/credentialManager.js`
- Purpose: Minimal base class for token-based external credential providers.
- Important symbols/config:
  - `CredentialManager(service)` with `token` getter/setter and `service` getter.
  - Emits `user-authenticated` when `token` becomes truthy.
- Dependencies: `Signals.EventEmitter`.
- Integration role: Extended by `oVirt.js` and `vmware.js`; consumed by `ShellUserVerifier` in `util.js`.
- Risks:
  - Clearing token (`null`) emits nothing; listeners must handle “authenticated only” semantics.
- Study notes: Intentionally tiny abstraction; behavior is event-on-token-set.

## `sources/desktop/gnome-shell/js/gdm/loginDialog.js`
- Purpose: Top-level login screen controller and layout engine: user list, auth prompt, session selection, accessibility menu, banner/logo, timed login, and conflicting-session handling.
- Important symbols/config:
  - Layout/timing constants: `_FADE_ANIMATION_TIME`, `_SCROLL_ANIMATION_TIME`, `_TIMED_LOGIN_IDLE_THRESHOLD`, `_CONFLICTING_SESSION_DIALOG_TIMEOUT`.
  - Key classes: `UserListItem`, `UserList`, `SessionMenuButton`, `A11yMenuButton`, `ConflictingSessionDialog`, `LoginDialog`.
- Dependencies: `AccountsService`, `Gdm`, `Gio.Settings`, `AuthPrompt`, `Batch`, `Realmd`, `LoginManager`, many shell UI modules.
- Integration role: Central orchestrator for greeter session lifecycle and UI transitions; delegates verification to `AuthPrompt`/`ShellUserVerifier`.
- Risks:
  - `_onTimedLoginRequested()` attaches a `captured-event` handler without visible disconnect path; potential repeated handlers/leak across restarts.
  - Complex allocation logic in `vfunc_allocate()` has many branch-dependent geometry outcomes; sensitive to theme/size edge cases.
  - Multiple async flows (banner file I/O, conflicting session checks, session proxy changes) can interleave.
- Study notes: Read alongside `authPrompt.js` and `util.js`; this file controls state transitions, while those handle credential conversation details.

## `sources/desktop/gnome-shell/js/gdm/oVirt.js`
- Purpose: DBus adapter for oVirt pre-authenticated token signal.
- Important symbols/config:
  - `SERVICE_NAME = 'gdm-ovirtcred'`.
  - DBus signal listener on `org.ovirt.vdsm.Credentials` (`UserAuthenticated(token)`), system bus.
  - Singleton accessor `getOVirtCredentialsManager()`.
- Dependencies: `Gio`, base `CredentialManager`.
- Integration role: Registered by `ShellUserVerifier`; if token exists, service can preempt normal credential prompt.
- Risks:
  - Singleton lifetime/global proxy not explicitly released.
  - Assumes DBus signal availability and trust boundary correctness.
- Study notes: Mirrors VMware module almost exactly, but uses system bus and different interface/path.

## `sources/desktop/gnome-shell/js/gdm/realmd.js`
- Purpose: Tracks configured realms from `realmd` DBus and exposes login format hint updates.
- Important symbols/config:
  - Proxy wrappers for `Provider`, `Service`, `Realm`.
  - `Manager` emits `login-format-changed`.
  - `release()` calls `org.freedesktop.realmd.Service.ReleaseAsync()`.
- Dependencies: `Gio`, `Signals`, DBus XML via `loadInterfaceXML`.
- Integration role: `loginDialog.js` uses `loginFormat` to show enterprise username hint text.
- Risks:
  - Realm bookkeeping uses plain object keyed by object path; lifecycle relies on property-change callbacks and could miss unusual DBus churn.
- Study notes: Behavior is intentionally conservative: picks first available `LoginFormats[0]`.

## `sources/desktop/gnome-shell/js/gdm/util.js`
- Purpose: Main authentication backend coordinator (`ShellUserVerifier`) for GDM conversations, service selection, message queueing, retries, fingerprint/smartcard support, and credential-manager preemption.
- Important symbols/config:
  - Service constants: `gdm-password`, `gdm-fingerprint`, `gdm-smartcard`.
  - Settings keys from `org.gnome.login-screen` (`enable-*`, `allowed-failures`, banner/logo keys).
  - `MessageType` priority model and timed message display (`USER_READ_TIME`, min 2s).
  - `cloneAndFadeOutActor()` utility returns `Batch.Hold`.
- Dependencies: `Gdm` verifier proxies, `Gio/GLib`, `Batch`, `OVirt`, `Vmware`, `SmartcardManager`, `Main`.
- Integration role: Backend engine under `AuthPrompt`; emits high-level events (`ask-question`, `show-message`, `show-choice-list`, `verification-*`, `reset`, smartcard/credential preemption signals).
- Risks:
  - Property-name inconsistency appears present (`_fprintManager` vs `_fingerprintManager`) in enable/disable paths; likely brittle fingerprint teardown behavior.
  - High async complexity: cancellables, delayed failure timers, message queue resolver promises, concurrent auth services.
  - Retry/failure behavior differs by service type; regressions can silently alter lockout UX.
- Study notes: This is the most critical file for auth correctness; map event flow from `_beginVerification()` through `_on*` callbacks before changing logic.

## `sources/desktop/gnome-shell/js/gdm/vmware.js`
- Purpose: DBus adapter for VMware credential signal, same pattern as oVirt.
- Important symbols/config:
  - `SERVICE_NAME = 'gdm-vmwcred'`.
  - Listens on session bus: `org.vmware.viewagent.Credentials`, signal `UserAuthenticated(token)`.
  - Singleton accessor `getVmwareCredentialsManager()`.
- Dependencies: `Gio`, base `CredentialManager`.
- Integration role: Added to `ShellUserVerifier` credential managers; can preempt interactive auth when token arrives.
- Risks:
  - Session-bus dependency may be environment-specific in greeter contexts.
  - Singleton/proxy lifetime unmanaged beyond process lifetime.
- Study notes: Direct parallel to `oVirt.js`; useful reference for adding future external credential providers.

