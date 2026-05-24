# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/openshift/openshift_transport.go

Source group: `group-035699-62003365d559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/openshift/openshift-copies.go`

- **Purpose**: Vendored, heavily-pruned reimplementation of Kubernetes/OpenShift client config + transport plumbing used by this deprecated `atomic:` transport. It loads kubeconfig, resolves auth/TLS, builds HTTP transport, and returns a base API URL plus optional custom `http.Client`.
- **Important symbols/configuration**:  
  `defaultClientConfig`, `clientConfigLoadingRules.Load`, `directClientConfig.ClientConfig`, `validateAuthInfo`, `validateClusterInfo`, `restClientFor`, `defaultServerURLFor`, `tlsConfigFor`, `newProxierWithNoProxyCIDR`; env/config inputs include `KUBECONFIG`, `KUBERNETES_MASTER`, `NO_PROXY`, `DISABLE_HTTP2`, `~/.kube/config`.
- **Dependencies**: Go stdlib networking/TLS/yaml; `dario.cat/mergo` for merge precedence; `go.podman.io/image/v5/types` (`SystemContext.BaseTLSConfig`); `multierr` formatter; `homedir`; `logrus`.
- **Integration role**: Core bootstrap layer for `openshiftClient` in `openshift.go`; every source/destination operation depends on this to discover cluster endpoint, credentials (bearer/basic/cert), and transport behavior.
- **Risks**:  
  `validateFileIsReadable` can panic if `os.Open` fails (deferred `answer.Close()` on nil); many upstream features removed (no overrides/in-cluster/interactive fallback); HTTPS inference is heuristic; CA pool replacement drops system roots when custom CA present; custom merge semantics can be subtle; auth method conflict checks may reject mixed configs.
- **Study notes**: Focus first on config precedence (`KUBECONFIG` list + merge direction), then TLS setup (`loadTLSFiles`/`tlsConfigFor`), then proxy CIDR handling (NO_PROXY enhancement). Treat this file as compatibility shim rather than full k8s client behavior.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/openshift/openshift.go`

- **Purpose**: Defines `openshiftClient`, the low-level OpenShift API caller (auth headers, request execution, status/error handling) plus minimal API object structs used by src/dest layers.
- **Important symbols/configuration**:  
  `newOpenshiftClient`, `doRequest`, `getImage`, `convertDockerImageReference`; headers set include `Authorization`, `Accept`, `User-Agent (skopeo/<version>)`, optional JSON `Content-Type`.
- **Dependencies**: Config/transport from `openshift-copies.go`; JSON handling; `iolimits.ReadAtMost` for bounded status-body reads; `docker/reference` domain logic; `version.Version`.
- **Integration role**: Shared HTTP/API facade consumed by `openshift_src.go` (resolve tags/signatures) and `openshift_dest.go` (signature upload and image lookup).
- **Risks**: Path assignment uses `requestURL.Path = path` without path escaping/validation (noted FIXME); weak API typing/version checks; special-cases `101 Switching Protocols` from upstream legacy; errors rely on JSON `status.Message` presence.
- **Study notes**: This file is transport glue, not business policy. The real copy logic lives in src/dest; here, verify auth precedence (bearer over basic) and URL rewriting behavior.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/openshift/openshift_dest.go`

- **Purpose**: Implements `private.ImageDestination` for `atomic:` by delegating blob/manifest storage to Docker registry APIs, then writing OpenShift image signatures via OpenShift API.
- **Important symbols/configuration**:  
  `openshiftImageDestination`, `newImageDestination`, `PutManifest`, `PutSignaturesWithFormat`, `CommitWithOptions`; state key `imageStreamImageName` (manifest digest tracking).
- **Dependencies**: `docker` transport destination, `manifest.Digest`, `signature` package, `set` helper, OpenShift client for `GET imagestreamimage` + `POST /oapi/v1/imagesignatures`.
- **Integration role**: Hybrid write path: content upload goes to registry (`docker`), signature metadata goes to OpenShift API objects.
- **Risks**: Signature name generation is racy (best-effort uniqueness only); only Simple Signing format accepted; if `PutManifest` with non-nil instance digest, primary digest state may remain unset; tag-based push caveat noted in FIXME (embedded tag/signature portability constraints).
- **Study notes**: Understand this as a two-phase write model: registry first, OpenShift signature resource second. Signature dedup checks content equality only for atomic type.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/openshift/openshift_src.go`

- **Purpose**: Implements `private.ImageSource` for `atomic:` by resolving imagestream tag -> concrete docker reference/image digest through OpenShift API, then delegating blob/manifest reads to Docker source.
- **Important symbols/configuration**:  
  `openshiftImageSource`, `ensureImageIsResolved`, `GetManifest`, `GetBlob`, `GetSignaturesWithFormat`; cached state `docker` + `imageStreamImageName`.
- **Dependencies**: OpenShift client (`/oapi/v1/namespaces/.../imagestreams/...` and imagestreamimage fetch), `docker` source, `signature` conversion helpers.
- **Integration role**: Read path bridge between OpenShift imagestream semantics and registry distribution APIs; also exposes OpenShift-stored signatures.
- **Risks**: Resolution picks first tag event item only; error message for missing tag is generic; no deep schema/version validation; `NoGetBlobAtInitialize` intentionally disables ranged blob API optimization.
- **Study notes**: Critical control point is `ensureImageIsResolved`: it determines both which manifest is read and which image signatures are queried. Debugging read mismatches should start there.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/openshift/openshift_transport.go`

- **Purpose**: Registers and defines the `atomic` image transport, parses/validates references, and wires lifecycle methods (`NewImageSource`, `NewImageDestination`, policy identity/namespaces).
- **Important symbols/configuration**:  
  `Transport`, `ParseReference`, `NewReference`, `openshiftReference`, `ValidatePolicyConfigurationScope`, `PolicyConfigurationIdentity/Namespaces`.
- **Dependencies**: `docker/reference` parsing, `policyconfiguration` helpers, `transports.Register`, `genericImage.FromReference`, storage regexp utility.
- **Integration role**: Entry point from containers/image transport registry into OpenShift-specific src/dest implementations.
- **Risks**: Strict reference shape (`hostname/namespace/stream:tag`) rejects digest-only/name-only refs; delete operation unsupported; scope regex must stay aligned with reference grammar.
- **Study notes**: For policy/debug work, differentiate `StringWithinTransport` (UI-ish canonical ref) vs `PolicyConfigurationIdentity` (policy key). This file is mostly adapter/validation logic, minimal network behavior.

