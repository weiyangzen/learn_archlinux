# Research: sources/virtualization-containers/qemu/include/authz/listfile.h

Source group: `group-036361-91b84ce195f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/authz/base.h`

- **Purpose**: Defines the abstract QEMU authorization base type (`QAuthZ`) and the common API contract for all authz backends.
- **Important symbols/config**:
  - `TYPE_QAUTHZ` (`"authz"`): QOM type name.
  - `QAuthZ`, `QAuthZClass`: base instance/class structs.
  - Class vfunc: `bool (*is_allowed)(QAuthZ *authz, const char *identity, Error **errp)`.
  - Public helpers: `qauthz_is_allowed(...)`, `qauthz_is_allowed_by_id(...)`.
- **Dependencies**:
  - `qom/object.h` (QOM object model/type system).
  - `qapi/error.h` (`Error **errp` propagation).
- **Integration role**:
  - Common entry point used by services that must authorize identities.
  - `*_by_id` implies lookup by QOM object ID, enabling runtime-configured authz objects from QMP/CLI.
- **Risks**:
  - API intentionally conflates denial and backend error as `false`; callers must avoid leaking error detail to end users.
  - Identity string semantics are backend-dependent; inconsistent normalization can create policy gaps.
- **Study notes**:
  - Read corresponding `.c` for exact object lookup path in `qauthz_is_allowed_by_id`.
  - Verify all subclasses implement `is_allowed` and error handling consistently.

---

### `sources/virtualization-containers/qemu/include/authz/list.h`

- **Purpose**: Declares list-based authorization backend (`authz-list`) using ordered match rules plus default policy.
- **Important symbols/config**:
  - `TYPE_QAUTHZ_LIST` (`"authz-list"`), `QAuthZList`.
  - Fields: `policy` (fallback), `rules` (`QAuthZListRuleList *`).
  - Constructors/mutators:
    - `qauthz_list_new(...)`
    - `qauthz_list_append_rule(...)`
    - `qauthz_list_insert_rule(...)`
    - `qauthz_list_delete_rule(...)`
  - Rule parameters include `match`, `policy`, `format` (`exact`/`glob` via QAPI enums).
- **Dependencies**:
  - Inherits `authz/base.h`.
  - Uses `qapi/qapi-types-authz.h` for generated rule/policy/format types.
  - QOM (`qom/object.h`).
- **Integration role**:
  - Policy engine for auth decisions where rule ordering and wildcard matching matter.
  - Usable via QMP `object-add` with inline `rules` + `policy`.
- **Risks**:
  - Rule order sensitivity can cause unintended allow/deny outcomes.
  - Glob patterns may be over-broad; fallback policy choice is security-critical.
  - Return type `ssize_t` for rule ops suggests index/error signaling; misuse can hide failures.
- **Study notes**:
  - Inspect implementation for first-match vs last-match semantics and duplicate-rule handling.
  - Trace how QAPI list memory ownership/lifetime is managed during inserts/deletes.

---

### `sources/virtualization-containers/qemu/include/authz/listfile.h`

- **Purpose**: Declares file-backed authz backend (`authz-list-file`) that loads list rules from JSON and can auto-refresh on file changes.
- **Important symbols/config**:
  - `TYPE_QAUTHZ_LIST_FILE` (`"authz-list-file"`), `QAuthZListFile`.
  - Fields:
    - `QAuthZ *list` (delegated in-memory list backend).
    - `char *filename`, `bool refresh`.
    - `QFileMonitor *file_monitor`, `int64_t file_watch`.
  - Constructor: `qauthz_list_file_new(id, filename, refresh, errp)`.
- **Dependencies**:
  - `authz/list.h` (reuses list semantics).
  - `qemu/filemonitor.h` (inotify-style watch abstraction).
  - QOM.
- **Integration role**:
  - Externalizes ACL management to a file, reducing need for QMP updates.
  - Bridges file monitor events to runtime auth rule reload.
- **Risks**:
  - TOCTOU/reload timing issues during updates.
  - Invalid JSON or partial writes can temporarily deny users (or fail-open if implementation is weak; must verify).
  - Watcher portability/availability differences across hosts.
- **Study notes**:
  - Confirm reload behavior on parse failure: retain last good config vs clear rules.
  - Check event debouncing and atomic update recommendations (e.g., write-temp + rename).

---

### `sources/virtualization-containers/qemu/include/authz/pamacct.h`

- **Purpose**: Declares PAM-backed authorization backend (`authz-pam`) that uses PAM account checks for identity authorization.
- **Important symbols/config**:
  - `TYPE_QAUTHZ_PAM` (`"authz-pam"`), `QAuthZPAM`.
  - Field: `char *service` (PAM service name, e.g., `/etc/pam.d/<service>`).
  - Constructor: `qauthz_pam_new(id, service, errp)`.
- **Dependencies**:
  - Inherits base authz API (`authz/base.h`), QOM.
  - PAM library dependency is implied by backend purpose (not directly included in this header).
- **Integration role**:
  - Delegates authorization policy to system PAM stack; integrates QEMU auth with host auth controls.
- **Risks**:
  - Security hinges on correct PAM service file configuration.
  - PAM behavior varies by host distro/modules; operational drift can change access outcomes.
  - Identity format from callers (username vs cert DN) must match PAM rules exactly.
- **Study notes**:
  - Inspect implementation for PAM transaction lifecycle and thread-safety assumptions.
  - Verify timeout/failure handling and whether backend fails closed on PAM errors.

---

### `sources/virtualization-containers/qemu/include/authz/simple.h`

- **Purpose**: Declares minimal exact-identity authorization backend (`authz-simple`).
- **Important symbols/config**:
  - `TYPE_QAUTHZ_SIMPLE` (`"authz-simple"`), `QAuthZSimple`.
  - Field: `char *identity` (single allowed identity).
  - Constructor: `qauthz_simple_new(id, identity, errp)`.
- **Dependencies**:
  - `authz/base.h`, QOM.
- **Integration role**:
  - Lightweight authz option for fixed single-user access scenarios.
  - Configurable via QMP or CLI `-object`.
- **Risks**:
  - Only exact string match; no groups/patterns/rotation support.
  - Fragile if upstream identity representation changes (case/format differences).
  - Easy to misconfigure in multi-user environments.
- **Study notes**:
  - Confirm comparison semantics in `.c` (byte-exact, case-sensitive, whitespace handling).
  - Compare with `authz-list` for scenarios needing extensibility or explicit deny rules.

