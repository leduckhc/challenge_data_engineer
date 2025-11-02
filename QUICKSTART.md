# Metaflow Azure Storage Scene Processing Pipeline

A robust data pipeline built with Metaflow to monitor Azure Blob Storage for new scene files, download associated CAD and robot trajectory data, generate statistics, and output datasets based on user configuration.

## Features

- **Automated Monitoring**: Scans Azure storage for new `scene_*` files automatically
- **Parallel Processing**: Downloads multiple scenes concurrently using Metaflow's foreach
- **State Management**: Tracks processed scenes using Metaflow artifacts (no external database)
- **Comprehensive Statistics**: Generates file counts, missing data reports, and object type distribution
- **Flexible Output**: Configurable dataset generation (point cloud + trajectories or CAD + trajectories)
- **Idempotent**: Safely re-runs without reprocessing already handled scenes
- **Scheduled Execution**: Supports cron-based scheduling
- **Event-Driven**: Can be triggered via webhook for real-time processing

## Prerequisites

- Python 3.8+

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd challenge_data_engineer
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Manual Execution

Run the pipeline manually:
```bash
python flow.py run
```

## Pipeline Structure

The pipeline consists of 6 main steps:

1. **start**: Initializes Azure client and loads configuration
2. **check_for_new_scenes**: Lists all `scene_*` files and identifies new ones by comparing with previously processed scenes
3. **download_data** (foreach): Downloads scene, CAD, and trajectory files for each new scene in parallel
4. **generate_statistics**: Aggregates statistics from all downloaded scenes
5. **prepare_output_dataset**: Packages files according to the selected dataset type
6. **end**: Updates processed scenes list and logs summary

## Output

The pipeline generates:

- **Downloaded Files**: Stored in `downloaded_data/{scene_id}/`
- **Dataset Manifest**: JSON file at `{output_path}/dataset_manifest.json` containing:
  - Dataset type and creation timestamp
  - List of files included
  - Scene IDs
  - Statistics summary
- **Statistics**: Includes file counts, missing data report, and object type distribution

## Monitoring

Access Metaflow UI:
```bash
python flow.py run --with card
python flow.py card server
```

And then open browser on [http://localhost:8324](http://localhost:8324)

## Development

### Testing

Test locally with a subset of data:
```bash
python flow.py run --max-workers 2
```

### Debugging

Enable verbose logging:
```bash
python flow.py run --log-level DEBUG
```

## License

Apache 2.0
