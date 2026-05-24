# Research: sources/graphics/wayland-protocols/staging/security-context/security-context-v1.xml

Source group: `group-022210-448bca7edeca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/staging/security-context/README`
### Purpose
Defines the staging protocol name (`security_context`) and ownership/maintenance contact.

### Important Symbols / Configuration
- Maintainer: `Simon Ser <contact@emersion.fr>` (`@emersion`).
- No behavioral/config content beyond identification.

### Dependencies
- Organizational dependency only: points to who curates protocol changes.

### Integration Role
- Serves as the entry marker for this protocol directory in `wayland-protocols` staging.

### Risks
- Minimal technical risk; primary risk is ambiguity if maintainer metadata becomes outdated.

### Study Notes
- Treat as metadata, not implementation guidance.
- Pair immediately with `security-context-v1.xml` for actual semantics.

---

## `sources/graphics/wayland-protocols/staging/security-context/engines.md`
### Purpose
Documents engine-specific conventions for populating `security-context-v1` metadata and where additional out-of-band metadata lives.

### Important Symbols / Configuration
- Flatpak mapping:
- `sandbox_engine = org.flatpak` (always set).
- `app_id` = Flatpak reverse-DNS application ID (always set).
- `instance_id` = Flatpak sandbox instance ID (always set).
- Out-of-band file path: `$XDG_RUNTIME_DIR/.flatpak/$instance_id/info`.
- Availability constraint: file is readable when `wp_security_context_v1.commit` is called.

### Dependencies
- Depends on Flatpak runtime conventions (`$XDG_RUNTIME_DIR`, instance layout).
- Coupled to protocol fields defined in `security-context-v1.xml`.

### Integration Role
- Provides normalization rules compositors can validate against.
- Bridges protocol metadata with sandbox-engine-native metadata.

### Risks
- If out-of-band file is missing/unreadable at commit time, metadata validation can fail.
- Engine-specific assumptions reduce portability if compositor hardcodes only Flatpak behavior.

### Study Notes
- This is normative for known engine behavior, not a complete security policy.
- Cross-check validations against async `invalid_metadata` behavior in XML.

---

## `sources/graphics/wayland-protocols/staging/security-context/security-context-v1.xml`
### Purpose
Defines Wayland staging protocol `security_context_v1` for registering sandbox-originated client connections with attached security metadata so compositors can apply restrictions.

### Important Symbols / Configuration
- Interfaces:
- `wp_security_context_manager_v1` (v1): creates security contexts bound to a listening socket.
- `wp_security_context_v1` (v1): carries metadata and commit operation.
- Manager errors:
- `invalid_listen_fd` (1): bad listening FD.
- `nested` (2): nested security contexts forbidden.
- Context errors:
- `already_used` (1): requests after `commit` (except `destroy`).
- `already_set` (2): duplicate metadata setter call.
- `invalid_metadata` (3): inconsistent/invalid metadata, including out-of-band mismatch.
- Key requests:
- `create_listener(id, listen_fd, close_fd)`: compositor accepts on `listen_fd`; stops on `close_fd` hangup; survives creator disconnect.
- `set_sandbox_engine(name)`: reverse-DNS engine ID, e.g. `org.flatpak`.
- `set_app_id(app_id)` and `set_instance_id(instance_id)`: engine-defined opaque IDs.
- `commit()`: atomic registration + metadata attach.
- Lifecycle constraints:
- `bind(2)` + `listen(2)` must happen before `create_listener`.
- After passing FDs, only valid operation is closing them.
- Protocol is staging/testing; compatibility rules noted in description.

### Dependencies
- Wayland protocol/object model and FD passing.
- UNIX socket lifecycle semantics (`bind`, `listen`, hangup signaling).
- Engine metadata contract documented in `engines.md`.

### Integration Role
- Sandbox engine side: establishes tagged ingress path for sandboxed clients.
- Compositor side: consumes metadata to enforce capability/policy boundaries and app/instance grouping.
- Security boundary hardening: explicit prohibition of nested security contexts.

### Risks
- Privilege-escalation risk if compositor exposes manager to already-tagged clients or ignores nested checks.
- Metadata spoofing/inconsistency risk if compositor does weak validation.
- Resource/leak risk from mishandled `listen_fd`/`close_fd` lifecycle.
- Asynchronous failure model (`invalid_metadata` may arrive eventually) complicates client error handling.
- Staging status implies potential protocol evolution and integration churn.

### Study Notes
- Model call order strictly: `create_listener` → metadata setters (at most once each) → `commit`.
- Treat `sandbox_engine + app_id` as stable app identity; `sandbox_engine + instance_id` as runtime instance identity.
- Review compositor implementation points where policy decisions are bound to these identifiers.

