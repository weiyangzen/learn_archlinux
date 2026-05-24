# Research: sources/virtualization-containers/podman/test/e2e/cdi/device.json

Source group: `group-034849-2c91d28ec2d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/e2e/cdi/device.json`

**Purpose**
- Test fixture for Podman e2e CDI behavior.
- Defines a minimal CDI device spec that injects a host device mount into a container when the device is requested.

**Important symbols / configuration**
- `cdiVersion: "0.3.0"`: Schema/version contract for CDI parser compatibility.
- `kind: "vendor.com/device"`: Fully qualified CDI device class (vendor + type).
- `devices[0].name: "myKmsg"`: Device identifier used in test selection (typically referenced as `vendor.com/device=myKmsg` or equivalent CDI syntax).
- `containerEdits.mounts`: Runtime mutation payload applied to container spec.
  - `hostPath: "/dev/kmsg"`: Host kernel message device.
  - `containerPath: "/dev/kmsg1"`: Target path inside container.
  - `options: ["rw", "rprivate", "rbind"]`: Bind mount flags indicating read-write bind with private propagation.

**Dependencies**
- CDI support in Podman test environment.
- Host must expose `/dev/kmsg`; tests are Linux-specific and privilege-sensitive.
- Runtime must accept and apply `containerEdits.mounts` semantics.

**Integration role**
- Acts as deterministic input for CDI-related e2e tests under Podman.
- Verifies that CDI device resolution translates into expected OCI/container mount edits.

**Risks / edge cases**
- `/dev/kmsg` may be unavailable or restricted in CI/sandboxed hosts, causing flaky failures.
- Mount option handling can vary by kernel/runtime security policy (SELinux/AppArmor/rootless constraints).
- CDI schema drift (if Podman/CDI moves beyond `0.3.0`) may break fixture validity.

**Study notes**
- Compare with other CDI fixtures in the same test tree to understand coverage (env edits, hooks, multiple devices).
- Check corresponding e2e test assertions to see exact expected mount path/flags and failure modes.
- Track CDI version support matrix in Podman to know when fixture updates are required.

