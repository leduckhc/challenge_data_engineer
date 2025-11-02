import config


class AzureDataLoader:
    """
    Data loader for Azure storage.

    This is only a mock implementation for the data loader.
    In reality, it should load the data from the Azure storage and do data processing and validation.

    Attributes:
        config: Configuration for the data loader.

    Methods:
        load_pointclouds: Load the pointclouds for a given scene.
        load_cad: Load the CAD for a given scene.
        load_trajectory: Load the trajectory for a given scene.
        list_scenes_and_hashes: List the scenes and their hashes.
    """

    def __init__(self):
        self.config = config.CONFIG

    def load_pointclouds(self, scene_id):
        if scene_id == "scene_1":
            return ["pointcloud_1.ply", "pointcloud_2.ply"]
        elif scene_id == "scene_2":
            return ["pointcloud_3.ply", "pointcloud_4.ply"]
        else:
            return []

    def load_cad(self, scene_id):
        if scene_id == "scene_1":
            return ["cad_1.stl"]
        elif scene_id == "scene_2":
            return ["cad_3.stl"]
        else:
            return []

    def load_trajectory(self, scene_id):
        if scene_id == "scene_1":
            return ["trajectory_1.txt"]
        elif scene_id == "scene_2":
            return ["trajectory_2.txt"]
        else:
            return []

    def list_scenes_and_hashes(self):
        return (["scene_1", "scene_2"], ["hash_1", "hash_2"])
