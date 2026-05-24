# Research: sources/virtualization-containers/containerd/docs/cri/architecture.png

Source group: `group-028432-8a9a43eb2ccd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/docs/cri/architecture.md`
- **Purpose:** High-level architecture of containerd’s CRI plugin as the kubelet-facing runtime/image service bridge.
- **Important symbols/config:** CRI RuntimeService + ImageService, containerd internals, CNI networking, sandbox/pause container, pod cgroups/namespaces.
- **Dependencies:** Kubernetes kubelet, CRI API proto, CNI plugins, containerd runtime/image stack.
- **Integration role:** Explains lifecycle sequencing: `RunPodSandbox`-style flow, image pull flow, then workload container creation/start inside sandbox context.
- **Risks:** Conceptual doc only; omits low-level failure paths (CNI errors, partial pull, sandbox startup races), and can lag implementation details.
- **Study notes:** Use this as the mental model before reading `config.md` and `crictl.md`; map each step to concrete CRI calls and runtime classes.

---

### FILE: `sources/virtualization-containers/containerd/docs/cri/architecture.png`
- **Purpose:** Visual diagram referenced by `architecture.md` to show kubelet ↔ CRI plugin ↔ containerd/CNI interactions.
- **Important symbols/config:** Binary PNG asset; no machine-readable config knobs.
- **Dependencies:** Embedded in docs rendering; consumed by markdown viewers/site generators.
- **Integration role:** Complements the textual flow with component boundaries and request directionality.
- **Risks:** Diagram can become stale if plugin IDs/services evolve; binary image is not grep/diff-friendly for semantic changes.
- **Study notes:** Keep a text mapping of each arrow/component in notes so architecture changes are reviewable in PRs.

---

### FILE: `sources/virtualization-containers/containerd/docs/cri/config.md`
- **Purpose:** Primary CRI plugin configuration reference across containerd 1.x and 2.x, including migration/version differences.
- **Important symbols/config:**
  - Config schema header: `version = 2` vs `version = 3` (v2.0+).
  - Plugin ID split in 2.x: `io.containerd.cri.v1.runtime`, `io.containerd.cri.v1.images`, plus legacy `io.containerd.grpc.v1.cri` fields.
  - Cgroup alignment: `SystemdCgroup` and kubelet `cgroupDriver`.
  - Snapshotter/runtime class wiring (`default_runtime_name`, runtime map, `runtime_type`).
  - Transfer Service pull path (v2.1+) vs `use_local_image_pull=true`, with explicit auto-fallback triggers.
  - Registry host config path and deprecations of mirrors/configs/auths.
- **Dependencies:** kubelet config, RuntimeClass objects, CNI directories, transfer service plugin, registry hosts config.
- **Integration role:** Operational contract between kubelet CRI behavior and containerd runtime/image/network internals.
- **Risks:**
  - Mixing old/new plugin IDs during upgrades.
  - Inconsistent cgroup settings across runtime classes.
  - Silent behavior shift due to transfer-service conflict fallback.
  - Deprecated keys still present in old configs causing ambiguity.
- **Study notes:** Build a version-aware config checklist (1.x baseline, 2.0 migration, 2.1 image pull semantics), and validate with `crictl info` after each change.

---

### FILE: `sources/virtualization-containers/containerd/docs/cri/cri.png`
- **Purpose:** PNG asset likely used for CRI documentation visuals (binary diagram/banner).
- **Important symbols/config:** PNG includes embedded ICC/XMP metadata; XMP reports dimensions **2270x476**.
- **Dependencies:** Referenced by docs pages; rendered by markdown/site tooling.
- **Integration role:** Visual aid for CRI doc set; not runtime-affecting.
- **Risks:** Non-text artifact is hard to diff semantically; accessibility/searchability limited without alt-text/context in markdown.
- **Study notes:** If updated, accompany with textual changelog in markdown to keep reviewability.

---

### FILE: `sources/virtualization-containers/containerd/docs/cri/crictl.md`
- **Purpose:** Practical CRI debugging/inspection workflow using `crictl` (plus `ctr` for image import into `k8s.io` namespace).
- **Important symbols/config:**
  - `/etc/crictl.yaml` endpoints (`/run/containerd/containerd.sock`) and debug/timeout.
  - Commands: `pull`, `inspecti`, `runp`, `create`, `start`, `ps`, `exec`, `stats`, `info`, `version`.
  - Namespace note: image import via `ctr -n=k8s.io images import`.
  - Error signature for API mismatch (`runtime.v1alpha2.RuntimeService` unimplemented).
- **Dependencies:** Running containerd+CRI plugin, compatible `crictl` version, optional Docker for tar creation.
- **Integration role:** Fast validation and triage layer over CRI without full Kubernetes control-plane workflows.
- **Risks:**
  - Example outputs are version-sensitive (fields/defaults can differ).
  - Resetting `/etc/containerd/config.toml` from default can overwrite custom ops config.
  - Confusion between `ctr` and `crictl` namespaces/endpoints.
- **Study notes:** Use this as a post-config smoke-test script; keep a local “known-good” command sequence for your cluster baseline.

---

### FILE: `sources/virtualization-containers/containerd/docs/cri/decryption.md`
- **Purpose:** CRI-side encrypted OCI image decryption setup, centered on the `"node"` key model.
- **Important symbols/config:**
  - `[plugins."io.containerd.grpc.v1.cri".image_decryption] key_model = "node"`.
  - `stream_processors` entries for encrypted layer media types.
  - Decoder binary `ctd-decoder` and `--decryption-keys-path`.
  - `OCICRYPT_KEYPROVIDER_CONFIG` env for keyprovider protocol.
- **Dependencies:** `containerd/imgcrypt`, stream processor configuration, local key material, optional keyprovider integration.
- **Integration role:** Connects CRI image pull/unpack path to node-trust decryption workflow.
- **Risks:**
  - Misconfigured stream processors break pulls for encrypted images.
  - Key path/permissions and keyprovider config are operationally sensitive.
  - Doc has explicit 1.4 caveat; behavior differs across versions.
- **Study notes:** Validate decryption in a controlled node first; pair with `config.md` image settings to avoid conflicting pull modes.

