# Framework Research: DVC, MLflow, Metaflow, Dagster

This document compares data pipeline and ML workflow orchestration frameworks for the RoboTwin scene processing pipeline.

---

## DVC (Data Version Control)

### ✅ Pros

- **Version Control for Data**: Git-like versioning for datasets and models
- **Lightweight**: Minimal overhead, simple to integrate
- **Data Pipeline DSL**: Define pipelines as YAML files
- **Reproducibility**: Track dependencies and reproduce experiments
- **Storage Agnostic**: Works with S3, Azure, GCS, local storage
- **Cost Effective**: No additional infrastructure required
- **Flexible**: Can combine with other tools (DVC + Airflow, DVC + Prefect)

### ❌ Cons

- **Limited Orchestration**: Basic pipeline execution, not a full orchestrator, no Kubernetes plugin
- **No Built-in Scheduling**: Requires external scheduler (cron, Airflow, etc.)
- **No Native Parallelism**: Limited built-in parallel execution
- **Manual State Management**: No built-in artifact/state tracking
- **Limited Monitoring**: Basic logging, no built-in UI for runs
- **Learning Curve**: Requires understanding Git and DVC concepts

### Why Not Chosen

- Insufficient orchestration for complex workflows with joins/splits
- Requires additional tools for scheduling and monitoring
- No native support for distributed execution
- State management requires manual implementation
- Less suitable for production-grade pipelines with complex dependencies

**Use Case**: Better suited for data versioning and simple ML pipelines such as ML training, not complex orchestration.

---

## MLflow

### ✅ Pros

- **Experiment Tracking**: Excellent ML experiment management and logging
- **Model Registry**: Centralized model versioning and staging
- **Model Serving**: Built-in model deployment and serving capabilities
- **Wide Language Support**: Python, R, Java, REST API
- **Open Source**: Active community, well-documented
- **Integrations**: Works with many ML frameworks (TensorFlow, PyTorch, etc.)
- **Artifact Storage**: Tracks models, datasets, and code

### ❌ Cons

- **Not an Orchestrator**: Focused on ML lifecycle, not workflow orchestration
- **Limited Pipeline Support**: Basic pipeline tracking, not full orchestration
- **No Built-in Scheduling**: Requires external schedulers
- **No Native Distributed Execution**: Must integrate with other tools
- **Limited UI for Pipelines**: UI focuses on experiments, not pipeline execution
- **State Management**: No built-in workflow state tracking

### Why Not Chosen

- Primary focus is experiment tracking, not orchestration
- Doesn't handle complex workflow patterns (joins, splits, foreach)
- Requires additional tools for scheduling and distributed execution
- Better suited as a complementary tool for ML tracking, not pipeline orchestration

**Use Case**: Ideal for ML experiment tracking and model management, complement orchestration tools.

---

## Metaflow (Chosen)

### ✅ Pros

- **Python-Native**: Clean Python API, easy to learn
- **Built-in Orchestration**: Handles joins, splits, foreach, conditions natively
- **State Management**: Automatic artifact and state tracking
- **Scalability**: Can scale to Kubernetes (Argo Workflows) or AWS Step Functions
- **Visualization**: Built-in UI for pipeline runs and debugging
- **Reproducibility**: Versioned runs with full traceability
- **Local Development**: Run pipelines locally, deploy to cloud
- **Production Ready**: Battle-tested at Netflix scale
- **No External Scheduler Needed**: Can run scheduled or on-demand
- **Rich Metadata**: Automatic tracking of run history and artifacts
- **License**: Apache-2.0

### ❌ Cons

- **Vendor Considerations**: Originally AWS-focused, now more cloud-agnostic
- **Learning Curve**: Requires understanding Metaflow concepts (flows, steps, artifacts)
- **Infrastructure Setup**: Kubernetes deployment requires Argo Workflows setup
- **Community Size**: Smaller community compared to Airflow
- **Limited Third-party Integrations**: Fewer plugins than Airflow

