# Research: sources/virtualization-containers/moby/vendor/github.com/moby/profiles/apparmor/apparmor.go

Source group: `group-033763-fff4bcda4064`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/profiles/apparmor/LICENSE`

- **Purpose**: Standard Apache License 2.0 text governing use, modification, redistribution, patent grant, warranty disclaimer, and liability limits for this vendored AppArmor profile package.
- **Important symbols/configuration**:
  - Defines legal terms (`Work`, `Derivative Works`, `Contribution`, `Contributor`).
  - Redistribution conditions in Section 4 (`LICENSE` inclusion, modification notices, retaining notices, `NOTICE` handling).
  - Patent grant and patent-termination trigger in Section 3.
- **Dependencies**: Not code-dependent; compliance-dependent on downstream distribution/repackaging process.
- **Integration role**: Establishes legal terms for shipping this vendored code inside Moby and any downstream binaries/images.
- **Risks**:
  - Missing attribution/notice propagation in derivative distributions.
  - Accidental license incompatibility if local modifications are redistributed without required notices.
  - Patent-litigation clause can terminate granted patent rights.
- **Study notes**:
  - Track whether a `NOTICE` file exists elsewhere in this vendored subtree.
  - Ensure build/release artifacts preserve required license texts.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/profiles/apparmor/apparmor.go`

- **Purpose**: Generate and load a default Linux AppArmor profile for containers, and detect whether a profile is already loaded.
- **Important symbols/configuration**:
  - `profileDirectory = "/etc/apparmor.d"`: lookup root for AppArmor macros/ABI files.
  - `profileData`: template input (`Abi`, `Name`, `DaemonProfile`, `Imports`, `InnerImports`).
  - `generate(...)`: fills template inputs based on macro availability; defaults daemon profile to `unconfined`; prefers `abi/3.0`.
  - `InstallDefault` / `installDefault`: reads `/proc/self/attr/current` to infer daemon AppArmor label, renders profile, loads it.
  - `IsLoaded` / `isLoaded`: scans `/sys/kernel/security/apparmor/profiles` for `<name> (<mode>)`.
  - `loadProfile`: executes `apparmor_parser -Kr` and feeds profile via stdin.
- **Dependencies**:
  - Linux-only build (`//go:build linux`).
  - Runtime files: `/proc/self/attr/current`, `/sys/kernel/security/apparmor/profiles`, `/etc/apparmor.d/...`.
  - External binary: `apparmor_parser`.
  - Internal dependency: `baseTemplate` from `template.go`.
- **Integration role**:
  - Provides the profile-installation path used by container runtime/daemon flow in environments where Moby manages AppArmor profile setup.
  - Bridges static profile template and kernel profile loading.
- **Risks**:
  - Fails on hosts without AppArmor enabled or without `apparmor_parser`.
  - Requires permissions/capabilities to load kernel profile.
  - Assumes specific kernel interface formats; parsing is robust for spaces but still format-sensitive.
  - Macro existence checks can alter rendered policy (`tunables/global`, `abstractions/base`, ABI pinning).
- **Study notes**:
  - Validate behavior on distros with different AppArmor macro layouts.
  - Confirm error handling surfaced to caller is sufficient for operator diagnostics.
  - Review where `InstallDefault` is invoked to understand fallback behavior on non-AppArmor hosts.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/profiles/apparmor/template.go`

- **Purpose**: Defines `baseTemplate`, the AppArmor policy text rendered for container profiles.
- **Important symbols/configuration**:
  - `baseTemplate` policy includes:
    - Optional ABI line (`abi <...>`) and imports from `profileData`.
    - Profile flags: `attach_disconnected`, `mediate_deleted`.
    - Broad allows (`network`, `capability`, `file`, `umount`) plus targeted denies.
    - Explicit deny of `network alg` (AF_ALG).
    - Signal rules for peers: `unconfined`, `runc`, `crun`, daemon profile, and same-container profile.
    - Denials for sensitive `/proc` and `/sys` paths, `mount`, `sysrq-trigger`, `kcore`, kernel security FS.
    - Intra-container ptrace allowance (`peer="{{.Name}}"`).
  - Commented rationale for ABI 3.0 compatibility due to ABI 4+ `network` behavior changes.
- **Dependencies**:
  - Go `text/template` rendering via `apparmor.go`.
  - Template fields from `profileData` (`Name`, `DaemonProfile`, `Abi`, imports arrays).
- **Integration role**:
  - Core security policy artifact used at runtime when `apparmor.go` installs/replaces profiles.
  - Shared-policy alignment note: intended synchronization with containerd/libpod equivalents.
- **Risks**:
  - Policy drift across Moby/containerd/libpod can cause inconsistent runtime behavior/security posture.
  - Overly broad allows (`capability`, `file`) rely on explicit deny list correctness.
  - ABI compatibility tradeoff: pinning to 3.0 improves compatibility but may miss newer ABI semantics.
- **Study notes**:
  - Compare this template with containerd/libpod copies when auditing security changes.
  - Evaluate deny patterns against current kernel paths/features to avoid gaps or false denials.
  - Track upstream AppArmor issue references noted in comments for future policy updates.

