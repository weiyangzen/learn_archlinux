# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/cloudwatchlogs/api_op_ListSourcesForS3TableIntegration.go

Source group: `group-033006-c25879e399b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `api_op_ListIntegrations.go`
- **Purpose:** Lists CloudWatch Logs integrations in the account (currently effectively OpenSearch-only, one integration/account per comments).
- **Important symbols/config:** `ListIntegrationsInput` filters (`IntegrationNamePrefix`, `IntegrationStatus`, `IntegrationType`); `IntegrationSummaries` output.
- **Dependencies:** `types.IntegrationStatus/IntegrationType/IntegrationSummary`, Smithy middleware stack, AWS JSON 1.1 serializers/deserializers.
- **Integration role:** Read-side discovery API for integration lifecycle flows (paired with `PutIntegration`).
- **Risks:** Service-side product limits (single integration) can surprise callers expecting plural semantics.
- **Study notes:** No paginator helper here; callers needing full scans must handle `NextToken` only if service later adds pagination fields.

### `api_op_ListLogAnomalyDetectors.go`
- **Purpose:** Enumerates log anomaly detectors.
- **Important symbols/config:** Input filters (`FilterLogGroupArn`, `Limit`, `NextToken`); output `AnomalyDetectors`, `NextToken`; paginator with `StopOnDuplicateToken`.
- **Dependencies:** `types.AnomalyDetector`; standard operation middleware chain.
- **Integration role:** Inventory/read path for anomaly detection management UIs/automation.
- **Risks:** Token expiry (24h) and duplicate token handling; incomplete traversal if pagination loop is wrong.
- **Study notes:** Paginator clones params each call, injects `addIsPaginatorUserAgent`.

### `api_op_ListLogGroups.go`
- **Purpose:** Lists log groups with rich filtering (class, regex name patterns, tags, field indexes, data sources, linked accounts).
- **Important symbols/config:** `IncludeLinkedAccounts`, `AccountIdentifiers`, `DataSources`, `FieldIndexNames`, `LogGroupTags`, `LogGroupNamePattern`; validation middleware present.
- **Dependencies:** `types.LogGroupSummary`, `types.LogGroupClass`, filter structs in `types`.
- **Integration role:** Core discovery API feeding nearly all log-group scoped operations.
- **Risks:** Complex filter semantics (AND across dimensions, OR within dimension) can cause misinterpreted results.
- **Study notes:** Cross-account observability support is explicit; parse docs carefully for linked-account behaviors.

### `api_op_ListLogGroupsForQuery.go`
- **Purpose:** Returns log groups actually used by a specific Insights query execution.
- **Important symbols/config:** Required `QueryId`; pagination via `MaxResults`/`NextToken`; output `LogGroupIdentifiers`.
- **Dependencies:** Query lifecycle coupling to `StartQuery`; validation middleware.
- **Integration role:** Post-query introspection/debugging for dynamic SOURCE/filterIndex selection.
- **Risks:** Requires valid historical query id; token expiry may break delayed pagination.
- **Study notes:** Paginator maps option `Limit` to request `MaxResults` (name mismatch worth remembering).

### `api_op_ListScheduledQueries.go`
- **Purpose:** Lists scheduled queries, optionally filtered by enabled/disabled state.
- **Important symbols/config:** `State`, `MaxResults`, `NextToken`; paginator included.
- **Dependencies:** `types.ScheduledQueryState`, `types.ScheduledQuerySummary`.
- **Integration role:** Scheduled query governance and monitoring dashboards.
- **Risks:** Missing state filter may unintentionally process disabled jobs too.
- **Study notes:** Standard paginator pattern identical to other list APIs.

### `api_op_ListSourcesForS3TableIntegration.go`
- **Purpose:** Lists data source associations under an S3 Table Integration.
- **Important symbols/config:** Required `IntegrationArn`; paged `MaxResults`/`NextToken`; output `[]types.S3TableIntegrationSource`.
- **Dependencies:** Newer CloudWatch Logs integration types; validation middleware.
- **Integration role:** Read path for data-lake/query-access association management.
- **Risks:** ARN correctness and pagination handling are main client-side failure points.
- **Study notes:** Strongly typed source records suggest downstream automation should rely on `types` model, not raw maps.

### `api_op_ListTagsForResource.go`
- **Purpose:** Generic tag listing for supported CloudWatch Logs resources.
- **Important symbols/config:** Required `ResourceArn`; output `map[string]string`.
- **Dependencies:** Generic tagging API family (`TagResource`/`UntagResource`).
- **Integration role:** Preferred tagging read API replacing legacy log-group-specific variant.
- **Risks:** ARN format mismatches across resource types.
- **Study notes:** Use this over deprecated `ListTagsLogGroup`.

### `api_op_ListTagsLogGroup.go`
- **Purpose:** Legacy log-group-specific tag listing API (deprecated).
- **Important symbols/config:** Required `LogGroupName`; output tags map.
- **Dependencies:** Same middleware stack; dedicated validation middleware.
- **Integration role:** Backward compatibility for older callers.
- **Risks:** Deprecation drift; future removal risk in dependent code.
- **Study notes:** Migrate callers to `ListTagsForResource` for uniform ARN-based behavior.

### `api_op_PutAccountPolicy.go`
- **Purpose:** Creates/updates account-level policies across several policy families (data protection, subscription filter, transformer, field index/facet, metric extraction).
- **Important symbols/config:** Required `PolicyDocument`, `PolicyName`, `PolicyType`; optional `Scope`, `SelectionCriteria`; output `types.AccountPolicy`.
- **Dependencies:** Heavy dependency on policy JSON schema semantics and IAM permissions; validation middleware.
- **Integration role:** Central control plane API for account-wide log governance and processing behavior.
- **Risks:** High blast radius, complex overlap/selection rules, permission nuances, eventual consistency.
- **Study notes:** This file is mostly operational contract docs; implementation is standard generated wire plumbing.

### `api_op_PutBearerTokenAuthentication.go`
- **Purpose:** Enables/disables bearer token authentication on a log group.
- **Important symbols/config:** Required `BearerTokenAuthenticationEnabled`, `LogGroupIdentifier`.
- **Dependencies:** Validation middleware enforces required fields.
- **Integration role:** Security configuration toggle at log-group scope.
- **Risks:** Misconfiguration could block/alter access patterns for clients expecting current auth mode.
- **Study notes:** Minimal output; callers should rely on success/error plus follow-up describe/read checks.

### `api_op_PutDataProtectionPolicy.go`
- **Purpose:** Sets log-group-level data masking/auditing policy.
- **Important symbols/config:** Required `LogGroupIdentifier`, `PolicyDocument`; output echoes policy and `LastUpdatedTime`.
- **Dependencies:** Data protection JSON schema and masking semantics; validation middleware.
- **Integration role:** Fine-grained counterpart to account-level data protection in `PutAccountPolicy`.
- **Risks:** Policy mistakes can under-mask sensitive data or break compliance expectations.
- **Study notes:** Account-level + log-group-level policies are cumulative per docs.

### `api_op_PutDeliveryDestination.go`
- **Purpose:** Creates/updates logical delivery destination for v2 delivery pipeline (CWL/S3/Firehose/X-Ray).
- **Important symbols/config:** Required `Name`; optional/conditional `DeliveryDestinationConfiguration`, `DeliveryDestinationType`, `OutputFormat`, `Tags`.
- **Dependencies:** `types.DeliveryDestination*`; validation middleware.
- **Integration role:** One half of source-destination pairing for `CreateDelivery`.
- **Risks:** Updates overwrite existing destination parameters; cross-account setup needs additional policy step.
- **Study notes:** Destination type drives required config combinations.

### `api_op_PutDeliveryDestinationPolicy.go`
- **Purpose:** Attaches IAM policy enabling cross-account delivery into a destination.
- **Important symbols/config:** Required `DeliveryDestinationName`, `DeliveryDestinationPolicy`; output `types.Policy`.
- **Dependencies:** IAM policy JSON correctness; validation middleware.
- **Integration role:** Authorization layer for delivery destination in cross-account flow.
- **Risks:** Incorrect policy blocks ingestion or over-permits external accounts.
- **Study notes:** Docs emphasize required two-statement policy structure.

### `api_op_PutDeliverySource.go`
- **Purpose:** Creates/updates logical delivery source resource.
- **Important symbols/config:** Required `LogType`, `Name`, `ResourceArn`; optional config map and tags; huge enumerated `LogType` domain.
- **Dependencies:** `types.DeliverySource`; validation middleware.
- **Integration role:** Source half of delivery pairing with destination.
- **Risks:** Service-specific `LogType`/`ResourceArn` mismatches; overwrite semantics on updates.
- **Study notes:** Large doc block encodes service compatibility matrix worth externalizing for tooling validation.

### `api_op_PutDestination.go`
- **Purpose:** Creates/updates legacy cross-account subscription destination (Kinesis-based).
- **Important symbols/config:** Required `DestinationName`, `RoleArn`, `TargetArn`; optional tags.
- **Dependencies:** `types.Destination`; requires IAM `PassRole`.
- **Integration role:** Legacy subscription-filter cross-account pipeline endpoint.
- **Risks:** Without subsequent `PutDestinationPolicy`, cross-account senders cannot subscribe.
- **Study notes:** Distinct from newer `PutDeliveryDestination` model; both coexist.

### `api_op_PutDestinationPolicy.go`
- **Purpose:** Sets access policy on an existing destination.
- **Important symbols/config:** Required `AccessPolicy`, `DestinationName`; optional `ForceUpdate` for org-level transitions.
- **Dependencies:** IAM policy document constraints; validation middleware.
- **Integration role:** Authorization control for `PutDestination` consumers.
- **Risks:** `ForceUpdate` misuse can interrupt existing cross-account subscriptions.
- **Study notes:** Policy size capped at 5120 bytes.

### `api_op_PutIndexPolicy.go`
- **Purpose:** Creates/updates log-group-level field index/facet policy.
- **Important symbols/config:** Required `LogGroupIdentifier`, `PolicyDocument`; output `types.IndexPolicy`.
- **Dependencies:** Field-index policy syntax and quotas; validation middleware.
- **Integration role:** Query cost/performance optimization plus faceting at group scope.
- **Risks:** Policy parse/schema errors, case-sensitivity pitfalls, precedence over account-level log-group policies.
- **Study notes:** Supports `Fields` and `FieldsV2` with mutual exclusivity constraints.

### `api_op_PutIntegration.go`
- **Purpose:** Creates a CloudWatch Logs integration (currently OpenSearch-only).
- **Important symbols/config:** Required `IntegrationName`, `IntegrationType`, `ResourceConfig`; output status/name.
- **Dependencies:** `types.ResourceConfig`, integration enums; validation middleware.
- **Integration role:** Entry point for vended dashboards/integration provisioning.
- **Risks:** Create-only semantics; no in-place modify path through this API.
- **Study notes:** Expect async provisioning (`PROVISIONING` status).

### `api_op_PutLogEvents.go`
- **Purpose:** Ingests batches of log events to a log stream.
- **Important symbols/config:** Required `LogEvents`, `LogGroupName`, `LogStreamName`; optional `Entity`; deprecated/ignored `SequenceToken`.
- **Dependencies:** `types.InputLogEvent`, rejection info structs; validation middleware.
- **Integration role:** Core write path for CloudWatch Logs ingestion.
- **Risks:** Strict batch constraints (size/order/time-window); partial rejections; throttling quota now account-level.
- **Study notes:** Sequence token behavior changed materially (parallel writes now valid).

### `api_op_PutLogGroupDeletionProtection.go`
- **Purpose:** Enables/disables deletion protection on a log group.
- **Important symbols/config:** Required bool flag + `LogGroupIdentifier`.
- **Dependencies:** Validation middleware.
- **Integration role:** Safety control to prevent accidental destructive ops.
- **Risks:** Operational friction if enabled without clear break-glass process.
- **Study notes:** Simple toggle API with no rich output.

### `api_op_PutMetricFilter.go`
- **Purpose:** Creates/updates metric filter mapping logs to CloudWatch metrics.
- **Important symbols/config:** Required `FilterName`, `FilterPattern`, `LogGroupName`, `MetricTransformations`; optional transformed-log application and system-field dimensions/criteria.
- **Dependencies:** `types.MetricTransformation`; validation middleware.
- **Integration role:** Log-to-metric pipeline for alerting and dashboards.
- **Risks:** High-cardinality dimensions can cause high cost / auto-disable behavior.
- **Study notes:** Newer fields (`ApplyOnTransformedLogs`, `FieldSelectionCriteria`) tie into transformer/system-field features.

### `api_op_PutQueryDefinition.go`
- **Purpose:** Creates/updates saved Logs Insights query definitions.
- **Important symbols/config:** Required `Name`, `QueryString`; optional `LogGroupNames`, `Parameters`, `QueryDefinitionId`, `QueryLanguage`, `ClientToken`.
- **Dependencies:** `types.QueryParameter`, query language enum; idempotency token middleware auto-fills `ClientToken`.
- **Integration role:** Reusable query catalog for interactive and automated analysis.
- **Risks:** Update is replace-style; omitted fields are cleared.
- **Study notes:** Custom initialize middleware (`idempotencyToken_initializeOpPutQueryDefinition`) is a notable non-boilerplate piece.

### `api_op_PutResourcePolicy.go`
- **Purpose:** Creates/updates service-principal resource policies allowing AWS services to write logs.
- **Important symbols/config:** `PolicyName`, `PolicyDocument`, optional `ResourceArn`, `ExpectedRevisionId`; output includes `RevisionId`.
- **Dependencies:** `types.ResourcePolicy`; no explicit validation middleware call in this file (unlike many peers).
- **Integration role:** Ingress authorization for service-generated logs into account/log group.
- **Risks:** Mis-scoped principals/actions; concurrency conflicts if `ExpectedRevisionId` omitted in contested updates.
- **Study notes:** Enforced scope is AWS service principals, not IAM user/role cross-account access control.

### `api_op_PutRetentionPolicy.go`
- **Purpose:** Sets finite retention days for a log group.
- **Important symbols/config:** Required `LogGroupName`, `RetentionInDays` (enumerated allowed values).
- **Dependencies:** Validation middleware.
- **Integration role:** Data lifecycle/cost/compliance control.
- **Risks:** Deletion lag (typically up to 72h) can affect compliance timing assumptions.
- **Study notes:** Infinite retention managed via separate `DeleteRetentionPolicy`.

### `api_op_PutSubscriptionFilter.go`
- **Purpose:** Creates/updates real-time log subscription delivery from a log group.
- **Important symbols/config:** Required destination/filter/log-group/name; optional `RoleArn`, `Distribution`, transformed-log mode, emitted system fields, field selection criteria.
- **Dependencies:** `types.Distribution`; validation middleware.
- **Integration role:** Streaming egress path to Kinesis/Firehose/Lambda/cross-account logical destinations.
- **Risks:** Regex quotas, max two filters/log group, cross-account policy prerequisites, potential recursion pitfalls.
- **Study notes:** New system-field forwarding/selection features support centralized observability routing.

### `api_op_PutTransformer.go`
- **Purpose:** Creates/updates log-group-level transformer pipeline.
- **Important symbols/config:** Required `LogGroupIdentifier`, `TransformerConfig []types.Processor`.
- **Dependencies:** Processor model in `types`; validation middleware.
- **Integration role:** Pre-query/pre-filter normalization stage at ingestion time.
- **Risks:** Transformation logic errors can alter downstream metric/subscription/query behavior.
- **Study notes:** Log-group transformer overrides applicable account-level transformer.

### `api_op_StartLiveTail.go`
- **Purpose:** Starts streaming Live Tail session returning event stream updates.
- **Important symbols/config:** Required `LogGroupIdentifiers`; optional event filter and stream-name constraints; custom endpoint host-prefix middleware prepends `stream-`; event stream wrapper `StartLiveTailEventStream`.
- **Dependencies:** Smithy event-stream interfaces (`StartLiveTailResponseStreamReader`), sync primitives, event-stream middleware.
- **Integration role:** Near-real-time observability channel distinct from query APIs.
- **Risks:** Client backpressure causes server-side drop of oldest buffered updates; resource leaks if stream not closed.
- **Study notes:** Non-trivial lifecycle methods (`Events`, `Close`, `Err`, `waitStreamClose`) are key for correct consumer code.

### `api_op_StartQuery.go`
- **Purpose:** Starts Logs Insights query over log groups/data sources/time range.
- **Important symbols/config:** Required `StartTime`, `EndTime`, `QueryString`; optional group selectors (`LogGroupName|Names|Identifiers`), `Limit`, `QueryLanguage`.
- **Dependencies:** `types.QueryLanguage`; validation middleware.
- **Integration role:** Entry point for async analytics; pairs with `GetQueryResults`, `StopQuery`.
- **Risks:** Selector mutual-exclusivity rules; concurrency/timeouts may cause operational contention.
- **Study notes:** Supports cross-account observability and SOURCE-driven selection paths.

### `api_op_StopQuery.go`
- **Purpose:** Cancels in-progress query execution.
- **Important symbols/config:** Required `QueryId`; output `Success`.
- **Dependencies:** Validation middleware.
- **Integration role:** Control-plane cancellation for interactive and scheduled query executions.
- **Risks:** Calling on completed query returns non-running error; caller must handle idempotency expectations.
- **Study notes:** Stops execution instance, not scheduled-query definition.

### `api_op_TagLogGroup.go`
- **Purpose:** Legacy log-group-specific tagging API (deprecated).
- **Important symbols/config:** Required `LogGroupName`, `Tags`.
- **Dependencies:** Standard stack + validation.
- **Integration role:** Backward compatibility for old tagging workflows.
- **Risks:** Deprecation and weaker future portability versus generic tagging APIs.
- **Study notes:** Prefer `TagResource`; docs note IAM tag-condition limitations for this domain.

### `api_op_TagResource.go`
- **Purpose:** Generic tagging API for log groups/destinations.
- **Important symbols/config:** Required `ResourceArn`, `Tags`; up to 50 tags/resource per docs.
- **Dependencies:** Standard middleware and validation.
- **Integration role:** Canonical tagging write path across resource types.
- **Risks:** ARN mistakes and unintentional key overwrite semantics.
- **Study notes:** Repeated tags replace value for existing key.

### `api_op_TestMetricFilter.go`
- **Purpose:** Validates metric filter patterns against sample log messages.
- **Important symbols/config:** Required `FilterPattern`, `LogEventMessages`; output `Matches`.
- **Dependencies:** `types.MetricFilterMatchRecord`; validation middleware.
- **Integration role:** Safe pre-deployment testing utility for metric filters.
- **Risks:** Test samples may not represent production variability, causing false confidence.
- **Study notes:** Useful CI candidate for pattern regression checks.

### `api_op_TestTransformer.go`
- **Purpose:** Dry-runs transformer config against sample logs.
- **Important symbols/config:** Required sample logs and `TransformerConfig`; output `TransformedLogs`.
- **Dependencies:** `types.Processor`, `types.TransformedLogRecord`; validation middleware.
- **Integration role:** Verification harness before applying `PutTransformer`/account policies.
- **Risks:** Incomplete test corpus can miss edge-case transforms.
- **Study notes:** Good companion to transformer rollout pipelines.

### `api_op_UntagLogGroup.go`
- **Purpose:** Legacy log-group-specific untag API (deprecated).
- **Important symbols/config:** Required `LogGroupName`, list of tag keys.
- **Dependencies:** Standard stack + validation.
- **Integration role:** Backward-compatible tag cleanup path.
- **Risks:** Deprecation and inconsistency with ARN-based multi-resource tagging model.
- **Study notes:** Prefer `UntagResource` in modern integrations.

