# Research: sources/base-system/polkit/src/examples/org.freedesktop.policykit.examples.pkexec.policy.in

Source group: `group-004336-007d2f88f641`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/polkit/src/examples/cancel.c`
**Purpose**  
Demonstrates asynchronous authorization checking with Polkit and explicit cancellation via `GCancellable`, including UI/dialog teardown behavior when a check is canceled.

**Important symbols / configuration**  
- `polkit_authority_check_authorization(...)` with `POLKIT_CHECK_AUTHORIZATION_FLAGS_ALLOW_USER_INTERACTION`.
- `GCancellable` passed into async check; canceled in `do_cancel`.
- `check_authorization_cb` calls `polkit_authority_check_authorization_finish` and inspects:
  - `polkit_authorization_result_get_is_authorized`
  - `polkit_authorization_result_get_is_challenge`
- Subject creation uses `polkit_unix_process_new_for_owner(parent_pid, 0, getuid())`.
- Hardcoded 10-second timers for cancel and delayed exit.

**Dependencies**  
- `libpolkit-gobject-1` API.
- GLib main loop/timers (`GMainLoop`, `g_timeout_add`).
- POSIX process/user APIs (`getppid`, `getuid`).

**Integration role**  
Acts as a reference pattern for services that must cancel pending auth when target resources disappear (e.g., hot-unplugged devices) to avoid stale authentication prompts.

**Risks / caveats**  
- Uses parent PID as identity; in real systems, DBus identity (`PolkitSystemBusName`) is usually safer and more accurate.
- Minimal error-path handling (e.g., sync authority acquisition errors not deeply handled).
- Cancellation timing is demo-only, not event-driven by real resource lifecycle.

**Study notes**  
- Good example of async completion flow even when operation is canceled.
- Shows practical separation between requesting authorization and handling final result/error.

---

### `sources/base-system/polkit/src/examples/frobnicate.c`
**Purpose**  
Simple executable used as a pkexec target; prints execution context (UID/EUID, args, cwd, environment) to illustrate privilege/context changes.

**Important symbols / configuration**  
- `getuid()` vs `geteuid()` output highlights real vs effective user.
- CWD acquisition is libc-conditional:
  - `get_current_dir_name()` on glibc
  - `getcwd()` fallback otherwise
- Uses GLib helpers: `g_strjoinv`, `g_listenv`, `g_getenv`.

**Dependencies**  
- GLib runtime.
- Standard/POSIX headers (`unistd.h`, `errno.h`, `sys/types.h`).

**Integration role**  
Intended to be launched through pkexec policy action (`run-frobnicate`) so developers can observe environment and privilege characteristics of authorized execution.

**Risks / caveats**  
- Dumps all environment variables; fine for demo, risky for production due to secret leakage.
- No argument validation/behavior beyond introspection.
- Output-only utility; no business logic.

**Study notes**  
- Useful for verifying how pkexec sanitizes/passes environment and sets effective identity.

---

### `sources/base-system/polkit/src/examples/meson.build`
**Purpose**  
Build/install manifest for examples: policy file generation, `cancel` demo build, and installable `pk-example-frobnicate` binary.

**Important symbols / configuration**  
- `policy = 'org.freedesktop.policykit.examples.pkexec.policy'`.
- `i18n.merge_file(...)` compiles/install policy XML from `.in` into `pk_pkgactiondir`.
- Builds:
  - `cancel` from `cancel.c` (not marked `install: true`).
  - `pk-example-frobnicate` from `frobnicate.c` with `install: true`.

**Dependencies**  
- Meson i18n module.
- `libpolkit_gobject_dep` for `cancel`.
- `glib_dep` for frobnicate.
- Project-level vars: `top_inc`, `po_dir`, `its_dir`, `pk_pkgactiondir`.

**Integration role**  
Connects source examples to packaging/runtime layout so policy and executable path alignment works (especially for pkexec policy annotation).

**Risks / caveats**  
- Policy annotation path must match install path of executable (`/usr/bin/pk-example-frobnicate`); packaging divergence breaks authorization mapping.
- `cancel` not installed by default, so it is mainly a developer example.

**Study notes**  
- Demonstrates standard polkit policy translation/install flow via `i18n.merge_file`.

---

### `sources/base-system/polkit/src/examples/org.freedesktop.policykit.examples.pkexec.policy.in`
**Purpose**  
Defines Polkit action for running the example frobnicate program through pkexec, including auth prompt text and default authorization rules.

**Important symbols / configuration**  
- Action ID: `org.freedesktop.policykit.example.pkexec.run-frobnicate`.
- Defaults:
  - `allow_any = no`
  - `allow_inactive = no`
  - `allow_active = auth_admin_keep`
- pkexec binding:
  - `<annotate key="org.freedesktop.policykit.exec.path">/usr/bin/pk-example-frobnicate</annotate>`
- Prompt message includes substitution tokens like `$(user)`, `$(program)`, `$(command_line)`.

**Dependencies**  
- Polkit policy XML DTD (`policyconfig-1.dtd`).
- Runtime pkexec and matching installed binary path.

**Integration role**  
Authorization contract between pkexec invocation and Polkit authority; controls who can run the example and when re-authentication is required.

**Risks / caveats**  
- Hardcoded executable path can drift from distro/custom install layouts.
- `auth_admin_keep` caches admin auth for a period; convenient for demo, may be too permissive for sensitive actions.
- Verbose message tokens may expose command-line/user metadata in prompts.

**Study notes**  
- Good template for defining pkexec-backed custom actions with explicit defaults and path annotation.

---

### `sources/base-system/polkit/src/examples/polkit-raw-dbus.py`
**Purpose**  
Minimal raw D-Bus example invoking `Authority.CheckAuthorization` directly, bypassing libpolkit convenience APIs.

**Important symbols / configuration**  
- Connects to system bus service/object:
  - `org.freedesktop.PolicyKit1`
  - `/org/freedesktop/PolicyKit1/Authority`
  - interface `org.freedesktop.PolicyKit1.Authority`
- Subject tuple:
  - type `'system-bus-name'`
  - dict `{'name': bus.get_unique_name()}`
- Call parameters:
  - `action_id = 'org.freedesktop.policykit.exec'`
  - `flags = 1` (`AllowUserInteraction`)
  - `cancellation_id = ''` (none)

**Dependencies**  
- Python `dbus` bindings.
- System D-Bus and running polkit authority service.

**Integration role**  
Educational bridge for non-C or low-level clients to understand Polkit’s D-Bus contract and parameter shapes.

**Risks / caveats**  
- Python 2 print syntax (`print result`) suggests legacy script; may fail under Python 3 without edits.
- Uses generic action `org.freedesktop.policykit.exec`; real deployments typically check more specific action IDs.
- No exception handling around D-Bus failures.

**Study notes**  
- Useful for inspecting raw method signature semantics before implementing robust wrappers in higher-level code.

