# Talos DevOps AI Agent

A feature-complete, standalone DevOps automation agent secured by [Talos Protocol](https://talosprotocol.com).

## Features
- **Mission Control**: Real-time dashboard for agent activities.
- **Secure Execution**: Capability-based tool execution (AWS, K8s, Terraform).
- **Audit**: Immutable usage logs.
- **Tools**: MCP-compatible tool integration.

## References
1. [Talos Wiki](https://github.com/talosprotocol/talos/wiki)

## License

Licensed under the Apache License 2.0. See [LICENSE](LICENSE).

Licensed under the Apache License 2.0. See [LICENSE](LICENSE).

Licensed under the Apache License 2.0. See [LICENSE](LICENSE).

### Measurement freshness and demo jobs

The status and integrity endpoints return a nullable `integrity_score`, UTC `measured_at` and a `measurement_state` of `current`, `stale` or `unavailable`. A score is stale after 60 seconds without a new scored batch. Consumers must distinguish a missing value from numeric zero. Model readiness describes training progress independently.

The demo trigger and synthetic log feed are disabled by default (HTTP 503). Set `TALOS_AIOPS_DEMO=1` only for a demonstration. The example request `POST /v1/trigger` with `{"action":"plan_deploy_verify"}` produces a record with `"simulated": true`. It never deploys a workload. No live execution backend is advertised.
