import requests, time, os

MESHY_API_KEY = os.getenv("MESHY_API_KEY")

def generate_3d_model(description: str) -> str:
    """
    Calls Meshy.ai text-to-3D API.
    Returns path to downloaded raw model file (.glb).
    Falls back to a simple primitive if API is unavailable.
    """
    if not MESHY_API_KEY:
        return _generate_primitive_fallback(description)

    headers = {"Authorization": f"Bearer {MESHY_API_KEY}"}

    # Step 1: Create task
    resp = requests.post(
        "https://api.meshy.ai/v2/text-to-3d",
        headers=headers,
        json={
            "mode": "preview",
            "prompt": description,
            "art_style": "realistic",
            "negative_prompt": "low quality, noisy, blurry"
        }
    )
    resp.raise_for_status()
    task_id = resp.json()["result"]

    # Step 2: Poll until done (max 3 minutes)
    for _ in range(36):
        time.sleep(5)
        status_resp = requests.get(
            f"https://api.meshy.ai/v2/text-to-3d/{task_id}",
            headers=headers
        )
        data = status_resp.json()
        if data["status"] == "SUCCEEDED":
            glb_url = data["model_urls"]["glb"]
            return _download_model(glb_url, task_id)
        if data["status"] == "FAILED":
            raise RuntimeError(f"Meshy generation failed: {data.get('message')}")

    raise TimeoutError("3D model generation timed out")


def _download_model(url: str, task_id: str) -> str:
    os.makedirs("uploads", exist_ok=True)
    path = f"uploads/{task_id}_raw.glb"
    r = requests.get(url)
    with open(path, "wb") as f:
        f.write(r.content)
    return path


def _generate_primitive_fallback(description: str) -> str:
    """
    Creates a simple GLB primitive (sphere/box) when no API key is set.
    Useful for development without spending API credits.
    """
    import trimesh
    desc_lower = description.lower()
    if any(w in desc_lower for w in ["ball", "sphere", "round", "helmet", "hat"]):
        mesh = trimesh.creation.icosphere(radius=1.0)
    elif any(w in desc_lower for w in ["box", "cube", "crate", "block"]):
        mesh = trimesh.creation.box(extents=[2, 2, 2])
    else:
        mesh = trimesh.creation.cylinder(radius=0.8, height=1.5)

    path = "uploads/fallback_primitive.glb"
    mesh.export(path)
    return path