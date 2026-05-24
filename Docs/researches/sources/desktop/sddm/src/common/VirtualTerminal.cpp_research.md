# Research: sources/desktop/sddm/src/common/VirtualTerminal.cpp

Source group: `group-017536-942d5b73bf05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/sddm/src/common/ConfigReader.cpp`
- **Purpose:** Implements SDDM’s custom INI-like config parsing/saving core (`ConfigBase`, `ConfigSection`, typed entry stream operators).
- **Important symbols/config:** `IMPLICIT_SECTION` (`General`) behavior, layered load order (`SYSTEM_CONFIG_DIR` → `CONFIG_DIR` → `CONFIG_FILE`), `m_unusedVariables`/`m_unusedSections` tracking, legacy section rename mapping (`XDisplay`→`X11`, `WaylandDisplay`→`Wayland`).
- **Dependencies:** Qt Core (`QFile`, `QDir`, `QDateTime`, `QMap`, `QStringView`, `QTextStream`), C++ std (`std::max`, `std::as_const`).
- **Integration role:** Central persistence engine used by macro-defined config classes in `Configuration.h`; supports partial save (entry/section) and full save.
- **Risks:** No file locking/atomic write; unknown keys are rewritten with “unused” comments (can alter admin formatting); parser strips `#` comments naively; duplicate/merged section semantics may surprise users.
- **Study notes:** Save path reconstructs file by section chunks while preserving some comments/order; reload optimization uses latest mtime across files/dirs.

## `sources/desktop/sddm/src/common/ConfigReader.h`
- **Purpose:** Declares generic config framework and macros that generate concrete config classes/sections/entries.
- **Important symbols/config:** Macros `Config`, `Section`, `Entry`; constants `IMPLICIT_SECTION`, `UNUSED_*_COMMENT`; templated `ConfigEntry<T>` + `ConfigEntryBase` virtual interface.
- **Dependencies:** Qt Core types (`QString`, `QTextStream`, `QDateTime`, `QDir`, `QMap`).
- **Integration role:** Foundation for `MainConfig`/`StateConfig` definitions; enables typed serialization via `QTextStream` operators.
- **Risks:** Heavy macro metaprogramming reduces readability/debuggability; template `setValue` relies on stream extraction semantics; declaration for `dirLatestModifiedTime` exists but not implemented/used here.
- **Study notes:** `ConfigEntry::toConfigFull()` embeds human-readable comments from description strings, so config docs are generated from code.

## `sources/desktop/sddm/src/common/Configuration.cpp`
- **Purpose:** Defines global config singletons.
- **Important symbols/config:** `SDDM::mainConfig`, `SDDM::stateConfig`.
- **Dependencies:** `Configuration.h`, `Constants.h`.
- **Integration role:** Provides process-wide shared configuration objects used by daemon/greeter/session code.
- **Risks:** Global initialization order considerations if referenced from other global constructors.
- **Study notes:** Very small translation unit; all schema detail lives in `Configuration.h`.

## `sources/desktop/sddm/src/common/Configuration.h`
- **Purpose:** Declares full SDDM configuration schema via `ConfigReader` macros.
- **Important symbols/config:** `MainConfig` sections (`Theme`, `X11`, `Wayland`, `Users`, `Autologin`), `StateConfig` (`Last`), enum `NumState` with stream operators (`on/off/none`).
- **Dependencies:** `Constants.h` install/runtime defaults, `pwd.h` (`getpwnam("sddm")`) for state file location.
- **Integration role:** Canonical source of defaults and keys consumed across daemon/greeter/session startup.
- **Risks:** Many security-sensitive command/path values are configurable (`SessionCommand`, display scripts); state path fallback behavior depends on system user resolution.
- **Study notes:** Config defaults are strongly tied to build-time constants; session directory lists define discovery scope for desktop entries.

## `sources/desktop/sddm/src/common/Constants.h.in`
- **Purpose:** CMake template for generated compile-time constants.
- **Important symbols/config:** Install dirs, runtime/state/config paths, log file path, session command paths, UID bounds, power commands.
- **Dependencies:** CMake configure-time substitution (`@...@` placeholders).
- **Integration role:** Injects distro/build policy into runtime code (paths, command defaults, limits).
- **Risks:** Misconfigured CMake values directly alter runtime behavior/security posture.
- **Study notes:** Distinguish `CONFIG_FILE` vs drop-in dirs (`CONFIG_DIR`, `SYSTEM_CONFIG_DIR`) used by `ConfigBase::load()` precedence logic.

