"""Read-only experiments on the closed scene. Run with the command in the experiment log."""

import math

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree


def world_mesh(obj):
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    try:
        points = [evaluated.matrix_world @ vertex.co for vertex in mesh.vertices]
        faces = [tuple(face.vertices) for face in mesh.polygons]
        return points, faces
    finally:
        evaluated.to_mesh_clear()


def storage_solids():
    solids = []
    for obj in bpy.context.scene.objects:
        if obj.name.startswith("Latch_Closed_") or obj.name in (
            "Pod_Closed_lower_shell", "Pod_Closed_latch_dust_cover"
        ):
            points, faces = world_mesh(obj)
            bounds = np.array(points)
            solids.append((bounds.min(axis=0), bounds.max(axis=0), BVHTree.FromPolygons(points, faces)))
    return solids


def solid_intervals(solids, x, y, floor, ceiling):
    intervals = []
    for low, high, tree in solids:
        if not (low[0] <= x <= high[0] and low[1] <= y <= high[1]):
            continue
        z = 0.0
        hits = []
        while True:
            point, *_ = tree.ray_cast((x, y, z), (0, 0, 1))
            if point is None:
                break
            hits.append(point.z)
            z = point.z + 0.0001
        for bottom, top in zip(hits[::2], hits[1::2]):
            start, end = max(floor, bottom), min(ceiling, top)
            if start < end:
                intervals.append((start, end))
    return sorted(intervals)


def sample_cavity(solids, step):
    length, width, radius = 65.6, 40.6, 6.0
    floor, ceiling = 12.2, 28.5
    full_cells = [int(d / step) for d in (length, width, ceiling - floor)]
    air = np.ones(full_cells, dtype=bool)
    z_centres = floor + (np.arange(full_cells[2]) + 0.5) * step
    volume = 0.0

    for i in range(math.ceil(length / step)):
        x = -length / 2 + (i + 0.5) * step
        for j in range(math.ceil(width / step)):
            y = -width / 2 + (j + 0.5) * step
            dx = max(0, abs(x) - (length / 2 - radius))
            dy = max(0, abs(y) - (width / 2 - radius))
            full_column = i < full_cells[0] and j < full_cells[1]
            if dx * dx + dy * dy > radius * radius:
                if full_column:
                    air[i, j, :] = False
                continue
            cursor = floor
            for bottom, top in solid_intervals(solids, x, y, floor, ceiling):
                volume += max(0, bottom - cursor) * step ** 2
                cursor = max(cursor, top)
                if full_column:
                    air[i, j, (bottom <= z_centres) & (z_centres <= top)] = False
            volume += (ceiling - cursor) * step ** 2
    return volume / 1000, air


def packet_lengths(air, step):
    # Rolling sums identify positions clear across the entire width and height.
    cells_wide = round(20 / step)
    across = np.pad(air.cumsum(axis=1), ((0, 0), (1, 0), (0, 0)))
    clear_width = across[:, cells_wide:, :] - across[:, :-cells_wide, :] == cells_wide
    vertical = np.pad(clear_width.cumsum(axis=2), ((0, 0), (0, 0), (1, 0)))
    x_indices = np.arange(1, air.shape[0] + 1)[:, None, None]

    for thickness, pitch in ((0.7, 2.6), (0.7, 1.4), (0.7, 0.7), (1.0, 1.4), (1.0, 2.0)):
        best_length, best_layers = 0, 0
        layers = 2
        while True:
            height = (layers - 1) * pitch + thickness
            cells_high = math.ceil(height / step - 1e-9)
            if cells_high > air.shape[2]:
                break
            fits = vertical[:, :, cells_high:] - vertical[:, :, :-cells_high] == cells_high
            last_obstacle = np.maximum.accumulate(np.where(fits, 0, x_indices), axis=0)
            packet_length = (x_indices - last_obstacle).max() * step
            straight_run = packet_length - pitch - thickness
            strap_length = layers * straight_run + (layers - 1) * math.pi * pitch / 2
            if straight_run > 0 and strap_length > best_length:
                best_length, best_layers = strap_length, layers
            layers += 1
        print(f"  thickness {thickness}, pitch {pitch}: {best_length:.1f} mm in {best_layers} layers")


def sweep_hinge():
    body = BVHTree.FromPolygons(*world_mesh(bpy.data.objects["Pod_Closed_lower_shell"]))
    lid_points, faces = world_mesh(bpy.data.objects["Pod_Closed_spring_lid"])
    lid_at_rest = BVHTree.FromPolygons(lid_points, faces)
    for pivot_x in (-30, -32, -33, -34, -34.5, -35):
        pivot = Vector((pivot_x, 0, 28.3))
        collisions = []
        for angle in range(109):
            rotation = Matrix.Rotation(math.radians(-angle), 4, "Y")
            transform = Matrix.Translation(pivot) @ rotation @ Matrix.Translation(-pivot)
            lid = BVHTree.FromPolygons([transform @ point for point in lid_points], faces)
            if body.overlap(lid):
                collisions.append(angle)
        first = f"{collisions[0]} degrees" if collisions else "none"
        print(f"Hinge x = {pivot_x}: {len(collisions)} intersecting poses, first = {first}")


    rear_pivot = Vector((-35, 0, 28.3))
    for x in (26, 32, 38, 41, 42):
        gauge = Vector((x, 0, 38.5))
        hits = []
        for degree in range(109):
            inverse = Matrix.Rotation(math.radians(degree), 4, "Y")
            local = rear_pivot + inverse @ (gauge - rear_pivot)
            if lid_at_rest.find_nearest(local)[3] <= 6:
                hits.append(degree)
        span = f"{hits[0]} to {hits[-1]} degrees" if hits else "none"
        print(f"Pickup gauge x = {x}: {span}")


if __name__ == "__main__":
    bpy.context.window.scene = bpy.data.scenes["01_Closed"]
    bpy.context.view_layer.update()
    solids = storage_solids()
    for step in (0.5, 0.25):
        volume, air = sample_cavity(solids, step)
        print(f"Grid {step} mm: {volume:.2f} cubic centimetres free")
        packet_lengths(air, step)
    sweep_hinge()
