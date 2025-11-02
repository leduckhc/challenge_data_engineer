# ML Pipeline Extension: High-Level System Design

## Overview

This document describes the high-level system design for extending the ML pipeline to automatically create datasets based on model performance thresholds and new data availability, and to generate new robot trajectories using trained AI models.

## Requirements

### Automatic Dataset Creation Triggers

1. **Model Performance Threshold**: Create new datasets when model performance drops below a configured threshold
2. **New Data Detection**: Create new datasets when new object types or scenes are uploaded

### Robot Trajectory Generation

3. **AI-Powered Generation**: Generate new robot trajectories using trained AI models

---

## System Architecture

### High-Level Overview


```
Existing Flow:
start -> check_for_new_scenes -> download_data -> ... -> end

Extended Flow:
start -> check_for_new_scenes -> download_data -> ... -> end
                                    │
                                    v
                        ┌───────────────────────┐
                        │   New Steps Added     │
                        ├───────────────────────┤
                        │                       │
                        │ 1. monitor_performance│
                        │ 2. detect_new_objects │
                        │ 3. build_dataset      │
                        │ 4. generate_trajectory│
                        │                       │
                        └───────────────────────┘
```

---

## Key Design Decisions

- Model Performance Tracking: MLflow for model registry and metrics
- Dataset and Model Versioning: DVC
- Track which model version generated each trajectory
- Generate trajectory: Either trigger trajectory generation on new model versioned in MLflow, or manually by tagging/registering the model in MLflow

---

## Non-functional requirements

- Scalability considerations with multiple parallel flows
- Performance optimization with caching and batch processing
- Monitoring and observability: define key metrics such as re-train trigger frequency, etc
- Security considerations for data+model and periodic backups

