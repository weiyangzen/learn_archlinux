# Research: sources/desktop/gnome-control-center/panels/system/users/data/net.reactivated.Fprint.Manager.xml

Source group: `group-010130-cf91a0ff5895`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/system/users/data/net.reactivated.Fprint.Device.xml`

- **Purpose:** D-Bus introspection contract for `net.reactivated.Fprint.Device` (fprintd per-device API): claim/release device, list/delete prints, run verify/enroll flows, and expose sensor properties.
- **Important symbols/configuration:**
  - **Auth/PolicyKit actions:** `net.reactivated.fprint.device.verify`, `.enroll`, `.setusername`.
  - **Lifecycle methods:** `Claim(username)` -> action methods (`VerifyStart`, `EnrollStart`, delete methods) -> `VerifyStop`/`EnrollStop` -> `Release`.
  - **User/finger semantics:** empty username means caller; fixed finger-name enum plus `"any"` (valid for verify, not enroll/delete).
  - **Signals:** `VerifyFingerSelected`, `VerifyStatus(result, done)`, `EnrollStatus(result, done)`.
  - **Properties:** `name`, `num-enroll-stages`, `scan-type`, `finger-present`, `finger-needed`.
  - **Error namespace entities:** `net.reactivated.Fprint.Error.*` constants in DOCTYPE.
- **Dependencies:** freedesktop D-Bus introspection format, fprintd runtime service, PolicyKit authorization checks.
- **Integration role:** UI-facing protocol definition for GNOME users/fingerprint settings; drives client state machine and permission/error handling.
- **Risks / gotchas:**
  - Strict state sequencing required (must claim first; must stop/cleanup on terminal states).
  - Disconnect statuses explicitly say device should no longer be used.
  - Doc inconsistency: text mentions `VerifyResult`/`EnrollResult` while declared signals are `VerifyStatus`/`EnrollStatus`.
  - `EnrollStart` references `&FINGER_ALREADY_ENROLLED;` but that entity is not defined in this file.
- **Study notes:** model this as a finite-state workflow with async signals; treat `done` + status codes as authoritative for UI transitions and retry prompts.

---

### `sources/desktop/gnome-control-center/panels/system/users/data/net.reactivated.Fprint.Manager.xml`

- **Purpose:** Minimal manager interface for fingerprint device discovery.
- **Important symbols/configuration:**
  - `GetDevices() -> ao` (all device object paths).
  - `GetDefaultDevice() -> o` with `net.reactivated.Fprint.Error.NoSuchDevice`.
- **Dependencies:** fprintd manager object on system D-Bus.
- **Integration role:** entry point before binding to a concrete `net.reactivated.Fprint.Device` path.
- **Risks / gotchas:** default device may not exist; clients should handle empty list and `NoSuchDevice` fallback.
- **Study notes:** call manager first, then attach per-device interface; avoid assuming exactly one reader.

---

### `sources/desktop/gnome-control-center/panels/system/users/data/org.freedesktop.realmd.xml`

- **Purpose:** Full realmd D-Bus contract for realm discovery, join/leave, deconfigure, and login policy management.
- **Important symbols/configuration:**
  - **Interfaces:** `Provider`, `Service`, `Realm`, `Kerberos`, `KerberosMembership`.
  - **Operation tracking:** many methods accept `options a{sv}` with optional `operation` id; `Service.Cancel(operation)` and `Service.Diagnostics(data, operation)` tie into async workflows.
  - **PolicyKit actions:** `org.freedesktop.realmd.discover-realm`, `.configure-realm`, `.deconfigure-realm`, `.login-policy`.
  - **Capability gating:** `Realm.SupportedInterfaces` determines which extra interfaces/methods are valid.
  - **Credentials model:** `Join/Leave` use `(ssv)` (type, owner, payload variant); supported sets exposed via `SupportedJoinCredentials` / `SupportedLeaveCredentials`.
- **Dependencies:** system D-Bus, realmd daemon/object manager, PolicyKit, underlying realm providers (Kerberos/AD-style backends).
- **Integration role:** schema used by account/domain enrollment UI paths to discover realms, configure membership, and manage permitted login policy.
- **Risks / gotchas:**
  - Async/cancellable operations are best-effort; cancellation not guaranteed.
  - Diagnostics signal can emit partial/multi-line chunks; client must stream-assemble safely.
  - Not all realms are Kerberos; code must branch by `SupportedInterfaces`, not assumptions.
  - Credential payloads are sensitive and variant-typed; serialization/validation mistakes are high impact.
- **Study notes:** treat methods as policy-controlled orchestration API; rely on properties (`Configured`, `LoginPolicy`, etc.) after method return for post-operation truth.