### Why Chosen

✅ **Native Support for Complex Workflows**
- Built-in joins, splits, foreach patterns match our needs
- Handles parallel downloads and aggregation seamlessly

✅ **Integrated State Management**
- Automatic artifact tracking
- Built-in cache for processed scenes
- No manual state management required

✅ **Production Ready**
- Proven at scale (Netflix)
- Robust error handling and retries
- Comprehensive run history

✅ **Developer Experience**
- Clean Python API
- Local development and testing
- Built-in visualization and debugging
- Easy to learn - has only few concepts

✅ **Cloud Flexibility**
- Works with Azure, AWS, Kubernetes
- Can deploy to multiple environments
- Off-the-shelf terraform scripts

**Use Case**: Ideal for complex data pipelines with joins/splits, parallel processing, and state management.

---

## Dagster

### ✅ Pros

- **Software-Defined Assets**: Modern approach to data pipelines as assets
- **Rich UI**: Comprehensive UI for pipeline visualization and debugging
- **Type System**: Built-in data validation and type checking
- **Observability**: Excellent monitoring and observability features
- **Development Experience**: Great local development and testing tools
- **Data Quality**: Built-in data quality checks and expectations
- **Cloud Native**: Works well with cloud storage and compute
- **Active Development**: Modern framework with active community

### ❌ Cons

- **Steeper Learning Curve**: Requires understanding assets, ops, jobs concepts
- **Newer Framework**: Less battle-tested than Airflow/Metaflow
- **Complexity**: Can be overkill for simple pipelines
- **Documentation**: Growing but not as comprehensive as mature frameworks
- **Deployment**: Requires additional setup for production deployment
- **Community**: Smaller community compared to Airflow

### Why Not Chosen

- Higher learning curve than Metaflow
- Less proven at production scale
- More complex for our use case (scene processing doesn't need asset-based approach)
- Documentation and community resources are less mature
- Better suited for data engineering teams with complex asset dependencies

**Use Case**: Best for data engineering teams building data platforms with complex asset dependencies and data quality requirements.

---

## Comparison Summary

| Framework | Orchestration | ML Tracking | State Management | Scheduling | Distributed | UI |
|-----------|--------------|-------------|-----------------|------------|-------------|-----|
| **DVC** | Basic | Limited | Manual | External | Limited | Basic |
| **MLflow** | Limited | Excellent | Manual | External | Limited | Experiments |
| **Metaflow** | Excellent | Good | Built-in | Built-in | Kubernetes/Cloud | Good |
| **Dagster** | Excellent | Good | Built-in | Built-in | Kubernetes/Cloud | Excellent |

---

## Decision Rationale

### Selected: **Metaflow**

**Key Reasons:**

1. **Native Orchestration**: Built-in support for complex workflow patterns (joins, splits, foreach) without external tools
2. **State Management**: Automatic artifact and state tracking aligns with cache-based scene tracking
3. **Production Ready**: Proven at Netflix scale, robust error handling
4. **Azure Compatible**: Works well with Azure storage and can deploy to Kubernetes (Argo)
5. **Developer Experience**: Clean Python API, local development, built-in visualization
6. **Integrated Solution**: Combines orchestration, state management, and scheduling in one tool

### Complementary Tools

- **MLflow**: Can be integrated for ML experiment tracking and model registry (future enhancement)
- **DVC**: Could be used for data versioning if needed (currently using cache-based approach)

---

## Future Considerations

If requirements evolve, consider:

1. **Dagster**: If moving to asset-based data platform with complex dependencies
2. **MLflow Integration**: For ML experiment tracking and model management
3. **Hybrid Approach**: Metaflow for orchestration + MLflow for ML tracking + DVC for data versioning

---

## References

- [Metaflow Documentation](https://docs.metaflow.org/)
- [MLflow Documentation](https://mlflow.org/docs/latest/index.html)
- [DVC Documentation](https://dvc.org/doc)
- [Dagster Documentation](https://docs.dagster.io/)

