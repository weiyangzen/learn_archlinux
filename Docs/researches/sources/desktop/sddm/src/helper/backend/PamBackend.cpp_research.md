# Research: sources/desktop/sddm/src/helper/backend/PamBackend.cpp

Source group: `group-017541-bee021573cd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/sddm/src/helper/backend/PamBackend.cpp`

- **Purpose:** Implements SDDM’s PAM-facing backend flow: start PAM transaction, handle PAM conversation prompts/errors/info, authenticate account, open/close PAM session, and bridge prompt/response exchange with `HelperApp`.
- **Key symbols and behavior:**
  - `PamData` tracks in-flight `Request`/`Prompt` state and whether prompts were already sent (`m_sent`).
  - Static request templates: `loginRequest`, `changePassRequest`, `changePassNoOldRequest`.
  - `detectPrompt()` classifies PAM messages using regex heuristics (password/current/new/repeat/user).
  - `insertPrompt()` supports predictive prompt grouping when only one PAM message is seen (`predict = (n == 1)` in conversation).
  - `completeRequest()` enforces strict prompt list length/order/type/message equality before accepting UI responses.
  - `PamBackend::start()` chooses PAM service name: `sddm`, `sddm-greeter`, or `sddm-autologin`.
  - `openSession()` sets creds, pushes session env into PAM, sets `PAM_TTY`/`PAM_XDISPLAY` based on `XDG_*`, opens PAM session, then merges PAM env back into session env.
  - `converse()` builds `pam_response[]` with `calloc` + per-entry `malloc`, and maps PAM errors/info to app callbacks.
- **Dependencies/configuration:**
  - PAM constants and conversation API (`pam_message`, `pam_response`, `PAM_PROMPT_*`, `PAM_*`).
  - Qt (`QString`, `QRegularExpression`, `QProcessEnvironment`, logging).
  - SDDM helper-layer types: `Backend`, `HelperApp`, `UserSession`, `Auth`, `VirtualTerminal`, `Request/Prompt`.
  - Compile-time branch on `#ifdef PAM_XDISPLAY`.
- **Integration role:** This is the core adapter between low-level PAM conversation semantics and SDDM’s higher-level UI/auth message protocol.
- **Risks/edge cases:**
  - Prompt detection depends on English regex/message patterns; localized/custom PAM prompts may misclassify.
  - `completeRequest()` strict message matching can reject otherwise valid responses if PAM wording varies.
  - `converse()` allocates responses for all message styles, including non-prompt messages; relies on PAM ignoring irrelevant entries.
  - State machine around `m_sent` + prompt replacement is subtle; repeated/variant prompt sequences could desync.
- **Study notes:**
  - Review `AuthMessages.h` (`Request`, `Prompt`, `AuthPrompt`) to understand equality/`valid()` semantics.
  - Trace call chain from helper app request handling to see how rejected `completeRequest()` paths surface to users.
  - Verify expected behavior with non-English PAM stacks and password-expiry flows.

## FILE: `sources/desktop/sddm/src/helper/backend/PamBackend.h`

- **Purpose:** Declares PAM backend interface and `PamData` prompt-state helper.
- **Key symbols:**
  - `PamData`: `insertPrompt`, `handleInfo`, `getRequest`, `completeRequest`, `getResponse`, plus private prompt detection/finders.
  - `PamBackend` (inherits `Backend`): lifecycle slots `start/authenticate/openSession/closeSession`, `userName`, and PAM callback entry `converse`.
  - Members: raw pointers `PamData *m_data`, `PamHandle *m_pam`.
- **Dependencies/configuration:**
  - Includes SDDM auth protocol headers (`Constants.h`, `AuthMessages.h`) and Linux PAM API (`pam_appl.h`).
  - Uses Qt object model (`Q_OBJECT`, slots).
- **Integration role:** Defines contract used by helper daemon runtime to plug PAM authentication into the generic backend framework.
- **Risks:**
  - Manual ownership via raw pointers (mitigated by destructor, but still non-RAII style).
  - Conversation callback and mutable state are not explicitly thread-guarded.
- **Study notes:**
  - Compare with other backend implementations (if any) to understand shared `Backend` expectations.
  - Confirm whether backend instances are strictly single-threaded in helper process.

## FILE: `sources/desktop/sddm/src/helper/backend/PamHandle.cpp`

- **Purpose:** Thin Qt-style wrapper around Linux-PAM C APIs with error logging and minor policy helpers.
- **Key symbols and behavior:**
  - `start/end` wrap `pam_start/pam_end`; constructor initializes `pam_conv` with static trampoline `PamHandle::converse`.
  - `authenticate`, `acctMgmt`, `chAuthTok`, `setCred`, `openSession`, `closeSession`, `setItem`, `getItem`.
  - `acctMgmt()` auto-handles `PAM_NEW_AUTHTOK_REQD` via `chAuthTok(PAM_CHANGE_EXPIRED_AUTHTOK)`.
  - `putEnv()` pushes full `QProcessEnvironment` into PAM via repeated `pam_putenv`.
  - `getEnv()` copies `pam_getenvlist()` into `QProcessEnvironment` and frees PAM-allocated env list.
  - `errorString()` maps latest PAM result to human-readable text.
- **Dependencies/configuration:**
  - Linux PAM runtime (`pam_*` calls) and Qt core types/logging.
  - Uses `PamBackend` only for conversation callback routing.
- **Integration role:** Isolates direct PAM API usage so `PamBackend` can focus on auth/session orchestration logic.
- **Risks/edge cases:**
  - `m_open` is set in `openSession()` but not reset in `closeSession()`/`end()`; `isOpen()` may become stale.
  - `getItem()` declares `const void *item;` without initialization before `pam_get_item`; failure path may return undefined pointer.
  - Repeated `start()` without explicit `end()` handling is not visible here; behavior depends on caller discipline.
- **Study notes:**
  - Verify whether `setSilence(bool)` implementation exists elsewhere; declared in header but not shown here.
  - Audit lifecycle expectations for PAM handle reuse between authentication attempts.

## FILE: `sources/desktop/sddm/src/helper/backend/PamHandle.h`

- **Purpose:** Declares `PamHandle` wrapper API and intended semantics over raw PAM calls.
- **Key symbols/configuration:**
  - Public API mirrors PAM primitives (`start/end`, auth/account/session/cred/item/env methods).
  - `setSilence(bool)` controls global `PAM_SILENT` bitmask (`m_silent`) applied to calls.
  - Internal state: `pam_conv m_conv`, `pam_handle_t *m_handle`, `m_result`, `m_open`.
- **Dependencies:** Qt (`QString`, `QProcessEnvironment`) and PAM (`pam_appl.h`).
- **Integration role:** Shared PAM abstraction consumed by helper backends; central place for PAM transaction state.
- **Risks:**
  - Class is stateful and mutable; incorrect call ordering can cause subtle session/transaction issues.
  - Raw pointer handle plus manual cleanup requires strict lifecycle discipline.
- **Study notes:**
  - Cross-check header comments against implementation for drift (notably session-open tracking and silence behavior).
  - Useful anchor for mapping PAM concepts to SDDM helper control flow.

