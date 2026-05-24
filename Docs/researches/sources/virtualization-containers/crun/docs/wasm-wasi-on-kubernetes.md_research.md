# Research: sources/virtualization-containers/crun/docs/wasm-wasi-on-kubernetes.md

Source group: `group-029452-8795c1331281`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/docs/crun.svg`

- **Purpose**: Vector badge/logo asset for `crun` docs/branding; appears to combine a mascot-like drawing plus the text label `crun`.
- **Important symbols/config**: Root `<svg>` includes explicit `viewBox`, mm dimensions, and many Inkscape-specific attributes (`inkscape:*`, `sodipodi:*`), plus path-effect defs (`spiro`) and grouped transforms for composition/scaling.
- **Dependencies**: Rendered by any SVG-capable viewer; authoring/editing is clearly Inkscape-oriented (metadata/version and path effects).
- **Integration role**: Non-executable documentation artifact likely used in README/docs sites, release assets, or presentations; no runtime behavior impact on container execution.
- **Risks**: Heavy editor-specific metadata and dense path structure reduce hand-editability; tooling that strips unknown namespaces/effects may alter appearance; typography depends on `Montserrat` availability unless outlines are used.
- **Study notes**: If maintainers need deterministic rendering in pipelines, consider exporting a simplified SVG/PNG variant and documenting canonical source/edit toolchain.

## `sources/virtualization-containers/crun/docs/mono-example.md`

- **Purpose**: How-to for running Windows/.NET (`.exe`) workloads via crun’s `dotnet`/mono handler.
- **Important symbols/config**: OCI annotation `run.oci.handler=dotnet`; image entrypoint/CMD must target a valid `.exe`; podman examples emphasize user namespace flags.
- **Dependencies**: `crun` built with mono/dotnet handler support, mono or other .NET build tooling (`mcs`, Visual Studio, `dotnet build`), and optional `buildah`/`podman`.
- **Integration role**: Bridges OCI image metadata to runtime handler selection so crun executes managed binaries natively in Linux containers.
- **Risks**: Typos/inconsistencies in doc text (`run.oci.handler` typo as `run.oci.handler` vs `run` in prose, “plub config”, “build wasm image” in mono section) can mislead; `FROM scratch` may fail if runtime dependencies for `.exe` are missing; userns requirement is easy to overlook.
- **Study notes**: Validate with current crun build flags and confirm whether annotation-only flow or config handler mapping is preferred in modern Podman/CRI paths.

## `sources/virtualization-containers/crun/docs/wasm-wasi-example.md`

- **Purpose**: Quickstart for building/running WASI workloads with crun locally and via Buildah/Podman.
- **Important symbols/config**: Handler selection via `run.oci.handler=wasm` or `module.wasm.image/variant=compat`; executable artifact must be `.wasm` (or `.wat` in some contexts); sample build uses `--platform=wasi/wasm`.
- **Dependencies**: `crun` compiled with wasm runtime support, Rust toolchain (`cargo`), wasi target, container tools (`buildah`, `podman`).
- **Integration role**: Demonstrates end-to-end mapping from language build output to OCI image and runtime execution under crun.
- **Risks**: Target naming mismatch in text (`wasm32-wasip1` mention vs example command `wasm32-wasip2`) may break copy/paste; wording implies `wasm-pack` though command uses plain `cargo`; doc typos (“plub config”) reduce clarity.
- **Study notes**: Cross-check supported WASI target(s) for the specific crun version and chosen wasm engine before adopting this as canonical onboarding material.

## `sources/virtualization-containers/crun/docs/wasm-wasi-on-kubernetes.md`

- **Purpose**: Operational guidance for running wasm/wasi containers on Kubernetes with crun using CRI-O or containerd.
- **Important symbols/config**: Detection via annotations `run.oci.handler: wasm` or `module.wasm.image/variant=compat`; sidecar-aware alternatives `wasm-smart` / `compat-smart`; containerd `pod_annotations` allowlist is critical for annotation propagation.
- **Dependencies**: Kubernetes + CRI (`cri-o` or `containerd`), `crun` built with exactly one wasm backend (`wasmedge`, `wasmer`, `wasmtime`, or `wamr`), systemd service control.
- **Integration role**: Connects cluster-level pod metadata propagation to OCI spec generation so crun can choose wasm execution path at runtime.
- **Risks**: Annotation propagation behavior differs by CRI and version; sidecar propagation issue is documented as still problematic despite workaround PR; config mistakes (runtime binary path, annotation allowlist) silently route workloads incorrectly.
- **Study notes**: Treat this as version-sensitive ops documentation; verify against current CRI-O/containerd docs and confirm whether bundled distro `crun` includes wasm support before rollout.

