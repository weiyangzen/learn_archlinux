# Research: sources/desktop/plasma-workspace/ksecretprompter/src/org.kde.secretprompter.request.xml

Source group: `group-012635-be24ead75e9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/ksecretprompter/src/CMakeLists.txt`
- **Purpose:** Builds and installs the `ksecretprompter` DBus UI helper daemon.
- **Important symbols/config:** `ksecretprompter_SRCS`; `ecm_qt_declare_logging_category` (`KSecretPrompterDaemon` / `ksecretprompter`); `qt_add_dbus_adaptor` from `org.kde.secretprompter.xml`; `PROJECT_VERSION` compile define.
- **Dependencies:** KDE Frameworks (`CoreAddons`, `WidgetsAddons`, `Crash`, `I18n`, `DBusAddons`, `WindowSystem`) and Qt (`Widgets`, `DBus`).
- **Integration role:** Installs binary to `libexec`, generates DBus service file for `org.kde.secretprompter`, installs `.desktop` metadata for UI/icon identity.
- **Risks:** DBus interface/adaptor generation is compile-time coupled to XML and class signatures; install path/service name mismatch would break autostart/activation.
- **Study notes:** This is the integration root for runtime discoverability (DBus + desktop entry), not just build wiring.

## `sources/desktop/plasma-workspace/ksecretprompter/src/ksecretprompter.cpp`
- **Purpose:** Core daemon logic: receives prompt requests via DBus, shows `KPasswordDialog`, returns secret via FD over callback DBus API.
- **Important symbols/config:** `KSecretPrompter::Prompt`, `UnlockCollectionPrompt`, `CreateCollectionPrompt`, `onRetryRequest`, `onDismissRequest`, `dropPrompt`, `maybeQuit`; `m_activePrompts` keyed by `(service,path)`; 1-minute idle quit timer.
- **Dependencies:** Qt DBus classes, `KPasswordDialog`, `KWindowSystem`, POSIX `socketpair/close`, helper headers `memory.h` and `safe_strerror.h`, generated `SecretprompterAdaptor`.
- **Integration role:** Implements server side of `org.kde.secretprompter`; calls client-side `org.kde.secretprompter.request.Accepted/Rejected` and honors returned action (`dismiss` vs `keep for retry`).
- **Risks:**  
  - `onRetryRequest` dereferences `m_activePrompts.value(promptId)` without null-check (possible crash if stale/missing id).  
  - `activationToken` parameters are accepted but ignored (Wayland activation semantics may be incomplete).  
  - Error paths in password-send flow may leave prompt visible without clear user feedback.
- **Study notes:** Secret transfer avoids sending password in DBus payload by passing nonblocking UNIX FD with UTF-8 bytes.

## `sources/desktop/plasma-workspace/ksecretprompter/src/ksecretprompter.h`
- **Purpose:** Public class contract for the daemon object exposed on DBus.
- **Important symbols/config:** `Id = QPair<QString, QString>` key type; DBus entry slots `UnlockCollectionPrompt` / `CreateCollectionPrompt`; private lifecycle slots and prompt map.
- **Dependencies:** `QDBusContext` (for caller metadata), Qt object model, forward-declared `PromptContext`.
- **Integration role:** Defines callable DBus-facing API surface and internal prompt tracking contract used by `PromptContext`.
- **Risks:** Private slot names/signatures are string-connected from `PromptContext` using `SLOT(...)`; refactor-sensitive.
- **Study notes:** Inheriting `QDBusContext` is central for deriving caller service/path at runtime.

## `sources/desktop/plasma-workspace/ksecretprompter/src/main.cpp`
- **Purpose:** Process bootstrap for GUI-capable DBus single-instance service.
- **Important symbols/config:** `QApplication` with quit lock/last-window-close disabled; `KAboutData`; `--replace` option; `KDBusService::Unique` (+ optional `Replace`); `KCrash::initialize`.
- **Dependencies:** KDE runtime infra (`KDBusService`, `KCrash`, i18n/about data), Qt app/CLI.
- **Integration role:** Ensures one active prompter instance on session bus and starts event loop with instantiated `KSecretPrompter`.
- **Risks:** If uniqueness/replace behavior conflicts with external launchers, prompts may route to stale instance.
- **Study notes:** Blank app name in `KAboutData` is intentional to avoid appending daemon name to prompt window titles.

## `sources/desktop/plasma-workspace/ksecretprompter/src/memory.h`
- **Purpose:** Utility to create `std::shared_ptr<QObject>` with `deleteLater()` semantics.
- **Important symbols/config:** `make_shared_qobject<T>(...)` with deleter capturing `QPointer`.
- **Dependencies:** `<memory>`, `QObject`, `QPointer`.
- **Integration role:** Used to safely hold dialogs/contexts across async Qt+DBus flows without raw ownership hazards.
- **Risks:** `deleteLater()` requires active event loop; destruction timing is deferred, so code must tolerate late cleanup.
- **Study notes:** This pattern bridges C++ shared ownership with Qt object-thread/event lifetime rules.

