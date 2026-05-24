# Research: sources/gaming/gamemode/data/polkit/rules.d/gamemode.rules.in

Source group: `group-017845-48a37cb00b90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamemode/data/polkit/rules.d/gamemode.rules.in`

### Purpose
Template Polkit rule that grants passwordless authorization for specific GameMode helper actions to users in a designated privileged Unix group.

### Important symbols / configuration
- `polkit.addRule(function (action, subject) { ... })`: Registers an authorization rule in Polkit’s JS rules engine.
- Action IDs explicitly allowlisted:
  - `com.feralinteractive.GameMode.governor-helper`
  - `com.feralinteractive.GameMode.gpu-helper`
  - `com.feralinteractive.GameMode.cpu-helper`
  - `com.feralinteractive.GameMode.procsys-helper`
  - `com.feralinteractive.GameMode.profile-helper`
  - `com.feralinteractive.GameMode.x3dmode-helper`
- `subject.isInGroup("@GAMEMODE_PRIVILEGED_GROUP@")`: Template placeholder for build/install-time group substitution.
- `return polkit.Result.YES;`: Unconditional allow when action+group condition matches.

### Dependencies
- Polkit JS rule support (`polkit.addRule`, `polkit.Result`).
- GameMode-defined Polkit action IDs must match installed policy/action definitions.
- System group named by substituted `@GAMEMODE_PRIVILEGED_GROUP@`.

### Integration role
Bridges GameMode helper binaries and system authorization: members of the privileged group can invoke performance-tuning helpers without interactive authentication, enabling seamless runtime tweaks (CPU governor/cores, GPU clocks, proc sysctl, platform profile, X3D mode).

### Risks
- Privilege expansion is broad across multiple hardware/system tuning helpers; compromised user in group gets silent elevation for these actions.
- Misconfigured group substitution or overly broad group membership weakens host security.
- Tight coupling to action ID strings; ID drift breaks authorization unexpectedly.

### Study notes
- Verify where `@GAMEMODE_PRIVILEGED_GROUP@` is substituted (build system/install scripts).
- Cross-check helper action definitions and corresponding helper binaries for exact capability scope.
- Audit default group membership policy in distro packaging and admin docs.

