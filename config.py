import os

# Azure Storage Configuration
AZURE_CONFIG = {
    "connection_string": os.environ.get("AZURE_STORAGE_CONNECTION_STRING", ""),
    "container_name": "your-container-name",
}

# Output Configuration
OUTPUT_CONFIG = {
    "dataset_type": "point_cloud",  # Options: 'point_cloud' or 'cad'
    "output_path": "./output",
}

# Schedule Configuration
SCHEDULE_CONFIG = {
    "enabled": True,
    "cron": "*/15 * * * *",  # Every 15 minutes
}

# Combined configuration
CONFIG = {"azure": AZURE_CONFIG, "output": OUTPUT_CONFIG, "schedule": SCHEDULE_CONFIG}
