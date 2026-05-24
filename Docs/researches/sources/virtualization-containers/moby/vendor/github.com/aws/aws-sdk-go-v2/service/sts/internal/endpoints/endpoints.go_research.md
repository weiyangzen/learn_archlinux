# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/sts/internal/endpoints/endpoints.go

Source group: `group-033023-ebc73a5fc25c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/sts/internal/endpoints/endpoints.go`

- **Purpose:** Generated STS endpoint resolution table and adapter layer for AWS SDK v2. It maps `(region, FIPS, dualstack, HTTPS preference)` to concrete hostnames across AWS partitions.
- **Important symbols/configuration:**
  - `Options`: resolver input (`Logger`, `LogDeprecated`, `ResolvedRegion`, `DisableHTTPS`, `UseDualStackEndpoint`, `UseFIPSEndpoint`) plus getter methods used by shared endpoint machinery.
  - `transformToSharedOptions`: converts service-local `Options` to shared `internal/endpoints/v2.Options`.
  - `Resolver` with `partitions endpoints.Partitions`; `New()` injects `defaultPartitions`.
  - `ResolveEndpoint(region, options)`: guards empty region (`aws.MissingRegionError`) then delegates to partition resolver.
  - `partitionRegexp`: partition-specific region matchers (`aws`, `aws-cn`, `aws-eusc`, `aws-iso*`, `aws-us-gov`).
  - `defaultPartitions`: core data model:
    - Per-partition defaults for `Variant` combinations (`0`, `FIPS`, `DualStack`, `FIPS|DualStack`).
    - Explicit endpoint overrides (notably `aws-global -> sts.amazonaws.com` with signing region `us-east-1`).
    - Deprecated legacy `*-fips` region aliases marked with `Deprecated: aws.TrueTernary` and credential-scope rewrites.
- **Dependencies:** `aws` types/errors and ternary flags, shared endpoint engine (`internal/endpoints/v2` types like `Partitions`, `EndpointKey`, variants, `CredentialScope`), `smithy-go/logging`, and Go `regexp`.
- **Integration role:** Service-internal resolver used by STS client endpoint middleware; keeps partition/variant routing data co-located with generated SDK model so higher layers can request endpoints consistently without hardcoding hostnames.
- **Risks/edge cases:**
  - Generated/vendor file: manual edits will be overwritten on SDK regeneration/update.
  - Behavior is data-driven; stale partition tables or missing new regions in vendored SDK can cause incorrect resolution.
  - `ResolvedRegion` is SDK-internal; app-level misuse can force unexpected endpoint/signing behavior.
  - Deprecated `*-fips` aliases still resolve but may trigger deprecation logging if enabled.
- **Study notes:** Focus on how `endpoints.Partitions.ResolveEndpoint` consumes `DefaultKey{Variant}` + `EndpointKey{Region,Variant}` precedence, and compare partition-specific hostname patterns (commercial, China, GovCloud, ISO) to understand why STS signing/host differs by partition.

