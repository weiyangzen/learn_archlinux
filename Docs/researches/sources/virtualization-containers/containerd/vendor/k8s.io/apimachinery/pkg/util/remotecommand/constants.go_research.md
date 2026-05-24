# Research: sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/remotecommand/constants.go

Source group: `group-029351-2f0f42a654d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/k8s.io/apimachinery/pkg/util/remotecommand/constants.go`

### Purpose
Defines protocol/version and stream-channel constants for Kubernetes remote command transport (`exec`/`attach`-style streaming), plus related status metadata and default timeout values.

### Important symbols / configuration
- `DefaultStreamCreationTimeout = 30 * time.Second`: default upper bound for stream setup.
- Protocol names:
  - `StreamProtocolV1Name` → `channel.k8s.io` (legacy, known bugs)
  - `StreamProtocolV2Name` → `v2.channel.k8s.io` (bug fixes)
  - `StreamProtocolV3Name` → adds terminal resize support
  - `StreamProtocolV4Name` → adds exit code support
  - `StreamProtocolV5Name` → adds CLOSE signal support
- Status/error typing:
  - `NonZeroExitCodeReason` (`metav1.StatusReason("NonZeroExitCode")`)
  - `ExitCodeCauseType` (`metav1.CauseType("ExitCode")`)
- Stream IDs (multiplexed channels):
  - `StreamStdIn=0`, `StreamStdOut=1`, `StreamStdErr=2`
  - `StreamErr=3`, `StreamResize=4`, `StreamClose=255`
- Negotiation preference:
  - `SupportedStreamingProtocols = [V4, V3, V2, V1]` (ordered)

### Dependencies
- `time` (Go stdlib) for timeout duration.
- `k8s.io/apimachinery/pkg/apis/meta/v1` for API-compatible status reason/cause typing.

### Integration role
This file is a shared contract for client/server remotecommand implementations. Other components use these constants to:
- negotiate subprotocol versions,
- map multiplexed byte streams to semantic channels,
- surface standardized exit-code failures through Kubernetes status objects.

### Risks / gotchas
- `StreamProtocolV5Name` exists, but `SupportedStreamingProtocols` excludes V5 in this snapshot; potential feature mismatch or intentional compatibility pin.
- Channel IDs are protocol-critical; accidental changes break interoperability.
- Legacy V1 remains listed for compatibility, which may preserve older behavior quirks.

### Study notes
- Track where `SupportedStreamingProtocols` is consumed to understand effective negotiation behavior.
- Compare V4 vs V5 handling paths in surrounding code to confirm whether CLOSE signaling is actually active.
- Follow uses of `NonZeroExitCodeReason` / `ExitCodeCauseType` to see how exit status is propagated to callers.

