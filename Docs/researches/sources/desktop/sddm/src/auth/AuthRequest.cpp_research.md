# Research: sources/desktop/sddm/src/auth/AuthRequest.cpp

Source group: `group-017535-e32ac289dd10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/sddm/src/auth/Auth.cpp`
- **Purpose**: Core runtime for SDDM auth flow. Spawns `sddm-helper`, manages a per-process local socket server, exchanges protocol messages, and surfaces auth/session lifecycle via Qt signals.
- **Important symbols/config**
  - `Auth::SocketServer`: singleton `QLocalServer`, listens on `sddm-auth-<uuid>`, maps helper `id -> Auth::Private*`.
  - `Auth::Private`: owns `AuthRequest`, `QProcess child`, `QLocalSocket`, state (`user`, `sessionPath`, `cookie`, `autologin`, `greeter`, env, `id`).
  - `start()`: builds helper args (`--socket`, `--id`, optional `--start`, `--user`, `--autologin`, `--display-server`, `--greeter`) and executes `${LIBEXEC_INSTALL_DIR}/sddm-helper`.
  - `dataPending()`: message switch for `ERROR`, `INFO`, `REQUEST`, `AUTHENTICATED`, `SESSION_STATUS`, `DISPLAY_SERVER_STARTED`.
  - Locale bootstrap: reads `/etc/locale.conf`, inserts fallback `LANG=C`.
- **Dependencies**
  - Internal: `Auth.h`, `AuthMessages.h`, `SafeDataStream.h`, `Constants.h`, `AuthRequest`.
  - Qt: `QProcess`, `QProcessEnvironment`, `QLocalServer/QLocalSocket`, QML registration APIs.
- **Integration role**: Bridge between UI/QML (`Auth`, `AuthRequest`, `AuthPrompt`) and privileged/helper-side authenticator process; central orchestrator for prompt/response loop and session startup handshakes.
- **Risks**
  - Protocol trust: limited validation of message contents beyond enum bounds; malformed payload handling depends on `SafeDataStream`.
  - Socket lifecycle: `socket` reassignment/cleanup paths are implicit; stale pointer risk if peer disconnect behavior is not handled elsewhere.
  - Secret handling: cookie/env sent over local socket; assumes local socket endpoint protections are sufficient.
  - Blocking stop: `waitForFinished(5000)` can stall caller thread.
- **Study notes**
  - Follow end-to-end handshake: `HELLO(id)` -> `REQUEST` round-trips -> `AUTHENTICATED` env/cookie reply -> session/display-server status ACKs.
  - Confirm where `Constants.h` defines helper exit codes and how helper validates `--id`/socket pairing.

## `sources/desktop/sddm/src/auth/Auth.h`
- **Purpose**: Public API for authentication/session control and signal model, exposed to C++ and QML.
- **Important symbols/config**
  - Properties: `autologin`, `greeter`, `verbose`, `cookie`, `user`, `session`, `request`.
  - Enums: `Info`, `Error`, `HelperExitStatus` (`Q_ENUM` for metaobject/QML).
  - Methods: `start()`, `stop()`, environment insertion helpers, mutable pre-start setters.
  - Signals: status (`authentication`, `sessionStarted`, `displayServerReady`, `finished`), messaging (`error`, `info`), property changes.
- **Dependencies**
  - `AuthRequest.h`, `AuthPrompt.h`, Qt `QObject`, `QProcessEnvironment`.
- **Integration role**: Contract consumed by greeter/frontend; hides helper protocol details behind Qt properties/signals.
- **Risks**
  - API implies “set once before start” but technically mutable at runtime; callers can misuse ordering.
  - `request` is mutable object state; consumers must handle prompt replacement semantics carefully.
- **Study notes**
  - Signal comments indicate intended blocking-connection timing for last-moment env injection before session start.

## `sources/desktop/sddm/src/auth/AuthMessages.h`
- **Purpose**: Wire-format definitions for helper/library IPC over `QDataStream`.
- **Important symbols/config**
  - Data models: `Prompt` (includes `response`, `hidden`, `type`), `Request` (`QList<Prompt>`).
  - Protocol enum: `Msg` (`HELLO`, `ERROR`, `INFO`, `REQUEST`, `AUTHENTICATED`, `SESSION_STATUS`, `DISPLAY_SERVER_STARTED`).
  - Serialization operators for `Msg`, `Auth::Error`, `Auth::Info`, `QProcessEnvironment`, `Prompt`, `Request`.
  - `Prompt::clear()` attempts zeroization of response bytes before clearing.
- **Dependencies**
  - Qt stream/process env headers, `Auth.h` (for enums), `AuthPrompt::Type`.
