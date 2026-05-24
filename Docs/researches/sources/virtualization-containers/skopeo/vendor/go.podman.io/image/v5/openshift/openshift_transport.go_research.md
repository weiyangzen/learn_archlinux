# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/openshift/openshift_transport.go

Source group: `group-037509-4f1ee2f6f2c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/openshift/openshift-copies.go`
- **Purpose**: In-tree, heavily pruned copies of Kubernetes/OpenShift clientconfig + transport plumbing, used to load kube config, derive auth/TLS settings, and build HTTP clients for OpenShift API calls without importing the full upstream stacks.
- **Important symbols/config**
  - Config types: `restConfig`, `restTLSClientConfig`, `clientcmdConfig` + `clientcmdCluster/authInfo/context`.
  - Entry flow: `defaultClientConfig()` → `newOpenShiftClientConfigLoadingRules()` (`KUBECONFIG` or `~/.kube/config`) → `ClientConfig()`.
  - Merge/validation: `clientConfigLoadingRules.Load`, `ConfirmUsable`, `validateAuthInfo`, `validateClusterInfo`.
  - TLS/HTTP: `restClientFor`, `transportNew`, `tlsConfigFor`, `loadTLSFiles`, `rootCertPool`.
  - Proxy behavior: `newProxierWithNoProxyCIDR` adds CIDR support to `NO_PROXY`.
  - Env knobs: `KUBECONFIG`, `KUBERNETES_MASTER`, `NO_PROXY`, `DISABLE_HTTP2`.
- **Dependencies**
  - External: `dario.cat/mergo`, `gopkg.in/yaml.v3`, `logrus`, Podman `types.SystemContext`, internal `multierr`.
  - Stdlib-heavy for networking/TLS/path/yaml decode.
- **Integration role**
  - Shared foundation for `newOpenshiftClient` in `openshift.go`; provides base URL, auth material, and custom transport behavior used by source/destination operations.
- **Risks**
  - Vendored fork drift from upstream k8s security/behavior fixes.
  - `validateFileIsReadable` defers `Close` even when `Open` fails (`answer` can be nil) -> potential panic path.
  - HTTPS defaulting logic depends on CA/cert/insecure flags; misconfig can silently choose HTTP.
  - No transport cache; more allocations/connection setup variability.
- **Study notes**
  - Read with upstream intent in mind: most `REMOVED` comments indicate unsupported features (interactive auth, overrides, in-cluster config).
  - Understand two-phase merge semantics (`mapConfig` then reverse `nonMapConfig`) to reason about kubeconfig precedence.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/openshift/openshift.go`
- **Purpose**: Defines `openshiftClient`, an OpenShift API helper for authenticated REST calls and minimal JSON models for image stream/image/signature/status objects.
- **Important symbols/config**
  - Constructor: `newOpenshiftClient(sys, ref)` pulls config from `defaultClientConfig` + `restClientFor`.
  - Core HTTP method: `doRequest(ctx, method, path, body)` sets auth headers, user-agent (`skopeo/<version>`), parses status-style errors.
  - Object fetch: `getImage` hits `/oapi/v1/namespaces/{ns}/imagestreamimages/{stream}@{image}`.
  - Registry ref rewriting: `convertDockerImageReference` replaces internal registry domain with user-facing domain from transport reference.
- **Dependencies**
  - Uses code from `openshift-copies.go` plus `reference`, `iolimits`, `version`, `logrus`.
- **Integration role**
  - Shared by both source and destination implementations for OpenShift control-plane API interactions, while layer/manifest blobs are delegated to docker transport.
- **Risks**
  - Uses legacy `/oapi/v1` endpoints; compatibility risk on clusters where API surface changes.
  - Minimal status parsing may miss non-Status error payload semantics.
  - `requestURL.Path = path` relies on caller-provided safe path construction.
- **Study notes**
  - Keep clear split: OpenShift API is used for metadata/signatures/tag resolution; blob transfer is elsewhere.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/openshift/openshift_dest.go`