## `sources/desktop/plasma-workspace/ksecretprompter/src/org.kde.secretprompter.desktop`
- **Purpose:** Desktop metadata for the service (primarily icon/name identity, hidden from menus).
- **Important symbols/config:** `Type=Application`, `Icon=system-user-prompt`, `NoDisplay=true`, many localized `Name[...]`.
- **Dependencies:** Desktop entry consumers (shell/compositor/app launcher metadata parsing).
- **Integration role:** Helps Wayland/UI surfaces show correct icon/name for prompt windows despite no user-launch workflow.
- **Risks:** Translation/key drift could affect display polish but not core protocol behavior.
- **Study notes:** Comment clarifies it exists for popup identity rather than executable launching.

## `sources/desktop/plasma-workspace/ksecretprompter/src/org.kde.secretprompter.request.xml`
- **Purpose:** DBus callback interface spec implemented by prompt requester (client side).
- **Important symbols/config:** Methods `Accepted(h)->action`, `Rejected()->action`, `Dismissed()`; signals `Retry(reason)` and `Dismiss`.
- **Dependencies:** DBus introspection/tooling; runtime coupling to server behavior in `PromptContext`/`KSecretPrompter`.
- **Integration role:** Defines bidirectional contract enabling async prompt lifecycle and retry/dismiss control.
- **Risks:** Protocol is versioned only in comments (“version 1”); no explicit interface suffix/version field for future compatibility.
- **Study notes:** Return `action` controls whether UI persists for retries; errors are treated as dismiss.

## `sources/desktop/plasma-workspace/ksecretprompter/src/org.kde.secretprompter.service.in`
- **Purpose:** DBus service activation template.
- **Important symbols/config:** `Name=org.kde.secretprompter`; `Exec=@CMAKE_INSTALL_FULL_LIBEXECDIR@/ksecretprompter`.
- **Dependencies:** CMake substitution and DBus service discovery directories.
- **Integration role:** Enables auto-start when another process calls the service name.
- **Risks:** Incorrect install prefix substitution would break activation silently.
- **Study notes:** Redundant with generated service in CMake flow if both mechanisms coexist; worth checking final install outputs.

## `sources/desktop/plasma-workspace/ksecretprompter/src/org.kde.secretprompter.xml`
- **Purpose:** Primary DBus interface spec for requesting unlock/create wallet prompts.
- **Important symbols/config:** Methods `UnlockCollectionPrompt` and `CreateCollectionPrompt`; args: `request` object path, `window_id`, `activation_token`, `collection_name`.
- **Dependencies:** DBus adaptor generation (`qt_add_dbus_adaptor`) and matching slot signatures in `KSecretPrompter`.
- **Integration role:** Entry-point contract clients call to display secure prompt UI.
- **Risks:** `activation_token` currently unused in implementation, so compositor focus/activation expectations may not be met.
- **Study notes:** `request` object path is key to callback inversion pattern that avoids initialization races.

## `sources/desktop/plasma-workspace/ksecretprompter/src/promptcontext.cpp`
- **Purpose:** Per-request context object managing caller liveness, signal hookups, and teardown callbacks.
- **Important symbols/config:** ctor sets `m_id`, `QDBusServiceWatcher`; connects client `Retry`/`Dismiss` signals to parent slots; dtor disconnects and sends `Dismissed`.
- **Dependencies:** Qt DBus messaging/watchers, parent `KSecretPrompter`, `KPasswordDialog` holder.
- **Integration role:** Encapsulates one active request lifecycle; automatically invalidates when caller service unregisters.
- **Risks:** Constructor does not verify DBus `connect()` return values; assumed signal wiring may fail silently.
- **Study notes:** Destruction path proactively notifies client (`Dismissed`) even during caller shutdown/cleanup scenarios.

## `sources/desktop/plasma-workspace/ksecretprompter/src/promptcontext.h`
- **Purpose:** Declaration of per-prompt lifecycle/state container.
- **Important symbols/config:** `m_valid`, `m_id`, `m_path`, `m_watcher`, `m_promptWidget`; `retry()` forwards error message to dialog.
- **Dependencies:** `KPasswordDialog`, `QDBusServiceWatcher`, `KSecretPrompter::Id`.
- **Integration role:** Shared ownership object stored in prompter hash; bridges DBus callback state with visible dialog instance.
- **Risks:** Holds shared dialog pointer; misuse outside GUI thread would be unsafe (not shown here, but implied constraint).
- **Study notes:** `Q_DISABLE_COPY_MOVE` is important to keep DBus connections and QObject identity stable.

## `sources/desktop/plasma-workspace/ksecretprompter/src/safe_strerror.h`
- **Purpose:** Thread-local wrapper around `strerror_r` to get errno text safely.
- **Important symbols/config:** `safe_strerror(int)` with `thread_local` 1024-byte buffer.
- **Dependencies:** libc `strerror_r`, `<array>`, `<cstring>`.
- **Integration role:** Used for robust logging in low-level socket error paths.
- **Risks:** API returns `char*` to thread-local buffer; caller must consume immediately and not store across threads.
- **Study notes:** Ignores `strerror_r` return value intentionally due to GNU/POSIX signature differences.