## `sources/desktop/sddm/src/common/MessageHandler.h`
- **Purpose:** Defines logging handlers for daemon/helper/greeter, with journald or file/stderr backends.
- **Important symbols/config:** `journaldLogger`, `standardLogger`, `messageHandler`, role-prefixed handlers; compile-time `HAVE_JOURNALD`; runtime `LOG_FILE`.
- **Dependencies:** Qt logging APIs, `QStandardPaths`, POSIX `isatty`, optional `systemd/sd-journal.h`.
- **Integration role:** Centralizes log formatting/routing; adds role prefixes (`DAEMON:`, `HELPER:`, `GREETER:`).
- **Risks:** Static `QFile` shared state in header-defined functions across TUs can be subtle; fallback log path may depend on user context/permissions.
- **Study notes:** Journald is skipped in interactive non-`sddm` runs to favor terminal feedback (test mode ergonomics).

## `sources/desktop/sddm/src/common/Messages.h`
- **Purpose:** Declares protocol enums/capability flags used between greeter and daemon.
- **Important symbols/config:** `GreeterMessages`, `DaemonMessages`, bitmask `Capability` + `Q_DECLARE_FLAGS(Capabilities, Capability)`.
- **Dependencies:** Qt `QFlags`.
- **Integration role:** Shared message contract for IPC command/result semantics.
- **Risks:** Enum ordinal changes are protocol-breaking if serialization assumes numeric stability.
- **Study notes:** Capability bits map to power actions; likely used to gate UI actions and daemon acceptance paths.

## `sources/desktop/sddm/src/common/SafeDataStream.cpp`
- **Purpose:** Length-prefixed buffered stream wrapper around `QDataStream` for reliable full-message socket IO.
- **Important symbols/config:** `send()` writes `qint64 length` then payload; `receive()` blocks until full payload read; `reset()` clears buffer and stream status.
- **Dependencies:** `QIODevice`, `QDataStream`, `QByteArray`, Qt logging.
- **Integration role:** Safer framing utility for auth/control channels where partial socket reads/writes are common.
- **Risks:** Fully blocking waits (`waitForReadyRead(-1)`, `waitForBytesWritten(-1)`) can hang; no size upper bound allows memory pressure if peer sends huge length.
- **Study notes:** Uses in-memory `QByteArray` as stream device, then transmits accumulated frame in one logical message.

## `sources/desktop/sddm/src/common/SafeDataStream.h`
- **Purpose:** Declares `SafeDataStream` API and internal buffering members.
- **Important symbols/config:** Inherits `QDataStream`; methods `send()`, `receive()`, `reset()`.
- **Dependencies:** Qt Core stream/container types.
- **Integration role:** Interface consumed by IPC/auth code needing framed QDataStream semantics.
- **Risks:** Inheritance from `QDataStream` can hide lifecycle expectations (must call `send()/receive()` explicitly).
- **Study notes:** `m_device` is external/non-owning pointer; ownership must be managed by caller.

## `sources/desktop/sddm/src/common/Session.cpp`
- **Purpose:** Parses `.desktop` session entries (X11/Wayland), including localized metadata and custom env.
- **Important symbols/config:** Custom `DesktopFileFormat` parser registered into `QSettings`; `Session::setTo`; fields (`Exec`, `TryExec`, `DesktopNames`, `Hidden`, `NoDisplay`, `X-SDDM-Env`).
- **Dependencies:** `Configuration.h` (`mainConfig.X11/Wayland.SessionDir`), Qt IO/settings/locale/regex/process env.
- **Integration role:** Converts session file names into runtime-launch metadata used by greeter and login flow.
- **Risks:** Parser is read-only and simplified; malformed env entries are skipped; `TryExec` is read but not validated here.
- **Study notes:** Locale fallback order is full locale then language-only (e.g., `en_US` then `en`); semicolon desktop names normalized to `:`.

