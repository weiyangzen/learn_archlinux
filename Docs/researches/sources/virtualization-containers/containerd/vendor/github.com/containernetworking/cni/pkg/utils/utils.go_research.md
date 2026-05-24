# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/utils/utils.go

Source group: `group-028810-5a61d6b4e913`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/utils/utils.go`

### Purpose
Utility validators for CNI runtime inputs: `containerID`, `networkName`, and interface names. Centralizes input sanity checks and returns typed CNI errors (`*types.Error`) rather than generic Go errors.

### Important symbols / configuration
- `cniValidNameChars = [a-zA-Z0-9][a-zA-Z0-9_.\-]`
  - Defines allowed name pattern: first char must be alnum; subsequent chars can be alnum, `_`, `.`, `-`.
- `maxInterfaceNameLength = 15`
  - Enforces Linux interface name max (IFNAMSIZ-1 visible chars).
- `cniReg = regexp.MustCompile("^" + cniValidNameChars + "*$")`
  - Shared regex used by both container and network validators.
- `ValidateContainerID(containerID string) *types.Error`
  - Empty -> `ErrUnknownContainer`; invalid chars -> `ErrInvalidEnvironmentVariables`.
- `ValidateNetworkName(networkName string) *types.Error`
  - Empty/invalid -> `ErrInvalidNetworkConfig`.
- `ValidateInterfaceName(ifName string) *types.Error`
  - Rules: non-empty, `<=15`, not `.`/`..`, and must not contain `/`, `:`, or Unicode whitespace.

### Dependencies
- Stdlib: `bytes`, `fmt`, `regexp`, `unicode`.
- CNI type system: `github.com/containernetworking/cni/pkg/types` for structured error codes/messages.

### Integration role
Vendored helper layer likely called during CNI plugin execution and env/config parsing in containerd networking flows. It acts as an early gate before lower-level namespace/link operations, improving error quality and reducing invalid state propagation.

### Risks / edge cases
- Regex allows single-character names and disallows leading `_`/`.`/`-`; this is stricter than some ecosystems may expect.
- Interface validation checks rune-by-rune via `bytes.Runes([]byte(ifName))`; malformed UTF-8 becomes replacement runes but still mostly safe for forbidden-char checks.
- Error code semantics differ per validator (`ErrUnknownContainer` vs config/env codes); callers may rely on these distinctions.
- Interface rule enforces Linux assumptions; portability to non-Linux naming rules is limited.

### Study notes
- Compare with Linux kernel `dev_valid_name()` behavior for exact parity (`net/core/dev.c` reference in comments).
- Trace call sites to confirm where these typed errors are surfaced to users (CLI/log/API), since message consistency matters for ops/debugging.
- In audits, verify no duplicate/competing validators in other vendored or local paths that could diverge behavior.

