# Research: sources/virtualization-containers/containerd/internal/cri/sputil/securityprofile_linux.go

Source group: `group-028473-477448398551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/containerd/internal/cri/sputil/apparmor_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/internal/cri/sputil/apparmor_linux.go)
- **Purpose:** Translate CRI AppArmor profile input into `runtime.SecurityProfile` and then into containerd `oci.SpecOpts` for Linux containers.
- **Important symbols/config:** `GenerateApparmorSecurityProfile`, `GenerateApparmorSpecOpts`, `appArmorProfileExists`; constants consumed from shared file: `runtimeDefault`, `unconfinedProfile`, `profileNamePrefix`, `appArmorDefaultProfileName`.
- **Dependencies:** CRI API `runtime/v1` profile enums; containerd `contrib/apparmor` (`WithDefaultProfile`, `WithProfile`); OCI spec option type; kernel AppArmor profile list at `/sys/kernel/security/apparmor/profiles`.
- **Integration role:** Security-policy adapter layer between kube/CRI profile semantics and OCI runtime spec mutation.
- **Risks:** Host-path dependency for profile existence checks can fail on systems without mounted/accessible AppArmor fs; privileged containers intentionally bypass profile application; strict validation rejects `LocalhostRef` unless `ProfileType=Localhost`.
- **Study notes:** Default behavior when AppArmor is enabled and profile is unspecified is to apply containerd default profile (Kubernetes compatibility behavior).

### [sources/virtualization-containers/containerd/internal/cri/sputil/apparmor_linux_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/internal/cri/sputil/apparmor_linux_test.go)
- **Purpose:** Table-driven validation of AppArmor profile parsing + spec option generation behavior.
- **Important symbols/config:** `TestGenerateApparmorSpecOpts`; cases cover legacy string profile path flow and direct `SecurityProfile` flow.
- **Dependencies:** `testify/assert`; `contrib/apparmor`; `internal/cri/util.DeepCopy`; OCI runtime-spec structs for behavior-equivalence comparison of `SpecOpts`.
- **Integration role:** Guards compatibility rules for disabled feature handling, unconfined/default/localhost types, privileged bypass, and invalid profile combinations.
- **Risks:** Success path for real existing localhost AppArmor profile is noted as TODO, so positive host-profile presence isn’t directly exercised.
- **Study notes:** Test compares resulting spec mutations by executing both expected and actual `SpecOpts` over cloned specs, not function pointer equality.

### [sources/virtualization-containers/containerd/internal/cri/sputil/seccomp_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/internal/cri/sputil/seccomp_linux.go)
- **Purpose:** Convert seccomp profile strings/defaults into `SecurityProfile` and derive OCI seccomp `SpecOpts`.
- **Important symbols/config:** `GenerateSeccompSecurityProfile(profilePath, unsetProfilePath)` with fallback order; `GenerateSeccompSpecOpts`; `profileNamePrefix` trimming for localhost profiles.
- **Dependencies:** CRI API profile enums; containerd `contrib/seccomp` (`WithDefaultProfile`, `WithProfile`); OCI spec option type.
- **Integration role:** CRI-to-runtime seccomp policy bridge, including compatibility behavior for explicit default paths and kube-style localhost refs.
- **Risks:** No existence check for localhost seccomp profile path at generation time (errors likely deferred to later runtime consumption); disabled-seccomp mode rejects non-unconfined explicit settings.
- **Study notes:** Privileged short-circuit runs before seccomp-enabled checks, so privileged containers skip seccomp regardless of input profile.

### [sources/virtualization-containers/containerd/internal/cri/sputil/seccomp_linux_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/internal/cri/sputil/seccomp_linux_test.go)
- **Purpose:** End-to-end unit checks for seccomp profile parsing + spec option generation across legacy and structured CRI inputs.
- **Important symbols/config:** `TestGenerateSeccompSecurityProfileSpecOpts`; covers runtime/default, docker/default, unconfined, localhost, disabled seccomp, privileged mode, and `unset/defaultProfile` fallback.
- **Dependencies:** `testify/assert`; `contrib/seccomp`; `util.DeepCopy`; OCI runtime-spec with populated Linux capabilities to exercise default-profile logic paths.
- **Integration role:** Regression net for CRI behavior contracts and seccomp defaulting semantics.
- **Risks:** Like AppArmor tests, behavior is validated via spec mutation equality; runtime-level failure modes (e.g., missing local profile file at runtime) are not directly integration-tested here.
- **Study notes:** Includes explicit invalid-struct case (`RuntimeDefault` + non-empty `LocalhostRef`) to verify input schema enforcement.

### [sources/virtualization-containers/containerd/internal/cri/sputil/securityprofile_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/internal/cri/sputil/securityprofile_linux.go)
- **Purpose:** Shared parser mapping profile-path strings to CRI `SecurityProfile` structs for both AppArmor and seccomp code paths.
- **Important symbols/config:** `generateSecurityProfile`; constants: `profileNamePrefix` (`localhost/`), `runtimeDefault`, `dockerDefault`, `appArmorDefaultProfileName`, `unconfinedProfile`, `seccompDefaultProfile`.
- **Dependencies:** CRI API profile enum types; `strings` prefix utilities.
- **Integration role:** Central normalization point ensuring old string profile values become typed `SecurityProfile` used by downstream AppArmor/seccomp option generators.
- **Risks:** Hard requirement that custom/local profiles include `localhost/` prefix; invalid strings fail early with error.
- **Study notes:** `docker/default` and empty string normalize to `RuntimeDefault`, preserving backward-compatible default behavior.

