# Research: sources/gaming/gamemode/data/polkit/actions/com.feralinteractive.GameMode.policy.in

Source group: `group-017844-20aa7eace6cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/gamemode/data/polkit/actions/com.feralinteractive.GameMode.policy.in`

**Purpose**
- Polkit policy template defining privileged GameMode helper actions.
- Gates hardware/system tuning operations (CPU governor/cores, GPU clocks, `/proc/sys`, platform profile, AMD X3D mode) behind explicit authorization.

**Important symbols / configuration**
- Template placeholder: `@LIBEXECDIR@` (resolved at build/install time) in `org.freedesktop.policykit.exec.path`.
- Vendor metadata:
  - `<vendor>Feral GameMode Activation</vendor>`
  - `<vendor_url>http://www.feralinteractive.com</vendor_url>`
- Action IDs (authorization surface):
  - `com.feralinteractive.GameMode.governor-helper` -> `cpugovctl`
  - `...gpu-helper` -> `gpuclockctl`
  - `...cpu-helper` -> `cpucorectl`
  - `...procsys-helper` -> `procsysctl`
  - `...profile-helper` -> `platprofctl`
  - `...x3dmode-helper` -> `x3dmodectl`
- Defaults for all actions are strict deny:
  - `<allow_any>no</allow_any>`
  - `<allow_inactive>no</allow_inactive>`
  - `<allow_active>no</allow_active>`
- GUI auth hint enabled for most helpers via:
  - `org.freedesktop.policykit.exec.allow_gui = true`
  - Notably absent on `governor-helper`.

**Dependencies**
- Polkit runtime + DTD/schema compatibility.
- Installed helper binaries in resolved `LIBEXECDIR`.
- Build system/template substitution pipeline for `.policy.in` -> `.policy`.
- Likely integration with `pkexec`/polkit agent flow from GameMode daemon/client helper invocations.

**Integration role**
- Security boundary between unprivileged GameMode requests and root-level system mutations.
- Central mapping of each privileged operation to an executable path and auth behavior.
- Ensures no implicit active-session elevation (all defaults deny unless site/admin policy overrides).

**Risks / gotchas**
- Mis-resolved `@LIBEXECDIR@` breaks privilege flow or points to wrong binary.
- Policy/action ID drift from code invoking them causes failed authorizations.
- `allow_gui=true` broadens UX path; depends on trusted polkit agents and desktop session integrity.
- Any helper compromise becomes high impact due to root-executed hardware/sysctl changes.
- Vendor URL uses `http` (metadata only, but stale/insecure reference).

**Study notes**
- Cross-check where each action ID is requested in source (daemon/helper launch paths).
- Verify distribution overrides in `/etc/polkit-1/rules.d` and package-installed policy location.
- Confirm why `governor-helper` omits `allow_gui` while others include it (intentional or legacy inconsistency).
- Audit helper binaries (`*ctl`) for argument validation and least-privilege behavior.

