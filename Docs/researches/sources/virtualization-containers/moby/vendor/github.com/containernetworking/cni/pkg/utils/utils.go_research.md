# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/utils/utils.go

Source group: `group-033255-120caf0df5b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/utils/utils.go`

### Purpose
Utility-level validation helpers for core CNI identifiers:
- `containerID`
- `networkName`
- interface name (`ifName`)

These checks enforce basic input hygiene before plugin/runtime operations proceed.

### Important Symbols and Configuration
- `cniValidNameChars = [a-zA-Z0-9][a-zA-Z0-9_.\-]`
  - First character must be alphanumeric.
  - Remaining characters may include alphanumeric, `_`, `.`, `-`.
- `cniReg = regexp.MustCompile("^" + cniValidNameChars + "*$")`
  - Shared regex for `containerID` and `networkName`.
- `maxInterfaceNameLength = 15`
  - Matches Linux interface-name ceiling (`IFNAMSIZ-1` behavior).
- `ValidateContainerID(containerID string) *types.Error`
- `ValidateNetworkName(networkName string) *types.Error`
- `ValidateInterfaceName(ifName string) *types.Error`

### Dependencies
- Stdlib:
  - `regexp` for name validation
  - `bytes` + `unicode` for rune-wise interface-name checks
  - `fmt` for formatted error details
- CNI package:
  - `github.com/containernetworking/cni/pkg/types`
  - Uses typed CNI error codes via `types.NewError(...)`

### Integration Role
This file acts as a shared guardrail layer likely called by CNI runtime paths and plugins before network operations.  
By returning `*types.Error` with CNI-specific codes, it standardizes error classification for upstream callers and CLI/runtime diagnostics.

### Risks / Edge Cases
- Regex allows single-character IDs/names and does not impose max length for `containerID`/`networkName`.
- ASCII-only policy for ID/name (non-ASCII rejected by regex).
- Interface validation forbids `/`, `:`, whitespace, `"."`, `".."`, and length > 15, but does not explicitly restrict other punctuation/control chars beyond whitespace.
- Uses `bytes.Runes([]byte(ifName))`; behavior is rune-based but still tied to original byte sequence validity.

### Study Notes
- `containerID` and `networkName` share identical character policy; only error codes/messages differ.
- Interface rules are Linux-kernel-aligned and stricter in length handling than many generic string validators.
- Error code mapping matters for consumers:
  - Missing/invalid container/env inputs -> `ErrInvalidEnvironmentVariables` / `ErrUnknownContainer`
  - Invalid/missing network name -> `ErrInvalidNetworkConfig`

