# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/sts/types/errors.go

Source group: `group-033024-60aea984c5da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/sts/types/errors.go`

- **Purpose**: Defines STS service-specific error types returned by AWS SDK v2 STS operations, with consistent formatting and Smithy fault classification.
- **Important symbols/configuration**:
  - Error structs like `ExpiredTokenException`, `IDPRejectedClaimException`, `PackedPolicyTooLargeException`, `RegionDisabledException`, etc.
  - Shared fields: `Message *string`, `ErrorCodeOverride *string`, embedded `noSmithyDocumentSerde`.
  - Methods per type:
    - `Error()` -> `"Code: Message"` string
    - `ErrorMessage()` -> safe nil handling for `Message`
    - `ErrorCode()` -> default service code unless overridden
    - `ErrorFault()` -> always `smithy.FaultClient`
- **Dependencies**:
  - `fmt` for formatted error text
  - `github.com/aws/smithy-go` for `ErrorFault`/fault typing
  - local alias type `noSmithyDocumentSerde` (from `types.go`)
- **Integration role**:
  - Used by STS client deserialization/error handling so callers can type-assert specific failure modes and decide retry vs re-auth vs request fix.
  - Vendored under Moby, so container-related flows that rely on STS inherit these exact typed errors.
- **Risks**:
  - Generated/vendor code: manual edits will be lost and can desync with upstream SDK.
  - `ErrorFault()` is uniformly client fault; retry behavior must still inspect specific type/message (e.g., transient IDP communication can still be retryable).
  - Code strings vary (`...Exception` suffix present on some, absent on others like `IDPRejectedClaim`), so string matching can be brittle.
- **Study notes**:
  - Prefer Go type assertions over string matching on `Error()` output.
  - `ErrorCodeOverride` implies transport/runtime may rewrite codes; treat `ErrorCode()` as canonical accessor.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/sts/types/types.go`

- **Purpose**: Defines core STS data models for successful responses and request payload components (credentials, assumed role identity, session tags/policies/context).
- **Important symbols/configuration**:
  - `AssumedRoleUser` (`Arn`, `AssumedRoleId`)
  - `Credentials` (`AccessKeyId`, `SecretAccessKey`, `SessionToken`, `Expiration *time.Time`)
  - `FederatedUser` (`Arn`, `FederatedUserId`)
  - `PolicyDescriptorType` (`Arn`)
  - `ProvidedContext` (`ContextAssertion`, `ProviderArn`)
  - `Tag` (`Key`, `Value`)
  - `type noSmithyDocumentSerde = smithydocument.NoSerde`
  - Comments mark many fields as “required”, but fields are still pointers in Go.
- **Dependencies**:
  - `github.com/aws/smithy-go/document` for `NoSerde`
  - Go `time` package for credential expiration timestamps
- **Integration role**:
  - Shared DTO layer for STS operations in the SDK; other STS input/output structs compose these types.
  - In Moby’s vendored tree, this is the canonical shape for temporary credential handling via STS.
- **Risks**:
  - Pointer-based required fields can still be nil at runtime; consumers must validate before dereference.
  - Time handling (`Expiration`) needs correct UTC/clock-skew handling in callers.
  - Vendored generated models can lag upstream AWS model changes until vendor refresh.
- **Study notes**:
  - Understand where these types are embedded in STS operation input/output files to trace full auth flow.
  - Pay attention to session tag/policy size constraints since related failures map to `PackedPolicyTooLargeException` in `errors.go`.

