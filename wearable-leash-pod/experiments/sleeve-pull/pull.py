"""Force-limited payout of a jointed 2.2 m ribbon in a spring-backed sleeve."""

import argparse
import json
import math
import xml.etree.ElementTree as ET
from pathlib import Path

import mujoco as mj
import numpy as np


def fmt(values):
    return " ".join(f"{v:.10g}" for v in values)


def packed(span, twisted, sections):
    """Return centreline vertices and the roll of each panel, in metres and radians."""
    points = [[0.012, 0, 0.001]]
    roll = []
    for layer in range(14):
        x0, x1 = (-0.003, -span) if layer % 2 == 0 else (-span, -0.003)
        z = 0.001 + 0.002 * layer
        points.append([x0, 0, z])
        roll.append(0)
        for j in range(1, sections + 1):
            t = j / sections
            arch = 0.011 if twisted and layer == 13 and j < sections else 0
            points.append([x0 + (x1 - x0) * t, 0, z + arch])
            roll.append(
                math.pi * (j - 1) / (sections - 1) if twisted and layer == 13 else 0
            )
    points.append([0.012, 0, z])
    roll.append(math.pi if twisted else 0)
    return np.array(points), np.array(roll)


def make_model(friction, twisted, step, sections, side_opening_mm):
    low, high = 0.13, 0.17
    for _ in range(40):
        span = (low + high) / 2
        points, roll = packed(span, twisted, sections)
        length = np.linalg.norm(np.diff(points, axis=0), axis=1).sum()
        if length < 2.2:
            low = span
        else:
            high = span
    vectors = np.diff(points, axis=0)
    lengths = np.linalg.norm(vectors, axis=1)
    root = ET.Element("mujoco")
    ET.SubElement(
        root,
        "option",
        timestep=str(step),
        integrator="implicitfast",
        jacobian="sparse",
        solver="Newton",
        iterations="35",
        tolerance="1e-8",
    )
    default = ET.SubElement(root, "default")
    ET.SubElement(
        default,
        "geom",
        type="box",
        friction=fmt([friction, 0, 0]),
        solref=".0006 1",
        solimp=".99 .999 .0005",
        condim="3",
    )
    world = ET.SubElement(root, "worldbody")
    contacts = ET.SubElement(root, "contact")
    joints = ET.SubElement(root, "equality")

    def wall(parent, name, pos, size):
        ET.SubElement(
            parent,
            "geom",
            name=name,
            pos=fmt(pos),
            size=fmt(size),
            contype="2",
            conaffinity="1",
        )

    wall(world, "base", [-0.081, 0, -0.004], [0.081, 0.018, 0.004])
    wall(world, "back", [-0.166, 0, 0.038], [0.004, 0.018, 0.042])
    for sign in (-1, 1):
        relief = side_opening_mm / 1000 if sign == 1 else 0
        half_length = (0.162 - relief) / 2
        if half_length > 1e-8:
            wall(
                world,
                "wall" + str(sign),
                [-0.162 + half_length, sign * 0.0165, 0.038],
                [half_length, 0.004, 0.042],
            )
    roof = ET.SubElement(world, "body", name="roof", pos="-.081 0 .043")
    ET.SubElement(
        roof,
        "joint",
        type="slide",
        axis="0 0 1",
        stiffness="35",
        springref="-.025",
        damping=".18",
        range="-.032 .025",
    )
    ET.SubElement(
        roof, "inertial", pos="0 0 0", mass=".006", diaginertia=".00002 .00002 .00002"
    )
    wall(roof, "roof", [0, 0, 0.004], [0.081, 0.0124, 0.004])
    for i, (a, b, size, angle) in enumerate(zip(points, points[1:], lengths, roll)):
        axis = (b - a) / size
        width = math.cos(angle) * np.array([0, 1, 0]) + math.sin(angle) * np.cross(
            axis, [0, 1, 0]
        )
        body = ET.SubElement(
            world,
            "body",
            name=f"s{i}",
            pos=fmt((a + b) / 2),
            xyaxes=fmt([*axis, *width]),
        )
        ET.SubElement(body, "joint", type="free", armature="5e-7", damping=".00002")
        ET.SubElement(
            body,
            "geom",
            name=f"r{i}",
            size=fmt([size * 0.49, 0.010, 0.0005]),
            mass=str(size * 0.012),
            contype="1",
            conaffinity="3",
        )
        if i:
            ET.SubElement(contacts, "exclude", body1=f"s{i - 1}", body2=f"s{i}")
            ET.SubElement(
                joints,
                "connect",
                body1=f"s{i - 1}",
                body2=f"s{i}",
                anchor=fmt([lengths[i - 1] / 2, 0, 0]),
                solref=".001 1",
                solimp=".998 .999 .0001",
            )
        else:
            ET.SubElement(
                joints,
                "connect",
                body1="s0",
                anchor=fmt([-size / 2, 0, 0]),
                solref=".001 1",
                solimp=".998 .999 .0001",
            )
    return (
        mj.MjModel.from_xml_string(ET.tostring(root, encoding="unicode")),
        lengths,
        points,
    )


