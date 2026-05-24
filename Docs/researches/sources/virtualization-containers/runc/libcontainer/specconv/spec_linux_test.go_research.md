# Research: sources/virtualization-containers/runc/libcontainer/specconv/spec_linux_test.go

Source group: `group-037047-7fb7ce721418`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/libcontainer/specconv/example.go`

- **Purpose:** Provides a canonical OCI spec example (`Example`) and a mutator (`ToRootless`) that rewrites a spec for rootless execution.
- **Important symbols/configuration:**  
  - `Example()`: builds a full `specs.Spec` with default process args/env, common mounts, masked/readonly paths, basic capabilities, RLIMIT, namespaces, and baseline device-cgroup deny rule.  
  - Conditional cgroup namespace add: `specs.CgroupNamespace` only when `cgroups.IsCgroup2UnifiedMode()`.  
  - `ToRootless(spec)`: removes `network` and existing `user` ns entries, adds `user` ns, sets 1:1 UID/GID map from `os.Geteuid/Getegid`, rewrites `/sys` mount to read-only `rbind`, strips `uid=`/`gid=` mount options, drops `spec.Linux.Resources`.
- **Dependencies:** `runtime-spec/specs-go`, `opencontainers/cgroups`, plus stdlib `os`, `filepath`, `strings`.
- **Integration role:** Input shaping helper used before `CreateLibcontainerConfig`; tests use it as a baseline valid spec.
- **Risks:** In-place mutation can surprise callers; assumes `spec.Linux` is non-nil; removing resource/cgroup settings and netns is broad and may silently reduce isolation/limits.
- **Study notes:** Compare `ToRootless` behavior with validation path in rootless tests to understand minimum viable rootless spec adjustments.

## FILE: `sources/virtualization-containers/runc/libcontainer/specconv/spec_linux.go`

- **Purpose:** Core OCI-to-libcontainer conversion layer for Linux, including mounts, namespaces, cgroups, seccomp, hooks, devices, userns, and systemd property annotations.
- **Important symbols/configuration:**  
  - `CreateOpts`: conversion inputs (`Spec`, cgroup mode/path choices, rootless toggles).  
  - `CreateLibcontainerConfig`: main orchestration; resolves rootfs path, converts mounts (`createLibcontainerMount` + `parseMountOptions`), devices (`createDevices`), cgroups (`CreateCgroupConfig`), namespaces/userns (`setupUserNamespace`), seccomp (`SetupSeccomp`), Intel RDT, memory policy, personality, hooks.  
  - `initMaps`: one-time maps for namespace translation, mount flags, propagation flags, recursive mount attrs (`r*` flags), extension/complex mount options (`idmap`, `ridmap`), memory policy enums.  
  - `AllowedDevices`: hard-coded default allowed devices appended to cgroup rules for compatibility.  
  - `initSystemdProps` + `checkPropertyName` + `convertSecToUSec`: annotation-driven systemd property ingestion and normalization.
- **Dependencies:** `runtime-spec`, `runc/libcontainer/configs`, `opencontainers/cgroups`, cgroup devices config, seccomp helpers, userns helpers, systemd dbus, `golang.org/x/sys/unix`, logging (`logrus`).
- **Integration role:** This is the central translation boundary between OCI `config.json` semantics and internal runtime execution config; downstream container creation behavior depends on it.
- **Risks:**  
  - Compatibility-over-strictness choices (non-absolute mount destination only warns; permissive default device rules) can preserve legacy behavior but widen attack surface.  
  - `AllowedDevices` behavior is explicitly acknowledged as potentially spec-inconsistent/insecure and not user-disableable here.  
  - Annotation/systemd parsing is strict and can fail startup on malformed values.  
  - Userns path + mapping coexistence has compatibility exceptions with warnings; behavior must remain consistent with containerd/CRI-O expectations.
- **Study notes:**  
  - Track where conversion errors are intentionally deferred vs hard-fail (notably some rootless/cgroup cases).  
  - Mount option parsing is nuanced (`Flags`, `ClearedFlags`, recursive attrs, data options); this is a high-value area for regression reading.

## FILE: `sources/virtualization-containers/runc/libcontainer/specconv/spec_linux_test.go`

- **Purpose:** Regression suite for conversion correctness and backward-compat behavior across hooks, seccomp, cgroups, namespaces, devices, rootless flow, and systemd annotation parsing.
- **Important symbols/configuration:**  
  - Hook conversion tests: `TestCreateCommandHookTimeout`, `TestCreateHooks`.  
  - Seccomp coverage: nil/empty behavior, invalid action/arch failures, full action/operator conversion matrix in `TestSetupSeccomp`.  
  - Cgroup path/mode tests: systemd vs cgroupfs parsing and defaults.  
  - End-to-end validation: `TestSpecconvExampleValidate`, `TestNonZeroEUIDCompatibleSpecconvValidate`, `TestSpecconvNoLinuxSection`.  
  - Namespace/device edge cases: duplicate namespace rejection, userns path+mapping conflict, device dedup and merge behavior.  
  - Systemd annotation parsing/property-name validation: `TestInitSystemdProps`, `TestCheckPropertyName`, benchmark.
- **Dependencies:** Go `testing`, `runtime-spec`, libcontainer `configs` + `validate`, dbus parser, unix constants.
- **Integration role:** Guards the converter’s externally visible behavior; especially important where code keeps legacy semantics intentionally.
- **Risks/gaps:** Userns-dependent tests may skip on unsupported environments; many tests are unit-level and may miss kernel/runtime interaction edge cases; some assertions focus on structure/count and not all semantic corner cases.
- **Study notes:** Use this file as the behavior contract for compatibility decisions in `spec_linux.go` (especially systemd property parsing, seccomp conversion, and device defaults/dedup).