## `sources/desktop/sddm/src/common/Session.h`
- **Purpose:** Declares `Session` model object and stream serialization helpers.
- **Important symbols/config:** `Session::Type` enum (`Unknown/X11/Wayland`), getters, `setTo`, `additionalEnv`, `QDataStream` operators.
- **Dependencies:** Qt (`QDir`, `QProcessEnvironment`, `QDataStream`).
- **Integration role:** Shared value object transported over IPC and consumed by session model/UI.
- **Risks:** `operator>>` trusts serialized enum value and file name; invalid inputs rely on `setTo` to fail safely.
- **Study notes:** Serialization only stores type and file name, then reparses from disk on deserialize.

## `sources/desktop/sddm/src/common/SignalHandler.cpp`
- **Purpose:** Bridges POSIX signals into Qt event loop using `socketpair` + `QSocketNotifier`.
- **Important symbols/config:** Static fds (`sigintFd`, `sigtermFd`, `sigcustomFd`), `initialize()` with `sigaction`, slots emitting Qt signals.
- **Dependencies:** POSIX signals/socketpair/read/write, Qt core/notifier, `std::once_flag`.
- **Integration role:** Allows daemon components to react to signals asynchronously and safely in Qt context.
- **Risks:** Signal handlers call `qCritical()` on write errors (not async-signal-safe); `sigaction(... ) > 0` checks are suspicious (`-1` indicates error); `sighupReceived` signal exists but no handler wiring.
- **Study notes:** `std::call_once` ensures process-wide one-time handler setup even with multiple `SignalHandler` instances.

## `sources/desktop/sddm/src/common/SignalHandler.h`
- **Purpose:** Declares QObject wrapper for signal handling.
- **Important symbols/config:** Qt signals `sigintReceived`, `sigtermReceived`, `customSignalReceived`; `addCustomSignal(int)`.
- **Dependencies:** Qt `QObject`, forward-declared `QSocketNotifier`.
- **Integration role:** Public API used by runtime services to subscribe to termination/custom UNIX signals.
- **Risks:** Header advertises `sighupReceived` but implementation does not currently emit it.
- **Study notes:** Non-copyable QObject with internal notifier pointers initialized in constructor.

## `sources/desktop/sddm/src/common/SocketWriter.cpp`
- **Purpose:** RAII helper to batch-write typed payloads into `QLocalSocket`.
- **Important symbols/config:** Constructor creates `QDataStream` over internal `QByteArray`; destructor writes+flushes to socket.
- **Dependencies:** `QLocalSocket`, `QDataStream`, `Session` stream operator.
- **Integration role:** Simplifies small IPC message construction with chained `operator<<`.
- **Risks:** Actual send occurs in destructor (implicit side effect); no error handling on `write/flush`.
- **Study notes:** Works best for scope-bound message emission patterns.

## `sources/desktop/sddm/src/common/SocketWriter.h`
- **Purpose:** Declares `SocketWriter` interface and operators.
- **Important symbols/config:** Overloads for `quint32`, `QString`, `Session`.
- **Dependencies:** Qt local socket/data stream, `Session.h`.
- **Integration role:** Utility abstraction for protocol writers in daemon/greeter IPC code.
- **Risks:** Raw owning pointer `QDataStream *output` managed manually; copy disabled to avoid duplicate flush/send.
- **Study notes:** Could be modernized with value member instead of heap allocation.

## `sources/desktop/sddm/src/common/ThemeConfig.cpp`
- **Purpose:** Loads theme configuration into a QML-friendly property map with user override support.
- **Important symbols/config:** `setTo(path)` clears existing keys, loads `theme.conf` and `theme.conf.user`, preserves `defaultBackground`.
- **Dependencies:** `QQmlPropertyMap` base, `QSettings`, Qt variant conversion.
- **Integration role:** Runtime bridge from INI theme settings to QML greeter properties.
- **Risks:** Type conversions deferred to runtime helpers (`intValue`, `realValue`) with warning-only failure; empty user values intentionally ignored (cannot clear default by emptying).
- **Study notes:** On Qt5, explicitly sets UTF-8 codec early for non-Latin paths.

## `sources/desktop/sddm/src/common/ThemeConfig.h`
- **Purpose:** Declares `ThemeConfig` API for QML/theme consumption.
- **Important symbols/config:** Overloaded `value(key, default)` plus invokable typed accessors (`boolValue`, `intValue`, `realValue`, `stringValue`).
- **Dependencies:** `QQmlPropertyMap`.
- **Integration role:** Exposes theme runtime config to QML with convenient type coercion.
- **Risks:** Property map is mutable; callers can insert conflicting types/keys unless disciplined.
- **Study notes:** Keeps both raw `value()` and typed helper paths for theme authors.