def run(direction, friction, twisted, args):
    model, lengths, initial = make_model(
        friction, twisted, args.dt, args.sections, args.side_opening_mm
    )
    data = mj.MjData(model)
    if twisted:
        # Raise the sprung platen for the taller packet before allowing it to settle.
        data.qpos[0] = 0.010
    mj.mj_forward(model, data)
    ids = np.array([model.body(f"s{i}").id for i in range(len(lengths))])
    axis = np.eye(3)[{"straight": 0, "side": 1, "up": 2}[direction]]
    start = initial[-1]
    ring = initial[0]
    roof_id = model.body("roof").id
    ever_out = None
    max_wall_escape = 0.0
    clear_at = None
    clear_streak = 0.0
    max_gap = max_anchor = max_pen = max_force = max_length_error = 0.0
    min_remaining = 2.2
    width_angle_at_pull = None
    frames = []
    last_in = []
    residuals = []
    worst_contact = None
    max_surplus = 0.0
    initial_pen = -min(data.contact.dist, default=0)
    for tick in range(round(5.5 / args.dt)):
        orientations = data.xmat[ids].reshape(-1, 3, 3)
        offsets = orientations[:, :, 0] * lengths[:, None] / 2
        begins, ends = data.xpos[ids] - offsets, data.xpos[ids] + offsets
        tip = ends[-1]
        target = start + axis * np.clip((data.time - 0.35) * 0.5, 0, 2.199)
        force = (target - tip) * 120 - 0.04 * (
            data.cvel[ids[-1], 3:] + np.cross(data.cvel[ids[-1], :3], offsets[-1])
        )
        force *= min(1.0, 5.0 / max(np.linalg.norm(force), 1e-12))
        # Weak transverse alignment resists easy spinning at a ball joint.
        widths = orientations[:, :, 1]
        if tick == round(0.35 / args.dt):
            alignment = widths[13 * (args.sections + 1) + 1] @ widths[-1]
            width_angle_at_pull = round(
                math.degrees(math.acos(np.clip(alignment, -1.0, 1.0))), 1
            )
        torques = 0.00008 * np.cross(widths[:-1], widths[1:])
        data.xfrc_applied[ids, 3:] = 0
        data.xfrc_applied[ids[:-1], 3:] += torques
        data.xfrc_applied[ids[1:], 3:] -= torques
        data.xfrc_applied[ids[-1], :3] = force
        data.xfrc_applied[ids[-1], 3:] += np.cross(offsets[-1], force)
        if data.ncon:
            index = int(data.contact.dist.argmin())
            depth = -data.contact.dist[index]
            if depth > max_pen:
                max_pen = depth
                pair = data.contact.geom[index]
                worst_contact = [
                    round(data.time, 4),
                    model.geom(int(pair[0])).name,
                    model.geom(int(pair[1])).name,
                ]
        if tick % max(1, round(0.01 / args.dt)) == 0:
            roof_height = data.xpos[roof_id, 2]
            # Clip each line segment to the rectangular packing volume.
            delta = ends - begins
            lo = np.array([-0.162, -0.0125, 0])
            hi = np.array([0, 0.0125, roof_height])
            parallel = np.abs(delta) < 1e-12
            divisor = np.where(parallel, 1.0, delta)
            first, second = (lo - begins) / divisor, (hi - begins) / divisor
            enter = np.where(parallel, -np.inf, np.minimum(first, second)).max(axis=1)
            leave = np.where(parallel, np.inf, np.maximum(first, second)).min(axis=1)
            fractions = np.maximum(0, np.minimum(1.0, leave) - np.maximum(0.0, enter))
            fractions[np.any(parallel & ((begins < lo) | (begins > hi)), axis=1)] = 0
            remaining = float(lengths @ fractions)
            residuals.append(remaining)
            surplus = max(0.0, 2.2 - remaining - np.linalg.norm(tip - ring))
            max_surplus = max(max_surplus, surplus)
            # Every material witness starts in the sleeve or outside its mouth.
            # Before first reaching the mouth, it should stay between the walls.
            samples = np.concatenate((begins, (begins + ends) / 2, ends))
            if ever_out is None:
                ever_out = samples[:, 0] >= 0
            ever_out |= samples[:, 0] >= 0
            if args.side_opening_mm:
                ever_out |= (samples[:, 1] >= 0.0125) & (
                    samples[:, 0] >= -args.side_opening_mm / 1000
                )
            trapped = samples[(~ever_out) & (samples[:, 0] < -0.002)]
            if len(trapped):
                max_wall_escape = max(
                    max_wall_escape,
                    np.max(-0.162 - trapped[:, 0]),
                    np.max(abs(trapped[:, 1]) - 0.0125),
                    np.max(-trapped[:, 2]),
                    np.max(trapped[:, 2] - roof_height),
                )
            last_in = np.unique(
                np.where(fractions * lengths > 0.001)[0] // (args.sections + 1) + 1
            ).tolist()
            min_remaining = min(min_remaining, remaining)
            clear_streak = clear_streak + 0.01 if remaining < 0.001 else 0
            if clear_streak >= 0.10 and clear_at is None:
                clear_at = round(data.time, 2)
            gaps = np.linalg.norm(begins[1:] - ends[:-1], axis=1)
            max_gap = max(max_gap, gaps.max())
            max_length_error = max(max_length_error, gaps.sum())
            max_anchor = max(max_anchor, np.linalg.norm(begins[0] - ring))
            if clear_at is None:
                max_force = max(max_force, np.linalg.norm(force))
            if args.trace and tick % round(0.02 / args.dt) == 0:
                frames.append(
                    {
                        "t": round(data.time, 3),
                        "remaining": round(remaining, 4),
                        "points": np.round(np.vstack([begins, tip]) * 1000, 2).tolist(),
                        "roof": round(float(roof_height) * 1000, 2),
                        "force": round(float(np.linalg.norm(force)), 3),
                        "layers": last_in,
                        "surplus_mm": round(surplus * 1000, 1),
                    }
                )
        mj.mj_step(model, data)
        if sum(data.warning.number):
            raise RuntimeError(f"solver warning at step {tick}")
    result = {
        "top_width_angle_at_pull_deg": width_angle_at_pull,
        "side_opening_mm": args.side_opening_mm,
        "direction": direction,
        "mu": friction,
        "twist": twisted,
        "step": args.dt,
        "panels_per_layer": args.sections,
        "clear_s": clear_at,
        "final_in_mm": round(remaining * 1000, 1),
        "min_in_mm": round(min_remaining * 1000, 1),
        "max_joint_gap_mm": round(max_gap * 1000, 2),
        "sum_joint_gaps_max_mm": round(max_length_error * 1000, 2),
        "ring_drift_mm": round(max_anchor * 1000, 3),
        "deepest_contact_mm": round(max_pen * 1000, 2),
        "final_layers": last_in,
        "pre_exit_wall_excursion_mm": round(max_wall_escape * 1000, 2),
        "last_0_5s_range_mm": round(
            (max(residuals[-50:]) - min(residuals[-50:])) * 1000, 1
        ),
        "worst_contact": worst_contact,
        "initial_overlap_mm": round(initial_pen * 1000, 2),
        "max_surplus_mm": round(max_surplus * 1000, 1),
        "peak_pull_before_clear_N": round(max_force, 2),
        "warnings": int(sum(data.warning.number)),
    }
    if args.trace:
        Path(args.trace).write_text(
            json.dumps({"run": result, "frames": frames}, separators=(",", ":"))
        )
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--direction", choices=["straight", "up", "side"], default="straight"
    )
    parser.add_argument("--mu", type=float, default=0.35)
    parser.add_argument("--twist", action="store_true")
    parser.add_argument(
        "--side-opening-mm",
        type=float,
        default=0,
        help="Length of the opening along the positive Y wall, measured from the mouth.",
    )
    parser.add_argument("--dt", type=float, default=0.000125)
    parser.add_argument("--sections", type=int, default=4)
    parser.add_argument("--trace")
    args = parser.parse_args()
    if not (0 <= args.side_opening_mm <= 162 and args.sections >= 3 and args.mu >= 0):
        parser.error(
            "Use a side opening of 0 to 162 mm, at least three panels per layer and nonnegative friction."
        )
    if (
        args.dt <= 0
        or not math.isclose(0.01 / args.dt, round(0.01 / args.dt))
        or args.dt > 0.001
    ):
        parser.error(
            "Use a positive time step up to .001 seconds that divides .01 seconds."
        )
    print(json.dumps(run(args.direction, args.mu, args.twist, args)), flush=True)
