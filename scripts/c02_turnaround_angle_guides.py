"""Render geometry-only C02 camera guides with Blender, not character references."""

import sys
from math import cos, radians, sin
from pathlib import Path

import bpy
from mathutils import Vector


def shape(name, center, scale, shade):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    obj.color = (shade, shade, shade, 1)
    for face in obj.data.polygons:
        face.use_smooth = True


def main(directory, full_body=False, only=None):
    directory.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "OBJECT"
    scene.display.shading.background_type = "WORLD"
    scene.world = bpy.data.worlds.new("Neutral gray")
    scene.world.color = (0.2, 0.2, 0.2)
    scene.render.resolution_x = scene.render.resolution_y = 768
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"

    # The mannequin faces -Y; its anatomical left is +X.
    shape("Cranium", (0, 0.06, 2.02), (0.48, 0.40, 0.63), 0.72)
    shape("Jaw", (0, -0.06, 1.70), (0.36, 0.33, 0.36), 0.72)
    shape("Nose", (0, -0.37, 1.97), (0.075, 0.15, 0.14), 0.60)
    shape("Neck", (0, 0.05, 1.31), (0.22, 0.23, 0.33), 0.54)
    shape("Shoulder line", (0, 0.08, 0.96), (0.71, 0.27, 0.25), 0.43)
    for side in (-1, 1):
        shape("Eye marker", (side * 0.19, -0.292, 2.07), (0.074, 0.034, 0.036), 0.24)

    if full_body:
        scene.render.resolution_x, scene.render.resolution_y = 768, 1152
        shape("Torso", (0, 0.08, 0.55), (0.53, 0.29, 0.70), 0.54)
        shape("Pelvis", (0, 0.08, -0.08), (0.44, 0.25, 0.32), 0.57)
        for side in (-1, 1):
            shape("Arm", (side * 0.57, 0.08, 0.37), (0.12, 0.13, 0.57), 0.49)
            shape("Forearm", (side * 0.58, 0.08, -0.26), (0.10, 0.11, 0.37), 0.49)
            shape("Hand", (side * 0.58, 0.08, -0.55), (0.09, 0.10, 0.18), 0.60)
            shape("Thigh", (side * 0.22, 0.08, -0.70), (0.20, 0.22, 0.70), 0.49)
            shape("Shin", (side * 0.22, 0.08, -1.67), (0.14, 0.16, 0.63), 0.47)
            shape("Foot direction marker", (side * 0.22, -0.10, -2.28), (0.14, 0.31, 0.13), 0.38)

    bpy.ops.object.camera_add()
    camera = bpy.context.object
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 5.55 if full_body else 2.45
    scene.camera = camera
    target = Vector((0, 0, 0.15 if full_body else 1.76))
    views = (("L90", 90), ("R90", -90), ("L40", 40), ("R40", -40), ("BACK", 180)) if full_body else (("L90", 90), ("R90", -90), ("L40", 40), ("BACK", 180))
    if only is not None:
        views = tuple(view for view in views if view[0] == only)
        if not views:
            raise ValueError(f"Unknown camera guide: {only}")
    register = "_body" if full_body else ""
    for label, angle in views:
        yaw = radians(angle)
        camera.location = target + Vector((6 * sin(yaw), -6 * cos(yaw), 0))
        camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
        right = camera.rotation_euler.to_matrix() @ Vector((1, 0, 0))
        nose_offset = right.dot(Vector((0, -0.5, 0)))
        assert angle == 180 or (nose_offset < 0 if angle > 0 else nose_offset > 0)
        scene.render.filepath = str(directory / f"C02_angle_guide{register}_{label}.png")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1 :]
    only = next((arg.split("=", 1)[1] for arg in args[1:] if arg.startswith("--view=")), None)
    main(Path(args[0]).resolve(), full_body="--body" in args[1:], only=only)
