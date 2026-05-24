# Research: sources/virtualization-containers/libvirt/tests/qemuvhostuserdata/usr/libexec/qemu/vhost-user/test-vhost-user-gpu

Source group: `group-029796-fb70c0f02992`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/qemuvhostuserdata/usr/libexec/qemu/vhost-user/test-vhost-user-gpu`

**Purpose**  
Tiny test helper that prints a fixed JSON descriptor for a mock vhost-user GPU backend.

**Important symbols/configuration**  
- Shebang: `#!/bin/sh`
- Uses `cat <<EOF ... EOF` to emit JSON.
- Advertised fields:
  - `"type": "gpu"`
  - `"features": ["render-node", "virgl"]`

**Dependencies**  
- POSIX shell and `cat`.
- No runtime args, files, or external services.

**Integration role**  
- Acts as deterministic fixture data for libvirt test coverage around vhost-user backend metadata parsing/handling.
- Likely used where libvirt probes helper output to learn backend type + feature flags.

**Risks / caveats**  
- Static output can drift from real backend behavior if feature names/schema evolve.
- No validation, error handling, or malformed-output paths covered by this script itself.
- JSON formatting is hardcoded; any schema change requires manual edit.

**Study notes**  
- Useful as a “golden” capability sample for GPU (`virgl` + render node path support semantics).
- Pair with parser-side tests to confirm unknown/missing feature handling and backward compatibility.

---

## `sources/virtualization-containers/libvirt/tests/qemuvhostuserdata/usr/libexec/qemu/vhost-user/test-virtiofsd`

**Purpose**  
Minimal test helper that emits fixed JSON describing a mock virtio-fs (`fs`) vhost-user backend.

**Important symbols/configuration**  
- Shebang: `#!/bin/sh`
- Heredoc JSON payload:
  - `"type": "fs"`
  - `"features": ["migrate-precopy"]`

**Dependencies**  
- POSIX shell and `cat`.
- No CLI options or external inputs.

**Integration role**  
- Provides stable fixture output for libvirt tests that consume vhost-user backend self-description.
- Specifically exercises feature discovery for filesystem backends and migration capability flags.

**Risks / caveats**  
- Hardcoded feature list may become stale vs. actual `virtiofsd` capabilities.
- Only happy-path JSON emission; does not model failures, partial data, or invalid schema.

**Study notes**  
- Good anchor for tests around migration-related feature gating (`migrate-precopy`).
- Complement with negative/edge-case fixtures if parser robustness is a concern.

