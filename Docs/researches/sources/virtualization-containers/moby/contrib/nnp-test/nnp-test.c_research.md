# Research: sources/virtualization-containers/moby/contrib/nnp-test/nnp-test.c

Source group: `group-032379-00dc89c2938b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/contrib/nnp-test/Dockerfile`

**Purpose**
Builds a minimal Debian-based image that compiles and installs a small static test binary (`nnp-test`) as a setuid executable for privilege-behavior testing.

**Important symbols / configuration**
- `# syntax=docker/dockerfile:1`: enables Dockerfile frontend syntax features.
- `ARG BASE_DEBIAN_DISTRO=trixie`: configurable Debian release; defaults to `trixie`.
- `FROM debian:${BASE_DEBIAN_DISTRO}-slim`: slim base image variant.
- `apt-get install -y gcc libc6-dev --no-install-recommends`: minimal build toolchain.
- `gcc -g -Wall -static nnp-test.c -o /usr/bin/nnp-test`: static build with debug symbols and warnings enabled.
- `chmod +s /usr/bin/nnp-test`: sets setuid bit on test binary.

**Dependencies**
- Debian package repos.
- `gcc`, `libc6-dev`.
- Source file `nnp-test.c` copied from build context.

**Integration role**
Located under Moby `contrib`, this appears to be a support/test artifact for validating security/runtime behavior around privileged binaries (likely tied to no-new-privileges behavior in container execution paths).

**Risks**
- Setuid binary in image can be dangerous if reused outside controlled tests.
- `-static` may increase binary size and can complicate libc/security patch expectations.
- `apt-get` layer lacks cleanup (`/var/lib/apt/lists`), slightly inflating image.
- Defaulting to `trixie` may create drift if CI/runtime expectations target older stable Debian.

**Study notes**
- Key behavior trigger is setuid + runtime execution context.
- To understand test intent fully, correlate with scripts/tests that run this image and with Moby handling of `no-new-privileges`/seccomp/capability settings.

---

## `sources/virtualization-containers/moby/contrib/nnp-test/nnp-test.c`

**Purpose**
Tiny probe program that reports effective UID (`EUID`) to verify whether privilege elevation occurred at execution time.

**Important symbols / configuration**
- `geteuid()` from `<unistd.h>`: retrieves effective user ID.
- `printf("EUID=%d\n", geteuid());`: single observable output.
- `main(int argc, char *argv[])`: arguments are unused.

**Dependencies**
- Standard C library headers:
  - `<stdio.h>`
  - `<unistd.h>`
  - `<sys/types.h>`
- Runtime behavior depends on file mode bits (setuid) and kernel/container security policy.

**Integration role**
Acts as the measurement endpoint for container/runtime tests: if setuid is honored, output should show elevated EUID (commonly `0`); if blocked (e.g., by `no_new_privileges`), EUID should remain non-elevated.

**Risks**
- Minimal validation/error handling (acceptable for probe, but fragile for broader reuse).
- Output-only interface means callers must parse stdout reliably.
- If accidentally distributed, could normalize unsafe setuid testing patterns.

**Study notes**
- Most value comes from observing `EUID` under different run flags/policies.
- Pair with expected test matrix: rootless/rootful, `--security-opt no-new-privileges`, user namespaces, and capability drops.

