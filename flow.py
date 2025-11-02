from data_loader import AzureDataLoader
from metaflow import FlowSpec, step

from cache import SceneCache
from utils import save_statistics


class SceneProcessingFlow(FlowSpec):
    """
    Metaflow pipeline for processing Azure storage scene data.
    Monitors for new scene files, downloads associated CAD and trajectory data,
    generates statistics, and outputs datasets.
    """

    # @card
    @step
    def start(self):
        """Initialize Azure data loader."""
        self.data_loader = AzureDataLoader()
        self.cache = SceneCache()
        print(f"Initialized Azure data loader")
        self.next(self.check_for_new_scenes)

    @step
    def check_for_new_scenes(self):
        """Check for new or modified scenes using MD5 checksums."""
        scene_ids, scene_hashes = self.data_loader.list_scenes_and_hashes()

        self.cache.update_scene_cache(scene_ids, scene_hashes)
        self.cache.save_scene_cache()
        scene_info_list = self.cache.get_scene_cache()
        print(f"Scene info list: {scene_info_list}")
        self.new_or_modified_scenes = [
            scene_info
            for scene_info in scene_info_list
            if scene_info["state"] in ["new", "modified"]
        ]
        print(f"New or modified scenes: {self.new_or_modified_scenes}")
        self.next(self.should_download_or_exit)

    @step
    def should_download_or_exit(self):
        """Determine if we should download or exit."""
        self.condition = (
            "should_download" if len(self.new_or_modified_scenes) > 0 else "should_end"
        )
        self.next(
            {"should_download": self.should_download, "should_end": self.end},
            condition="condition",
        )

    @step
    def should_download(self):
        """Download the data for the new or modified scenes."""
        self.next(self.download_data, foreach="new_or_modified_scenes")

    @step
    def download_data(self):
        """Download scene file for a specific scene."""
        scene_info = self.input
        scene_id = scene_info["scene_id"]

        pointcloud_data = self.data_loader.load_pointclouds(scene_id)
        cad_data = self.data_loader.load_cad(scene_id)
        trajectory_data = self.data_loader.load_trajectory(scene_id)

        self.scene_data = {
            "scene_id": scene_id,
            "pointcloud_data": pointcloud_data,
            "cad_data": cad_data,
            "trajectory_data": trajectory_data,
        }

        print(f"Completed processing {scene_id}")
        self.next(self.process_data)

    @step
    def process_data(self):
        """Process the data for a specific scene."""
        # TODO: Implement data processing and validation if needed
        self.next(self.aggregate_data)

    @step
    def aggregate_data(self, inputs):
        """Join all downloaded scene data."""
        self.scene_data_list = [input.scene_data for input in inputs]
        self.statistics = None
        self.dataset_manifest = None
        self.next(self.split_processing)

    @step
    def split_processing(self):
        """Split into statistics and dataset preparation."""
        self.cache = SceneCache()
        self.cache.complete_scenes(
            [scene_data["scene_id"] for scene_data in self.scene_data_list]
        )
        self.cache.save_scene_cache()

        self.next(self.generate_statistics, self.prepare_output_dataset)

    @step
    def generate_statistics(self):
        """Aggregate statistics from all downloaded scenes."""
        print("Generating statistics...")

        statistics = {
            "total_scenes_processed": len(self.scene_data_list),
            "total_files_downloaded": 0,
            "total_files_missing": 0,
            "total_files_errored": 0,
            "total_files_processed": 0,
        }

        for scene_data in self.scene_data_list:
            statistics["total_files_downloaded"] += 1
            statistics["total_files_processed"] += 1
            if scene_data["pointcloud_data"] is None:
                statistics["total_files_missing"] += 1
            if scene_data["cad_data"] is None:
                statistics["total_files_missing"] += 1
            if scene_data["trajectory_data"] is None:
                statistics["total_files_missing"] += 1

        save_statistics(statistics)

        self.statistics = statistics
        self.next(self.join_results)

    @step
    def prepare_output_dataset(self):
        """Prepare output dataset based on user selection."""
        # TODO: Implement dataset writer
        pointcloud_data = [
            scene_data["pointcloud_data"] for scene_data in self.scene_data_list
        ]
        cad_data = [scene_data["cad_data"] for scene_data in self.scene_data_list]
        trajectory_data = [
            scene_data["trajectory_data"] for scene_data in self.scene_data_list
        ]
        scene_ids = [scene_data["scene_id"] for scene_data in self.scene_data_list]

        # TODO: Create dataset_writer and write datasets
        # self.dataset_writer.write_pointcloud_and_trajectory_dataset(pointcloud_data, trajectory_data, scene_ids)
        # self.dataset_writer.write_cad_and_trajectory_dataset(cad_data, trajectory_data, scene_ids)

        self.dataset_manifest = "output/manifest.json"

        self.next(self.join_results)

    @step
    def join_results(self, inputs):
        """Join results from statistics and dataset preparation."""
        # Get data from both branches
        self.next(self.end)

    @step
    def end(self):
        """Finalize run and update cache states."""
        pass


if __name__ == "__main__":
    SceneProcessingFlow()
