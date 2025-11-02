# Scene Processing Pipeline Architecture

### [!!! SOLUTION TO THE BONUS DESIGN PART ML PIPELINE EXTENSION IS HERE !!!](BONUS_DESIGN.md)

## Overview

This document describes the high-level system architecture for the RoboTwin scene processing pipeline. The pipeline monitors Azure Blob Storage for new or modified scene files and processes them through a Metaflow-based data pipeline.

## System Architecture

### Option 1: Pull-Based (Current Implementation)

```
┌─────────────┐  push   ┌──────────────┐  pull   ┌──────────────────┐  uses   ┌───────┐
│user/client  │-------->│   storage    │<--------│ data processing  │-------->│ cache │
└─────────────┘         └──────────────┘         └──────────────────┘         └───────┘
                                                            |
                                                            | writes
                                                            v
                                                      ┌──────────────┐
                                                      │feature store │
                                                      └──────────────┘
```

#### Data Flow

1. **Ingestion**: Client pushes scene data into Azure Blob Storage
2. **Detection**: Metaflow (data processing) periodically pulls from storage, checking MD5 hashes against cache to identify only new or modified scenes
3. **Processing**: Data pipeline processes scenes through multiple stages:
   - Download scene files, CAD models, and trajectory data
   - Generate statistics
   - Prepare output datasets
4. **Output**: Results are written to feature store for ML training/inference pipelines

#### Component Options

**Data Processing Component**

- CI runners (GitLab CI, GitHub Actions) running scheduled Metaflow
- VM running Metaflow locally
- VM + Kubernetes orchestrated by Metaflow (requires Argo Workflows)

**Cache Storage**

- Azure Cache for Redis
- Self-managed Redis/Cache
- Cache key: `scene_id` (can be extended for granular version control per algorithm)

**Feature Store**

- Any storage accessible by ML training/inference pipelines
- Example: Azure Blob Storage, S3, Hive Metastore, Feast

**Source Storage**

- Azure Blob Storage
- IP-protected with strict access controls
- Periodic backups

#### ✅ Pros

- Easy to set up and maintain
- Reprocess historical data on demand
- Add new data-processing algorithms without disrupting existing flows
- Scale via Kubernetes
- Improved debugging with Metaflow UI and lineage
- Visualization of runs and results
- State managed via artifacts
- Batch processing suitable for large workloads

#### ❌ Cons

- No immediate processing on new data (polling latency)
- Resource usage during idle polling
- Potential delays between data arrival and processing

---

### Option 2: Event-Driven (Future Implementation)

```
┌──────────────┐  trigger with    ┌──────────────────┐
│   storage    │  Event Grid      │ data processing  │
└──────────────┘----------------->└──────────────────┘
```

**Concept**: Azure Event Grid triggers processing when new scenes arrive, enabling near real-time execution.

**Note**: Not currently implemented.

#### ✅ Pros

- Near real-time execution as data arrives
- Efficient resource utilization (no idle polling)
- Immediate notification of new data
- Better SLA for processing latency

#### ❌ Cons

- Requires Event Grid (Azure-specific)
- Cloud lock-in
- Harder to reprocess historic data (must simulate events)
- Needs careful scaling and cost control
- Debugging distributed triggers is harder

---

## Key Architectural Decisions

### Change Detection Strategy

- Use MD5 hashes provided by Azure Blob Storage
- Cache maps `scene_id` to `scene_hash` and `state`
- States: `new`, `modified`, `processed`
- Skip scenes with unchanged hashes

### State Management

- Tracking via Metaflow artifacts and external cache
- Idempotent: safe to rerun
- Horizontal reprocessing: parallel downloads and stats
- Optional join-split patterns

### Security Considerations

**Source Storage (IP Protection)**

- Principle of least privilege: processing has read-only access
- Network isolation and private endpoints
- Periodic backups with retention
- Audit logging and compliance checks

**Data Processing Environment**

- Isolated compute (VNet, private endpoints)
- Managed identities for auth
- Secrets managed in Azure Key Vault or similar

### Scalability

- Parallel downloads with Metaflow `foreach`
- Horizontal scaling via Kubernetes when needed
- Stateless steps for easier distribution
- Checkpointing to avoid full recomputation

### Data and Model Versioning

Two approaches are considered for data and model versioning:

**Option 1: Metaflow Artifacts (Current Implementation)**

- **Data Versioning**: Rely on Metaflow's built-in artifact tracking
- Automatic versioning of all pipeline artifacts
- Full traceability through Metaflow's run history
- Simpler setup with no additional tools required
- Integrated with pipeline execution

**Option 2: Hybrid Approach (Preferred for ML Workflows)**

As outlined in [RESEARCH.md](RESEARCH.md), the preferred approach combines multiple tools:

- **Metaflow**: Orchestration and pipeline execution
- **MLflow**: ML experiment tracking and model registry
- **DVC**: Data versioning for datasets and large files

**Benefits of Hybrid Approach:**

✅ **Separation of Concerns**: Each tool specializes in its domain  
✅ **ML Lifecycle Management**: MLflow provides comprehensive ML tracking  
✅ **Data Versioning**: DVC offers Git-like versioning for datasets  
✅ **Pipeline Orchestration**: Metaflow handles complex workflow patterns  
✅ **Best of All Worlds**: Leverage strengths of each framework  

**Use Cases:**

- **Metaflow Artifacts**: Suitable for pipeline intermediates and simple versioning needs
- **Hybrid Approach**: Recommended for ML workflows requiring model registry, experiment tracking, and dataset versioning

---

## Operational Considerations

### Monitoring

- Metaflow UI for run visibility
- Statistics JSON for metrics
- CloudWatch/App Insights integration
- Cache hit/miss rates

### Maintenance

- Periodic cache validation
- Azure storage health checks
- Dependencies and security updates
- Capacity planning from usage trends

---

## References

- [RESEARCH.md](RESEARCH.md) - Framework comparison: DVC, MLflow, Metaflow, Dagster
- [QUICKSTART.md](QUICKSTART.md) - Quick start guide and setup instructions
- [FLOW_DAG.md](FLOW_DAG.md) - Detailed pipeline DAG diagram and flow structure
- [BONUS_DESIGN.md](BONUS_DESIGN.md) - Solution to the bonus part

---

## Screenshots

![Metaflow UI](assets/image.png)