- **Purpose**: Implements `private.ImageDestination` for `atomic:` by composing docker destination writes with OpenShift-specific signature upload behavior.
- **Important symbols/config**
  - `openshiftImageDestination` wraps:
    - `docker private.ImageDestination` for blob/manifest commit flow.
    - `client *openshiftClient` for OpenShift image signature API.
  - `newImageDestination` maps OpenShift ref to docker ref `//<domain>/<namespace>/<stream>:<tag>`.
  - `PutManifest` caches manifest digest into `imageStreamImageName` when `instanceDigest == nil`.
  - `PutSignaturesWithFormat`:
    - Fetches current image (`getImage`), deduplicates atomic signatures by content.
    - Generates random unique signature names.
    - POSTs `ImageSignature` to `/oapi/v1/imagesignatures`.
- **Dependencies**
  - Docker transport internals, OCI digest/spec/signature packages, shared `openshiftClient`.
- **Integration role**
  - Bridge layer: writes image content via registry API, then persists OpenShift-native signatures in control-plane API.
- **Risks**
  - Signature-name uniqueness is probabilistic and racy (read-then-generate).
  - Only supports `signature.SimpleSigning`; other formats fail explicitly.
  - Manifest/tag coupling FIXME indicates possible tag-related correctness constraints.
- **Study notes**
  - For behavior debugging, track order: `PutManifest` must precede signature upload for primary manifest flows.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/openshift/openshift_src.go`
- **Purpose**: Implements `private.ImageSource` for `atomic:` by resolving OpenShift imagestream tag metadata to an underlying docker source, and exposing OpenShift signatures.
- **Important symbols/config**
  - Lazy resolve path: `ensureImageIsResolved(ctx)`:
    - GET `/oapi/v1/namespaces/{ns}/imagestreams/{stream}`.
    - Find matching tag event (`tag.Items[0]`).
    - Convert docker ref host via `convertDockerImageReference`.
    - Instantiate docker source and record `imageStreamImageName`.
  - Data-plane passthrough: `GetManifest`, `GetBlob` delegate to resolved docker source.
  - Signature retrieval: `GetSignaturesWithFormat` pulls image signatures from OpenShift image object and maps atomic signatures to `SimpleSigning`.
- **Dependencies**
  - `openshiftClient`, docker reference/source, internal signature abstractions.
- **Integration role**
  - Control-plane lookup + signature extraction wrapper over standard registry pull path.
- **Risks**
  - Tag resolution picks first event only; ordering assumptions depend on API semantics.
  - `No matching tag found` is generic; can hide nuanced imagestream state issues.
  - Uses deprecated transport path and legacy APIs.
- **Study notes**
  - Understand that this source does not implement efficient random-access blob APIs (`NoGetBlobAtInitialize`).

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/openshift/openshift_transport.go`
- **Purpose**: Registers and defines the `atomic` image transport, reference parsing/validation, policy scope integration, and source/destination constructors.
- **Important symbols/config**
  - Registration: `init() { transports.Register(Transport) }`.
  - Transport name: `"atomic"`.
  - Reference parsing:
    - `ParseReference` requires normalized docker ref with **tag**.
    - `NewReference` requires path shape `hostname/namespace/stream:tag` (exactly two path components after host).
  - Policy hooks:
    - `PolicyConfigurationIdentity` and `PolicyConfigurationNamespaces` delegate to docker policy helpers.
    - Scope validation via `scopeRegexp`.
  - Factory methods: `NewImageSource`, `NewImageDestination`, `NewImage`.
  - `DeleteImage` is unimplemented.
- **Dependencies**
  - Docker `reference`, policy config helpers, transport registry, generic image wrapper.
- **Integration role**
  - Front door for `atomic:` references; routes to OpenShift-specific source/destination logic and policy matching.
- **Risks**
  - Strict path/tag constraints may reject references users expect to work (digest-only or deeper paths).
  - Deprecated transport semantics can diverge from modern registry workflows.
- **Study notes**
  - Keep mental model: transport identity is docker-like for policy, but behavior is hybrid OpenShift API + docker registry operations.