- **Integration role**: Shared ABI-ish message schema between UI-side auth library and helper process.
- **Risks**
  - `operator>>(Prompt&)` does not validate `type` bounds.
  - `operator>>(QProcessEnvironment&)`: assumes `KEY=VALUE` form; malformed string with no `=` yields odd inserts.
  - `Request` length field not range-limited; large/malicious lengths could stress memory.
- **Study notes**
  - Serialization compatibility is critical; any enum/order change requires synchronized helper/library update.

## `sources/desktop/sddm/src/auth/AuthPrompt.cpp`
- **Purpose**: Concrete `AuthPrompt` behavior: expose prompt metadata and store user-entered response.
- **Important symbols/config**
  - `AuthPrompt::Private` inherits wire `Prompt` and copies fields from incoming prompt.
  - `responseFake()` intentionally returns empty to keep Q_PROPERTY write-only semantics.
  - `setResponse()` updates stored response and emits `responseChanged`.
- **Dependencies**
  - `AuthPrompt.h`, `AuthMessages.h` (`Prompt` struct), `AuthRequest`.
- **Integration role**: UI-facing unit for each auth field (username/password/etc.) within an `AuthRequest`.
- **Risks**
  - Sensitive response remains in-memory until object destruction/clear path from higher layer; no explicit zeroization here.
- **Study notes**
  - Constructor is private in header; only `AuthRequest` can create prompts, enforcing controlled lifecycle.

## `sources/desktop/sddm/src/auth/AuthPrompt.h`
- **Purpose**: Public definition of a single auth prompt exposed to QML/C++.
- **Important symbols/config**
  - `Type` enum (`LOGIN_USER`, `LOGIN_PASSWORD`, password-change variants, etc.).
  - Q_PROPERTYs: immutable `type/message/hidden`; write-only-style `response` (getter intentionally unusable publicly).
  - `responseChanged` signal for completion tracking.
- **Dependencies**
  - Qt `QObject`; forward declarations `AuthRequest`, `Prompt`.
- **Integration role**: Data binding endpoint for greeter forms to supply credentials/prompts.
- **Risks**
  - Mixed semantics (`message` warned as unreliable) can lead to UX misuse if frontend ignores `type`.
- **Study notes**
  - Design intentionally pushes clients toward typed handling instead of PAM-provided free-text parsing.

## `sources/desktop/sddm/src/auth/AuthRequest.cpp`
- **Purpose**: Manages current prompt list and completion signaling for one auth challenge cycle.
- **Important symbols/config**
  - `AuthRequest::Private`: `prompts`, `finishAutomatically`, `finished`.
  - `setRequest(const Request*)`: replaces active prompts; optionally wires auto-finish listeners.
  - `Private::responseChanged()`: calls `done()` when all responses non-empty and auto-finish enabled.
  - `request() const`: converts `AuthPrompt` objects back to wire `Request`.
- **Dependencies**
  - `AuthRequest.h`, `Auth.h`, `AuthMessages.h`.
- **Integration role**: Mid-layer between protocol `Request` and UI-editable `AuthPrompt` objects; emits `finished` consumed by `Auth::Private::requestFinished`.
- **Risks**
  - Prompt deletion strategy differs for null/non-null set paths; old prompts can persist until later reset (potential memory growth pattern if repeatedly replaced without null cleanup).
  - Auto-finish treats empty response as incomplete for all prompt types; may not fit flows with optional fields.
- **Study notes**
  - Verify lifecycle assumptions with caller: `setRequest(nullptr)` is the only explicit cleanup path for old prompt objects in this code.

## `sources/desktop/sddm/src/auth/AuthRequest.h`
- **Purpose**: Public/Qt metaobject interface for auth request container.
- **Important symbols/config**
  - Q_PROPERTY: `prompts` (`QQmlListProperty<AuthPrompt>`), `finishAutomatically`.
  - Slot: `done()` to submit responses.
  - Signals: `finished`, `promptsChanged`, `finishAutomaticallyChanged`.
  - Internal-only constructor and `setRequest/request` via `friend class Auth`.
- **Dependencies**
  - Qt `QObject`, `QQmlListProperty`; forward declarations of `AuthPrompt`, wire `Request`.
- **Integration role**: Object frontends observe and mutate while an auth step is active; consumed by `Auth`.
- **Risks**
  - `static AuthRequest *empty();` declared but not implemented in shown files (potential dead API or implemented elsewhere).
- **Study notes**
  - Encapsulation is intentional: only `Auth` can feed raw `Request` data, reducing misuse by consumers.

