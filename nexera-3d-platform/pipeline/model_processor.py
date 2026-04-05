import trimesh, numpy as np, os

def process_model(input_path: str, job_id: str) -> str:
    """
    1. Load any format (GLB, OBJ, FBX, STL)
    2. Auto-scale to unit bounding box (fits in ±1 unit)
    3. Centre at origin
    4. Apply a default PBR material if none exists
    5. Export as GLB ready for Three.js / Babylon.js
    """
    scene = trimesh.load(input_path, force='scene')

    # If it loaded as a single mesh, wrap in a scene
    if isinstance(scene, trimesh.Trimesh):
        scene = trimesh.scene.scene.Scene(geometry={'mesh': scene})

    meshes = list(scene.geometry.values())
    if not meshes:
        raise ValueError("No geometry found in model")

    # Combine for bounds calculation
    combined = trimesh.util.concatenate(meshes)

    # --- Centre at origin ---
    centroid = combined.bounding_box.centroid
    for mesh in meshes:
        mesh.apply_translation(-centroid)

    # --- Scale to fit within ±1 unit cube ---
    extents = combined.bounding_box.extents
    max_extent = max(extents)
    if max_extent > 0:
        scale = 2.0 / max_extent
        for mesh in meshes:
            mesh.apply_scale(scale)

    # --- Apply default material if mesh has no visual ---
    for mesh in meshes:
        if not hasattr(mesh.visual, 'material') or mesh.visual.material is None:
            mesh.visual = trimesh.visual.ColorVisuals(
                mesh=mesh,
                vertex_colors=[180, 180, 190, 255]  # neutral grey
            )

    # --- Export as GLB ---
    out_path = f"models/{job_id}.glb"
    os.makedirs("models", exist_ok=True)
    scene.export(out_path)
    return out_path