## `sources/desktop/sddm/src/common/ThemeMetadata.cpp`
- **Purpose:** Reads theme metadata (`metadata.desktop`-style INI) into a small QObject.
- **Important symbols/config:** `mainScript`, `configFile`, `translationsDirectory`, `qtVersion`; defaults (`Main.qml`, `theme.conf`, `.`, `5`).
- **Dependencies:** `QSettings`.
- **Integration role:** Determines greeter theme entrypoint and compatibility hints before loading theme.
- **Risks:** No explicit validation of script path/existence or qtVersion bounds.
- **Study notes:** Uses private d-pointer-style struct without Qt’s full pimpl macros.

## `sources/desktop/sddm/src/common/ThemeMetadata.h`
- **Purpose:** Declares metadata reader object and accessors.
- **Important symbols/config:** `setTo(path)` reload semantics; getters for script/config/translation dir/Qt version.
- **Dependencies:** Qt `QObject`.
- **Integration role:** Lightweight metadata contract consumed by theme loading pipeline.
- **Risks:** Non-copyable raw-pointer private storage requires correct destructor ownership.
- **Study notes:** API is intentionally minimal and read-mostly.

## `sources/desktop/sddm/src/common/VirtualTerminal.cpp`
- **Purpose:** Manages Linux/FreeBSD virtual terminal discovery/switching and VT mode recovery.
- **Important symbols/config:** `defaultVtPath`, `path(vt)`, `currentVt()`, `setUpNewVt()`, `jumpToVt(vt, vt_auto)`, signal-based VT process mode handlers.
- **Dependencies:** POSIX (`open/ioctl/close/signal`), platform VT headers (`linux/vt.h`, `sys/consio.h`), Qt logging, `qScopeGuard`.
- **Integration role:** Core low-level console control used when starting/activating display server sessions.
- **Risks:** High privilege-sensitive IOCTL path; global signal handlers for VT acquire/release may affect process behavior; fallback to active VT can mask allocation failures.
- **Study notes:** Includes repair path for broken `VT_AUTO + KD_GRAPHICS` state to avoid hangs on `VT_WAITACTIVE`.

## `sources/desktop/sddm/src/common/VirtualTerminal.h`
- **Purpose:** Declares VT utility namespace API.
- **Important symbols/config:** `defaultVtPath` extern and VT management functions.
- **Dependencies:** Qt `QString`.
- **Integration role:** Public interface for daemon/display startup code to handle VT operations.
- **Risks:** Namespace-level global API means side effects are process-wide.
- **Study notes:** `vt_auto` parameter in `jumpToVt` reflects whether controlling process for previous VT is already gone.

## `sources/desktop/sddm/src/common/XAuth.cpp`
- **Purpose:** Creates Xauthority file and writes MIT-MAGIC-COOKIE entries for X11 authentication.
- **Important symbols/config:** `setup()` creates temp file in `RUNTIME_DIR` (default), generates 16-byte cookie; `addCookie(display)`/`writeCookieToFile`.
- **Dependencies:** Qt (`QTemporaryFile`, `QDir`, `QScopeGuard`), libc/POSIX (`umask`, `fopen`, `gethostname`), X11 `Xauth.h`.
- **Integration role:** Supplies auth material for X server and client session startup.
- **Risks:** `writeCookieToFile` truncates file (no merge behavior like `xauth` tool); strict display format check (`:N`) may reject unusual valid forms; entropy quality depends on `std::random_device` backend.
- **Study notes:** Writes both `FamilyLocal` and `FamilyWild` entries; enforces file mode via temporary `umask(077)`.

## `sources/desktop/sddm/src/common/XAuth.h`
- **Purpose:** Declares `XAuth` lifecycle and static cookie write helper.
- **Important symbols/config:** `setAuthDirectory` (blocked after `setup()`), getters (`authPath`, `cookie`), `addCookie`.
- **Dependencies:** Qt (`QString`, `QTemporaryFile`, `QByteArray`).
- **Integration role:** Encapsulates per-run X auth file management for daemon/session setup code.
- **Risks:** Caller must respect `setup()` ordering; object holds mutable setup state (`m_setup`) and is not thread-synchronized.
- **Study notes:** Minimal stateful wrapper around file path + cookie generation/write routines.

