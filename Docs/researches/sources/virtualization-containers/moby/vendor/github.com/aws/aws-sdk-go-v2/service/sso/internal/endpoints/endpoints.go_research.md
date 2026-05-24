# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/sso/internal/endpoints/endpoints.go

Source group: `group-033016-86e6f7f6c027`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/sso/internal/endpoints/endpoints.go`

### Purpose
Generated AWS SDK v2 endpoint resolver for the SSO service. It maps `(region + endpoint options)` to a concrete `aws.Endpoint`, including partition-aware hostname patterns and FIPS/DualStack variants.

### Important symbols and configuration
- `Options`: Resolver inputs (`Logger`, `LogDeprecated`, `ResolvedRegion`, `DisableHTTPS`, `UseDualStackEndpoint`, `UseFIPSEndpoint`).
- `GetResolvedRegion/GetDisableHTTPS/GetUseDualStackEndpoint/GetUseFIPSEndpoint`: Accessors consumed by shared resolver logic.
- `transformToSharedOptions`: Adapts service-local options to shared internal `endpoints.Options`.
- `Resolver`:
  - field: `partitions endpoints.Partitions`
  - method: `ResolveEndpoint(region, options)` validates non-empty region and delegates to partition resolver.
- `New()`: Constructs resolver with `defaultPartitions`.
- `partitionRegexp`: Region-matching regexes for partitions (`aws`, `aws-cn`, `aws-eusc`, `aws-iso*`, `aws-us-gov`).
- `defaultPartitions`: Core static configuration:
  - Per-partition defaults for normal, `FIPS`, `DualStack`, and `FIPS|DualStack` variants.
  - Explicit region endpoint entries where needed.
  - Domain differences by partition (`amazonaws.com`, `amazonaws.com.cn`, `amazonaws.eu`, `c2s.ic.gov`, etc.).

### Dependencies
- `github.com/aws/aws-sdk-go-v2/aws`: endpoint types, region error, FIPS/DualStack state enums.
- `github.com/aws/aws-sdk-go-v2/internal/endpoints/v2`: shared partition and resolution engine.
- `github.com/aws/smithy-go/logging`: pluggable logging.
- Go `regexp`: partition region classification.

### Integration role
Sits in vendored AWS SSO client internals as the service-specific endpoint data layer. Runtime SSO client calls this resolver to get correct hostnames/signing scope per region/partition and feature flags (FIPS, dualstack, HTTPS toggle).

### Risks / edge cases
- Generated + vendored: manual edits will be overwritten on SDK/vendor refresh.
- Some declared regions map to empty `endpoints.Endpoint{}` (for example `ap-east-2`, `ap-southeast-6`, `ap-southeast-7`, `mx-central-1`, `eusc-de-east-1`), so behavior depends on fallback defaults and may surprise operators.
- `ResolveEndpoint` hard-fails on empty region with `MissingRegionError`.
- `ResolvedRegion` is marked SDK-internal; external use may produce incorrect routing/signing.
- Partition regex drift risk: newly launched region formats rely on future SDK updates.

### Study notes
- This file is data-heavy and logic-light; endpoint behavior is mostly declarative in `defaultPartitions`.
- To trace final endpoint selection, follow `endpoints.Partitions.ResolveEndpoint` in `internal/endpoints/v2`.
- For debugging mismatched endpoints, inspect: input region, partition regex match, variant bits (`FIPS`/`DualStack`), then explicit endpoint override vs partition default.

