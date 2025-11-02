import json
from pathlib import Path


class SceneCache:
    def __init__(self):
        self._cache_file = Path(".scene_cache.json")
        self._cache = self._load_scene_cache()

    def get_scene_cache(self) -> list[dict]:
        return list(self._cache.values())

    def update_scene_cache(self, scene_ids: list[str], scene_hashes: list[str]):
        for scene_id, scene_hash in zip(scene_ids, scene_hashes):
            if scene_id in self._cache:
                # Modified scene
                if self._cache[scene_id]["scene_hash"] != scene_hash:
                    self._cache[scene_id]["scene_hash"] = scene_hash
                    self._cache[scene_id]["state"] = "modified"
                else:
                    self._cache[scene_id]["state"] = "processed"
            else:
                # New scene
                self._cache[scene_id] = {
                    "scene_id": scene_id,
                    "scene_hash": scene_hash,
                    "state": "new",
                }

    def complete_scenes(self, scene_ids: list[str]):
        for scene_id in scene_ids:
            if scene_id in self._cache:
                self._cache[scene_id]["state"] = "processed"

    def save_scene_cache(self) -> None:
        with open(self._cache_file, "w") as f:
            json.dump(self._cache, f, indent=2)

    def _load_scene_cache(self) -> dict:
        if self._cache_file.exists():
            with open(self._cache_file, "r") as f:
                return json.load(f)
        return {}
