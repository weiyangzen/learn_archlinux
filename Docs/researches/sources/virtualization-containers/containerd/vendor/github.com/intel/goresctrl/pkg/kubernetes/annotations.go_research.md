# Research: sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/kubernetes/annotations.go

Source group: `group-028896-9cbbf109124a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/pkg/kubernetes/annotations.go`

### Purpose
Defines how goresctrl resolves a container “class” from Kubernetes-related annotations, with explicit source tracking (container-level vs pod-level vs missing).

### Important symbols / configuration
- `type ClassOrigin int`
  - Encodes where class info came from.
- Constants:
  - `ClassOriginNotFound`
  - `ClassOriginContainerAnnotation`
  - `ClassOriginPodAnnotation`
- `(ClassOrigin) String() string`
  - Human-readable origin labels for logs/debugging.
- `ContainerClassFromAnnotations(...) (string, ClassOrigin)`
  - Resolution order:
    1. `containerAnnotations[containerAnnotation]`
    2. `podAnnotations[podAnnotationContainerPrefix + containerName]`
    3. `podAnnotations[podAnnotation]`
    4. fallback: `""`, `ClassOriginNotFound`

### Dependencies
- No external imports; pure Go map lookups and string concatenation.
- Depends on caller-provided annotation key names/prefixes and annotation maps.

### Integration role
- Acts as policy glue between CRI/container annotations and Kubernetes pod annotations.
- Provides deterministic precedence and provenance so higher layers can both apply class and explain why that class was selected.

### Risks / edge cases
- Empty-string values are treated as found if key exists; caller must validate semantic correctness of class name.
- Key construction `podAnnotationContainerPrefix + containerName` is convention-sensitive; malformed prefix/container name leads to silent miss.
- No conflict reporting if multiple keys exist with different values; strict precedence may hide misconfiguration.
- `nil` maps are safe for reads but always miss, potentially masking upstream wiring errors.

### Study notes
- This file is intentionally minimal and likely shared utility in vendored Intel `goresctrl`.
- The core behavior to remember is precedence: **container annotation overrides pod-scoped forms**.
- `ClassOrigin` is useful for diagnostics/tests; when tracing class assignment bugs, inspect returned origin first.

