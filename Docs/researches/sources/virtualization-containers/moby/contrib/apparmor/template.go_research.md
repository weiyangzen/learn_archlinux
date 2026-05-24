# Research: sources/virtualization-containers/moby/contrib/apparmor/template.go

Source group: `group-032373-8ee0f6394e3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/contrib/apparmor/main.go`

- **Purpose**: Small CLI generator that writes a Docker AppArmor profile file from an embedded Go template.
- **Important symbols/configuration**:
  - `type profileData struct{}`: template data model is currently empty, so profile output is effectively static.
  - `os.Args[1]`: required output path argument.
  - `template.New(...).Parse(dockerProfileTemplate)`: compiles the profile template from `template.go`.
  - `os.MkdirAll(path.Dir(apparmorProfilePath), 0o755)`: ensures target directory exists.
  - `os.OpenFile(..., os.O_WRONLY|os.O_CREATE|os.O_TRUNC, 0o644)`: truncates/recreates profile file.
- **Dependencies**:
  - Go stdlib only: `fmt`, `log`, `os`, `path`, `text/template`.
  - Runtime dependency outside Go: generated profile is meant for AppArmor tooling/system policy load path.
- **Integration role**:
  - Build-time/ops utility under `contrib/`; likely used to materialize `/etc/apparmor.d/...` profile content for Docker environments.
  - Couples directly to `dockerProfileTemplate` constant in sibling file.
- **Risks/limitations**:
  - No validation of output path safety; caller controls destination.
  - Empty template data means no runtime parameterization (e.g., graph path/profile mode can’t be customized here).
  - Uses `complain` profile mode from template (non-enforcing posture unless changed later).
- **Study notes**:
  - Check where this tool is invoked in packaging/install scripts.
  - Verify whether downstream workflows patch template values externally or rely on this exact static output.

## `sources/virtualization-containers/moby/contrib/apparmor/template.go`

- **Purpose**: Defines `dockerProfileTemplate`, a full AppArmor policy for `/usr/bin/docker` and helper subprocess profiles.
- **Important symbols/configuration**:
  - `@{DOCKER_GRAPH_PATH}=/var/lib/docker`: central storage path abstraction used across rules.
  - Top-level profile: `profile /usr/bin/docker (attach_disconnected, complain)`.
  - Broad capability/network allowances (`capability`, `network`, `signal`) plus targeted denies for sensitive paths and ptrace cases.
  - Many subprocess profiles (`/bin/ps`, `/sbin/iptables`, `/sbin/modprobe`, `/sbin/apparmor_parser`, etc.) mostly in `complain` mode.
  - Transition rules: `change_profile -> docker-*` and `-> unconfined`.
- **Dependencies**:
  - AppArmor policy language features (profiles, hats/transitions, capabilities, mount mediation, ptrace/signal controls).
  - Linux filesystem/process interfaces (`/proc`, `/sys`, `/dev`) and Docker runtime artifacts (`/run/docker.sock`, netns paths, boltdb/local-kv files).
- **Integration role**:
  - Serves as the canonical policy text consumed by `main.go` generator.
  - Encodes Docker daemon operational permissions and expected helper binary behaviors.
- **Risks/limitations**:
  - `complain` mode reduces enforcement; good for diagnostics, weaker for hard confinement.
  - Very broad grants (`capability`, `owner /** rw`) can dilute least-privilege goals.
  - Policy appears tied to legacy storage/network file patterns; may drift from newer Docker/runtime layouts.
  - Hardcoded executable paths may fail on distros with different locations.
- **Study notes**:
  - Compare this profile with modern Docker/AppArmor defaults to identify stale rules.
  - Audit whether specific helper profiles can move from `complain` to enforce safely.
  - Validate mount/ptrace/capability rules against current daemon feature set (rootless/userns, alternative storage drivers).

