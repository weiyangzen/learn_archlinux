# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/cloudwatchlogs/api_op_AssociateSourceToS3TableIntegration.go

Source group: `group-033004-49242b89a897`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/cloudwatchlogs/CHANGELOG.md`
- **Purpose**: Release history for the generated CloudWatch Logs Go v2 SDK module.
- **Important symbols/config**: Version stream from `v1.3.0` to `v1.74.0`; repeated notes on feature additions, bug fixes, Go minimum-version bumps, and `smithy-go` upgrades.
- **Dependencies**: Frequent dependency rollups to latest SDK modules and `smithy-go` (notably 1.22.x → 1.25.x).
- **Integration role**: Primary source for behavior drift (new APIs/fields like scheduled queries, lookup tables, delivery APIs, anomaly tooling, auth/interceptors/metrics).
- **Risks / study notes**:  
  - Vendored client behavior can differ significantly across minor versions due to generated middleware/runtime changes.  
  - Watch minimum Go version bumps (`1.19`→`1.20`→`1.21`→`1.22`→`1.23`→`1.24`) for build compatibility.  
  - “No change notes available” releases still may carry generated/runtime deltas.

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/cloudwatchlogs/LICENSE.txt`
- **Purpose**: Apache License 2.0 text for this vendored SDK module.
- **Important symbols/config**: Redistribution conditions (license copy, notices, modified file notices), patent grant/termination clause, disclaimer/limitation of liability.
- **Dependencies**: Legal dependency for compliant redistribution of vendor code.
- **Integration role**: Governs how this vendored package can be shipped/modified in the repository.
- **Risks / study notes**: Ensure NOTICE/attribution handling is preserved if redistributing modified vendor artifacts.

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/service/cloudwatchlogs/api_client.go`
- **Purpose**: Core generated service client runtime for CloudWatch Logs operations.
- **Important symbols/config**:
  - Constants: `ServiceID`, `ServiceAPIVersion`.
  - Construction: `New`, `NewFromConfig`, `Options()`.
  - Invocation pipeline: `invokeOperation` builds stack, applies API options, tracing, metrics, retries, endpoint/auth/signing middleware.
  - Retry/defaults: `resolveRetryer`, `finalizeRetryMaxAttempts`, defaults mode resolution, dualstack/FIPS/base endpoint handling.
  - Observability: operation histograms, tracing spans, request/response logging, user-agent feature tags.
  - Auth/signing: SigV4 (`HTTPSignerV4`), auth scheme resolver, credential-source UA tagging.
  - Interceptors: opt-in middleware only when configured.
- **Dependencies**: `aws-sdk-go-v2/aws`, `defaults`, `retry`, `v4`, smithy middleware/http/tracing/metrics, internal auth/configsource packages.
- **Integration role**: Shared substrate all `api_op_*` files rely on via `c.invokeOperation` + stack assembly helpers.
- **Risks / study notes**:
  - Heavy middleware stack ordering assumptions (`ResolveAuthScheme`/`Signing` anchors).  
  - `DisableHTTPS` can downgrade scheme if configured; security-sensitive.  
  - Metrics/tracing intentionally optimized to avoid allocation overhead when NOP providers are used.

### `.../api_op_AssociateKmsKey.go`
- **Purpose**: API wrapper to associate a KMS key with a log group or query-result resource.
- **Important symbols/config**: `AssociateKmsKeyInput` requires `KmsKeyId`; mutually exclusive `LogGroupName` vs `ResourceIdentifier`.
- **Dependencies**: Generic operation stack + validation middleware `addOpAssociateKmsKeyValidationMiddleware`.
- **Integration role**: Bridges encryption configuration at log-ingest or query-result storage level.
- **Risks / study notes**: Incorrect target selection or bad KMS state can break decryptability; docs warn deleted/disabled keys make historical data unusable.

### `.../api_op_AssociateSourceToS3TableIntegration.go`
- **Purpose**: Associates a data source to an S3 Table Integration (Iceberg-query path).
- **Important symbols/config**: Required `DataSource *types.DataSource`, `IntegrationArn`; returns association `Identifier`.
- **Dependencies**: `types.DataSource`, shared middleware chain.
- **Integration role**: Connects CloudWatch logs source metadata to analytics integrations (Athena/Redshift/Spark ecosystem).
- **Risks / study notes**: Association object lifecycle is separate from integration/source lifecycle; manage teardown order.

### `.../api_op_CancelExportTask.go`
- **Purpose**: Cancels export task (only pending/running).
- **Important symbols/config**: Required `TaskId`.
- **Dependencies**: Standard operation pipeline + validation middleware.
- **Integration role**: Operational control for asynchronous export workflow.
- **Risks / study notes**: Caller must track task state externally (`DescribeExportTasks`) to avoid expected state errors.

### `.../api_op_CancelImportTask.go`
- **Purpose**: Cancels active import task from CloudTrail Lake.
- **Important symbols/config**: Required `ImportId`; output includes `ImportStatus`, timestamps, and `ImportStatistics`.
- **Dependencies**: `types.ImportStatistics`, `types.ImportStatus`.
- **Integration role**: Control-plane stop action for managed import jobs.
- **Risks / study notes**: Cancellation is stateful/async; consumers should treat output status as authoritative checkpoint.

### `.../api_op_CreateDelivery.go`
- **Purpose**: Creates delivery binding between logical source and destination.
- **Important symbols/config**: Required `DeliveryDestinationArn`, `DeliverySourceName`; optional `FieldDelimiter`, `RecordFields`, `S3DeliveryConfiguration`, `Tags`.
- **Dependencies**: `types.Delivery`, `types.S3DeliveryConfiguration`.
- **Integration role**: Core part of new delivery-source/destination architecture.
- **Risks / study notes**: Cross-account requires separate destination policy; config mistakes can silently affect downstream log format/schema expectations.

### `.../api_op_CreateExportTask.go`
- **Purpose**: Starts async export from log group to S3.
- **Important symbols/config**: Required `Destination`, `From`, `To`, `LogGroupName`; optional stream prefix/task naming.
- **Dependencies**: Standard stack + validation.
- **Integration role**: One-off archival/export mechanism.
- **Risks / study notes**: Account-level single active export constraint; time range and S3 region/permissions are frequent failure points.

### `.../api_op_CreateImportTask.go`
- **Purpose**: Starts managed import into CloudWatch Logs from supported source (CloudTrail Event Data Store).
- **Important symbols/config**: Required `ImportRoleArn`, `ImportSourceArn`; optional `ImportFilter`.
- **Dependencies**: `types.ImportFilter`; standard middleware/validation.
- **Integration role**: Onboarding historical audit/security data into logs.
- **Risks / study notes**: Strong IAM and KMS prerequisites; service quotas (max active imports) and source retention boundaries apply.

### `.../api_op_CreateLogAnomalyDetector.go`
- **Purpose**: Creates ML-based anomaly detector over log group(s).
- **Important symbols/config**: Required `LogGroupArnList`; optional visibility window, evaluation frequency, filter pattern, KMS key, tags.
- **Dependencies**: `types.EvaluationFrequency`.
- **Integration role**: Adds anomaly detection as managed analytic layer.
- **Risks / study notes**: Baseline behavior and visibility settings impact alert quality; KMS permissions gate anomaly data access.

### `.../api_op_CreateLogGroup.go`
- **Purpose**: Creates CloudWatch log group.
- **Important symbols/config**: Required `LogGroupName`; optional `DeletionProtectionEnabled`, `KmsKeyId`, `LogGroupClass`, `Tags`.
- **Dependencies**: `types.LogGroupClass`.
- **Integration role**: Fundamental resource provisioning call for logging pipelines.
- **Risks / study notes**: `LogGroupClass` immutable after creation; KMS/asymmetric key misuse and name constraints are common pitfalls.

### `.../api_op_CreateLogStream.go`
- **Purpose**: Creates log stream inside a log group.
- **Important symbols/config**: Required `LogGroupName`, `LogStreamName`.
- **Dependencies**: Standard stack/validation.
- **Integration role**: Stream-level partition primitive for ingestion paths.
- **Risks / study notes**: 50 TPS create throttling and naming restrictions (`:`/`*` disallowed).

### `.../api_op_CreateLookupTable.go`
- **Purpose**: Creates lookup table from CSV for query enrichment.
- **Important symbols/config**: Required `LookupTableName`, `TableBody`; optional `Description`, `KmsKeyId`, `Tags`; output includes `LookupTableArn`, `CreatedAt`.
- **Dependencies**: Standard pipeline.
- **Integration role**: Enables reference-data joins in Logs Insights workflows.
- **Risks / study notes**: CSV constraints (UTF-8, header row, ≤10MB) likely validated server-side; deletion later breaks dependent queries.

### `.../api_op_CreateScheduledQuery.go`
- **Purpose**: Creates recurring Logs Insights scheduled query.
- **Important symbols/config**: Required execution role, name, language, query string, schedule; optional destination config, group identifiers, state, timezone, offsets/times.
- **Dependencies**: `types.QueryLanguage`, `types.DestinationConfiguration`, `types.ScheduledQueryState`.
- **Integration role**: Automates periodic query execution and delivery.
- **Risks / study notes**: IAM role scope and schedule/timezone correctness are critical; high-frequency schedules can increase cost.

### `.../api_op_DeleteAccountPolicy.go`
- **Purpose**: Deletes account-level Logs policy by name/type.
- **Important symbols/config**: Required `PolicyName`, `PolicyType`.
- **Dependencies**: `types.PolicyType`.
- **Integration role**: Removes account-wide enforcement (data protection/subscription/transformer/index variants).
- **Risks / study notes**: Policy-type-specific permission requirements; deleting index/facet policy affects exploration while residual indexed data can persist temporarily.

### `.../api_op_DeleteDataProtectionPolicy.go`
- **Purpose**: Removes data protection policy from a log group.
- **Important symbols/config**: Required `LogGroupIdentifier` (name or ARN context).
- **Dependencies**: Standard stack + operation validation.
- **Integration role**: Disables masking/data-protection behavior at group scope.
- **Risks / study notes**: Security posture regression if removed unintentionally.

### `.../api_op_DeleteDelivery.go`
- **Purpose**: Deletes source-destination delivery binding only.
- **Important symbols/config**: Required delivery `Id`.
- **Dependencies**: Standard pipeline.
- **Integration role**: Unwires log routing while preserving source/destination objects.
- **Risks / study notes**: Easy to assume full cleanup; actual source/destination resources remain.

### `.../api_op_DeleteDeliveryDestination.go`
- **Purpose**: Deletes a delivery destination object.
- **Important symbols/config**: Required destination `Name`.
- **Dependencies**: Standard middleware chain.
- **Integration role**: Removes destination endpoint from delivery system.
- **Risks / study notes**: Fails if active deliveries still reference it; must detach first.

### `.../api_op_DeleteDeliveryDestinationPolicy.go`
- **Purpose**: Deletes policy attached to a delivery destination.
- **Important symbols/config**: Required `DeliveryDestinationName`.
- **Dependencies**: Standard stack.
- **Integration role**: Revokes delivery authorization configuration, important in cross-account setups.
- **Risks / study notes**: Can break active/future cross-account delivery immediately.

### `.../api_op_DeleteDeliverySource.go`
- **Purpose**: Deletes delivery source object.
- **Important symbols/config**: Required source `Name`.
- **Dependencies**: Standard chain.
- **Integration role**: Removes logical producer endpoint from delivery model.
- **Risks / study notes**: Blocked while deliveries reference source; destroy-order dependency.

### `.../api_op_DeleteDestination.go`
- **Purpose**: Deletes legacy subscription destination object (not underlying physical resource).
- **Important symbols/config**: Required `DestinationName`.
- **Dependencies**: Standard stack.
- **Integration role**: Subscription filter publishing endpoint lifecycle control.
- **Risks / study notes**: Downstream subscriptions eventually disabled; physical target resource remains and may incur cost.

### `.../api_op_DeleteIndexPolicy.go`
- **Purpose**: Deletes log-group-level field index policy.
- **Important symbols/config**: Required `LogGroupIdentifier`.
- **Dependencies**: Standard middleware + validator.
- **Integration role**: Controls query-acceleration/index behavior at group scope.
- **Risks / study notes**: Past indexed benefits/facets can linger up to ~30 days; account-level policy may resume for new events.

### `.../api_op_DeleteIntegration.go`
- **Purpose**: Deletes CloudWatch Logs ↔ OpenSearch integration.
- **Important symbols/config**: Required `IntegrationName`; optional `Force` for deleting when dashboards exist.
- **Dependencies**: Standard stack.
- **Integration role**: Teardown of integrated analytics/dashboard pipeline.
- **Risks / study notes**: `Force=true` explicitly destructive for vended dashboards/data accessibility.

### `.../api_op_DeleteLogAnomalyDetector.go`
- **Purpose**: Deletes anomaly detector.
- **Important symbols/config**: Required `AnomalyDetectorArn`.
- **Dependencies**: Standard pipeline.
- **Integration role**: Stops managed anomaly scanning for targeted log group(s).
- **Risks / study notes**: Removes detection coverage; consumers need alternate monitoring.

### `.../api_op_DeleteLogGroup.go`
- **Purpose**: Deletes log group and archived events permanently.
- **Important symbols/config**: Required `LogGroupName`.
- **Dependencies**: Standard stack.
- **Integration role**: High-impact cleanup primitive for logging resources.
- **Risks / study notes**: Hard data-loss operation; conflicts with deletion protection expectations should be checked externally.

### `.../api_op_DeleteLogStream.go`
- **Purpose**: Deletes log stream and archived events.
- **Important symbols/config**: Required `LogGroupName`, `LogStreamName`.
- **Dependencies**: Standard chain.
- **Integration role**: Stream-level cleanup within a group.
- **Risks / study notes**: Permanent event loss for that stream.

### `.../api_op_DeleteLookupTable.go`
- **Purpose**: Permanently deletes lookup table.
- **Important symbols/config**: Required `LookupTableArn`.
- **Dependencies**: Standard middleware + validation.
- **Integration role**: Removes enrichment dataset used in insights queries.
- **Risks / study notes**: Breaks queries/dashboards referencing table immediately.

### `.../api_op_DeleteMetricFilter.go`
- **Purpose**: Deletes metric filter from log group.
- **Important symbols/config**: Required `FilterName`, `LogGroupName`.
- **Dependencies**: Standard stack.
- **Integration role**: Stops transformation of matching logs into CloudWatch metrics.
- **Risks / study notes**: Silent monitoring regression if alarms depend on produced metrics.

### `.../api_op_DeleteQueryDefinition.go`
- **Purpose**: Deletes saved Logs Insights query definition.
- **Important symbols/config**: Required `QueryDefinitionId`; output `Success bool`.
- **Dependencies**: Standard chain + validation.
- **Integration role**: Query catalog management.
- **Risks / study notes**: One-definition-per-call delete; permission `logs:DeleteQueryDefinition` required.

### `.../api_op_DeleteResourcePolicy.go`
- **Purpose**: Deletes resource policy granting `PutLogEvents`-style access.
- **Important symbols/config**: `PolicyName` (comment says required), optional `ExpectedRevisionId` for concurrency control, `ResourceArn` for resource-scoped delete.
- **Dependencies**: Standard chain (notably no explicit generated validator in this file).
- **Integration role**: Cross-principal ingestion authorization lifecycle.
- **Risks / study notes**: Missing/incorrect revision handling can race with concurrent policy updates.

### `.../api_op_DeleteRetentionPolicy.go`
- **Purpose**: Deletes retention policy from log group (events no longer auto-expire).
- **Important symbols/config**: Required `LogGroupName`.
- **Dependencies**: Standard pipeline.
- **Integration role**: Retention/lifecycle governance.
- **Risks / study notes**: Storage growth/cost risk when retention removal is accidental.

### `.../api_op_DeleteScheduledQuery.go`
- **Purpose**: Deletes scheduled query and future executions/actions.
- **Important symbols/config**: Required `Identifier` (ARN or name).
- **Dependencies**: Standard chain.
- **Integration role**: Stops automated query jobs.
- **Risks / study notes**: Can remove operational checks and downstream actioning unexpectedly.

### `.../api_op_DeleteSubscriptionFilter.go`
- **Purpose**: Deletes subscription filter from log group.
- **Important symbols/config**: Required `FilterName`, `LogGroupName`.
- **Dependencies**: Standard stack.
- **Integration role**: Ends real-time log forwarding for that filter.
- **Risks / study notes**: Pipeline interruption risk to downstream consumers (Lambda/Kinesis/Firehose/etc).

### `.../api_op_DeleteTransformer.go`
- **Purpose**: Deletes log transformer at log-group scope.
- **Important symbols/config**: Required `LogGroupIdentifier`.
- **Dependencies**: Standard middleware + validation.
- **Integration role**: Disables transformation step; may fall back to account-level transformer.
- **Risks / study notes**: Downstream metric/subscription filters relying on transformed shape may break; explicit post-delete adjustment needed.

### `.../api_op_DescribeAccountPolicies.go`
- **Purpose**: Lists account-level policies, filtered by type/name/account/pagination.
- **Important symbols/config**: Required `PolicyType`; outputs `[]types.AccountPolicy` and `NextToken`.
- **Dependencies**: `types.PolicyType`, `types.AccountPolicy`, shared stack.
- **Integration role**: Discovery/audit endpoint for account-wide governance config.
- **Risks / study notes**: Permission requirements vary by policy type; cross-account observability query path via `AccountIdentifiers`.

### `.../api_op_DescribeConfigurationTemplates.go`
- **Purpose**: Lists valid/default config templates for delivery source/destination/delivery setup.
- **Important symbols/config**:
  - Input filters: destination types, log types, resource types, service, `Limit`, `NextToken`.
  - Output: `[]types.ConfigurationTemplate`, `NextToken`.
  - Includes generated paginator: `DescribeConfigurationTemplatesPaginator` with `StopOnDuplicateToken`.
- **Dependencies**: `types.DeliveryDestinationType`, `types.ConfigurationTemplate`, paginator uses API client interface + `addIsPaginatorUserAgent`.
- **Integration role**: Schema/discovery helper for safely constructing delivery configurations.
- **Risks / study notes**: Consumers should use paginator to avoid token handling bugs; duplicate-token stop guard helps prevent infinite loops.

