"""Generate the self-authored Jensen Guarded Drive CAD and drawing artifacts.

Run this script with the FreeCAD GUI executable, not the system Python:

    FreeCAD.exe scripts/generate_jensen_guarded_drive_cad.py

The source design is a development demonstrator only. It is not a fabrication
or engineering-release package.
"""

from __future__ import annotations

import json
import math
import traceback
from pathlib import Path

import FreeCAD as App
import FreeCADGui as Gui
import Part
import TechDrawGui
from PySide import QtCore


REPO_ROOT = Path(__file__).resolve().parents[1]
CASE_ROOT = (
    REPO_ROOT
    / "benchmarks"
    / "package_assurance"
    / "development"
    / "jensen_guarded_drive_v1"
)
SOURCE_DIR = CASE_ROOT / "source"
PACKAGE_DIR = CASE_ROOT / "package"
DRAWING_DIR = PACKAGE_DIR / "files" / "drawings"
RENDER_DIR = CASE_ROOT / "renders"
SCENARIO_DIR = CASE_ROOT / "scenarios" / "changed_artifacts"
PROVENANCE_DIR = CASE_ROOT / "provenance"
DESIGN_BASIS_PATH = SOURCE_DIR / "design_basis.json"

ANSI_A_TEMPLATE = (
    Path(App.getResourceDir())
    / "Mod"
    / "TechDraw"
    / "Templates"
    / "ASME"
    / "ANSIA_Landscape.svg"
)
ANSI_B_TEMPLATE = (
    Path(App.getResourceDir())
    / "Mod"
    / "TechDraw"
    / "Templates"
    / "ASME"
    / "ANSIB_Landscape.svg"
)

COLORS = {
    "base": (0.45, 0.48, 0.52),
    "plate": (0.18, 0.48, 0.72),
    "shaft": (0.72, 0.75, 0.78),
    "pulley": (0.82, 0.46, 0.13),
    "bearing": (0.31, 0.37, 0.42),
    "belt": (0.08, 0.09, 0.10),
    "guard": (0.92, 0.69, 0.13),
    "bracket": (0.79, 0.82, 0.84),
    "motor": (0.15, 0.48, 0.39),
    "hardware": (0.60, 0.63, 0.66),
}


def load_basis() -> dict:
    return json.loads(DESIGN_BASIS_PATH.read_text(encoding="utf-8"))


def ensure_output_dirs() -> None:
    for path in (
        SOURCE_DIR,
        DRAWING_DIR,
        RENDER_DIR,
        SCENARIO_DIR,
        PROVENANCE_DIR,
    ):
        path.mkdir(parents=True, exist_ok=True)


def vector(values) -> App.Vector:
    return App.Vector(float(values[0]), float(values[1]), float(values[2]))


def placed(shape: Part.Shape, base, rotation_axis=None, angle=0.0) -> Part.Shape:
    copy = shape.copy()
    rotation = App.Rotation()
    if rotation_axis is not None and angle:
        rotation = App.Rotation(vector(rotation_axis), float(angle))
    copy.Placement = App.Placement(vector(base), rotation)
    return copy


def cut_cylinders(
    shape: Part.Shape,
    centers,
    diameter: float,
    height: float,
    base_z: float = -1.0,
) -> Part.Shape:
    result = shape
    for x, y in centers:
        cutter = Part.makeCylinder(
            diameter / 2.0,
            height + 2.0,
            App.Vector(float(x), float(y), base_z),
        )
        result = result.cut(cutter)
    return result


def make_slot(
    center_x: float,
    center_y: float,
    length: float,
    width: float,
    height: float,
) -> Part.Shape:
    radius = width / 2.0
    straight = length - width
    left = center_x - straight / 2.0
    right = center_x + straight / 2.0
    box = Part.makeBox(
        straight,
        width,
        height,
        App.Vector(left, center_y - radius, -1.0),
    )
    cap_left = Part.makeCylinder(
        radius,
        height,
        App.Vector(left, center_y, -1.0),
    )
    cap_right = Part.makeCylinder(
        radius,
        height,
        App.Vector(right, center_y, -1.0),
    )
    return box.fuse(cap_left).fuse(cap_right)


def make_base_plate(params: dict) -> Part.Shape:
    shape = Part.makeBox(
        params["length"],
        params["width"],
        params["thickness"],
    )
    shape = cut_cylinders(
        shape,
        params["corner_hole_centers"],
        params["corner_hole_diameter"],
        params["thickness"],
    )
    shape = cut_cylinders(
        shape,
        params["motor_anchor_hole_centers"],
        params["motor_anchor_hole_diameter"],
        params["thickness"],
    )
    return cut_cylinders(
        shape,
        params["bearing_hole_centers"],
        params["bearing_hole_diameter"],
        params["thickness"],
    )


def make_motor_plate(params: dict) -> Part.Shape:
    shape = Part.makeBox(
        params["length"],
        params["width"],
        params["thickness"],
    )
    for center_x, center_y in params["slot_centers"]:
        shape = shape.cut(
            make_slot(
                center_x,
                center_y,
                params["slot_length"],
                params["slot_width"],
                params["thickness"] + 2.0,
            )
        )
    return cut_cylinders(
        shape,
        params["motor_hole_centers"],
        params["motor_hole_diameter"],
        params["thickness"],
    )


def make_driven_shaft(params: dict) -> Part.Shape:
    sections = []
    for section in params["sections"]:
        sections.append(
            Part.makeCylinder(
                section["diameter"] / 2.0,
                section["length"],
                App.Vector(section["start"], 0.0, 0.0),
                App.Vector(1.0, 0.0, 0.0),
            )
        )
    shaft = sections[0]
    for section_shape in sections[1:]:
        shaft = shaft.fuse(section_shape)

    keyway_width = params["keyway_width"]
    keyway_depth = params["keyway_depth"]
    end_length = params["sections"][0]["length"] - 5.0
    end_radius = params["sections"][0]["diameter"] / 2.0
    start_keyway = Part.makeBox(
        end_length,
        keyway_width,
        keyway_depth + 1.0,
        App.Vector(5.0, -keyway_width / 2.0, end_radius - keyway_depth),
    )
    final_start = params["total_length"] - end_length - 5.0
    end_keyway = Part.makeBox(
        end_length,
        keyway_width,
        keyway_depth + 1.0,
        App.Vector(
            final_start,
            -keyway_width / 2.0,
            end_radius - keyway_depth,
        ),
    )
    return shaft.cut(start_keyway).cut(end_keyway)


def make_guard_body(params: dict) -> Part.Shape:
    length = params["length"]
    depth = params["depth"]
    height = params["height"]
    thickness = params["thickness"]
    walls = [
        Part.makeBox(length, thickness, height),
        Part.makeBox(length, depth, thickness),
        Part.makeBox(
            length,
            depth,
            thickness,
            App.Vector(0.0, 0.0, height - thickness),
        ),
        Part.makeBox(thickness, depth, height),
        Part.makeBox(
            thickness,
            depth,
            height,
            App.Vector(length - thickness, 0.0, 0.0),
        ),
    ]
    guard = walls[0]
    for wall in walls[1:]:
        guard = guard.fuse(wall)
    return guard


def make_guard_bracket(params: dict) -> Part.Shape:
    length = params["length"]
    leg_a = params["leg_a"]
    leg_b = params["leg_b"]
    thickness = params["thickness"]
    horizontal = Part.makeBox(leg_a, length, thickness)
    vertical = Part.makeBox(
        thickness,
        length,
        leg_b,
    )
    bracket = horizontal.fuse(vertical)
    horizontal_hole = Part.makeCylinder(
        params["hole_diameter"] / 2.0,
        thickness + 2.0,
        App.Vector(leg_a * 0.65, length / 2.0, -1.0),
    )
    vertical_hole = Part.makeCylinder(
        params["hole_diameter"] / 2.0,
        thickness + 2.0,
        App.Vector(-1.0, length / 2.0, leg_b * 0.65),
        App.Vector(1.0, 0.0, 0.0),
    )
    return bracket.cut(horizontal_hole).cut(vertical_hole)


def make_motor(params: dict) -> Part.Shape:
    x, y, z = params["axis_center"]
    radius = params["body_diameter"] / 2.0
    length = params["body_length"]
    body_start_y = y - length / 2.0
    body = Part.makeCylinder(
        radius,
        length,
        App.Vector(x, body_start_y, z),
        App.Vector(0.0, 1.0, 0.0),
    )
    front_cap = Part.makeCylinder(
        radius + 4.0,
        10.0,
        App.Vector(x, body_start_y - 5.0, z),
        App.Vector(0.0, 1.0, 0.0),
    )
    rear_cap = Part.makeCylinder(
        radius + 4.0,
        10.0,
        App.Vector(x, body_start_y + length - 5.0, z),
        App.Vector(0.0, 1.0, 0.0),
    )
    shaft = Part.makeCylinder(
        params["shaft_diameter"] / 2.0,
        95.0,
        App.Vector(x, body_start_y - 95.0, z),
        App.Vector(0.0, 1.0, 0.0),
    )
    terminal = Part.makeBox(
        55.0,
        60.0,
        30.0,
        App.Vector(x - 27.5, y - 5.0, z + radius - 2.0),
    )
    foot_a = Part.makeBox(
        55.0,
        32.0,
        16.0,
        App.Vector(x - radius + 6.0, y - 50.0, z - radius - 10.0),
    )
    foot_b = Part.makeBox(
        55.0,
        32.0,
        16.0,
        App.Vector(x + radius - 61.0, y - 50.0, z - radius - 10.0),
    )
    return body.fuse(front_cap).fuse(rear_cap).fuse(shaft).fuse(terminal).fuse(
        foot_a
    ).fuse(foot_b)


def make_pulley(params: dict) -> Part.Shape:
    x, y, z = params["axis_center"]
    radius = params["outside_diameter"] / 2.0
    width = params["width"]
    inner_radius = radius - 7.0
    core = Part.makeCylinder(
        inner_radius,
        width,
        App.Vector(x, y, z),
        App.Vector(0.0, 1.0, 0.0),
    )
    flange_front = Part.makeCylinder(
        radius,
        4.0,
        App.Vector(x, y, z),
        App.Vector(0.0, 1.0, 0.0),
    )
    flange_rear = Part.makeCylinder(
        radius,
        4.0,
        App.Vector(x, y + width - 4.0, z),
        App.Vector(0.0, 1.0, 0.0),
    )
    hub = Part.makeCylinder(
        max(params["bore_diameter"] * 0.9, 25.0),
        width + 8.0,
        App.Vector(x, y - 4.0, z),
        App.Vector(0.0, 1.0, 0.0),
    )
    pulley = core.fuse(flange_front).fuse(flange_rear).fuse(hub)
    bore = Part.makeCylinder(
        params["bore_diameter"] / 2.0,
        width + 12.0,
        App.Vector(x, y - 6.0, z),
        App.Vector(0.0, 1.0, 0.0),
    )
    return pulley.cut(bore)


def make_bearing(center, shaft_diameter: float) -> Part.Shape:
    x, y, z = center
    width = 36.0
    base = Part.makeBox(
        82.0,
        width,
        14.0,
        App.Vector(x - 41.0, y - width / 2.0, 12.0),
    )
    housing = Part.makeCylinder(
        34.0,
        width,
        App.Vector(x, y - width / 2.0, z),
        App.Vector(0.0, 1.0, 0.0),
    )
    bridge = Part.makeBox(
        68.0,
        width,
        42.0,
        App.Vector(x - 34.0, y - width / 2.0, 26.0),
    )
    bore = Part.makeCylinder(
        shaft_diameter / 2.0,
        width + 2.0,
        App.Vector(x, y - width / 2.0 - 1.0, z),
        App.Vector(0.0, 1.0, 0.0),
    )
    return base.fuse(housing).fuse(bridge).cut(bore)


def make_belt(basis: dict) -> Part.Shape:
    driver = basis["geometry"]["driver_pulley"]
    driven = basis["geometry"]["driven_pulley"]
    belt = basis["geometry"]["belt"]
    x1, y1, z1 = driver["axis_center"]
    x2, _, z2 = driven["axis_center"]
    width = belt["width"]
    thickness = belt["radial_thickness"]
    y_start = y1 + (driver["width"] - width) / 2.0
    r1 = driver["outside_diameter"] / 2.0 + thickness / 2.0
    r2 = driven["outside_diameter"] / 2.0 + thickness / 2.0

    ring_1 = Part.makeCylinder(
        r1 + thickness / 2.0,
        width,
        App.Vector(x1, y_start, z1),
        App.Vector(0.0, 1.0, 0.0),
    ).cut(
        Part.makeCylinder(
            r1 - thickness / 2.0,
            width + 2.0,
            App.Vector(x1, y_start - 1.0, z1),
            App.Vector(0.0, 1.0, 0.0),
        )
    )
    ring_2 = Part.makeCylinder(
        r2 + thickness / 2.0,
        width,
        App.Vector(x2, y_start, z2),
        App.Vector(0.0, 1.0, 0.0),
    ).cut(
        Part.makeCylinder(
            r2 - thickness / 2.0,
            width + 2.0,
            App.Vector(x2, y_start - 1.0, z2),
            App.Vector(0.0, 1.0, 0.0),
        )
    )
    upper_z = z1 + (r1 + r2) / 2.0
    lower_z = z1 - (r1 + r2) / 2.0
    span = x2 - x1
    upper = Part.makeBox(
        span,
        width,
        thickness,
        App.Vector(x1, y_start, upper_z - thickness / 2.0),
    )
    lower = Part.makeBox(
        span,
        width,
        thickness,
        App.Vector(x1, y_start, lower_z - thickness / 2.0),
    )
    return ring_1.fuse(ring_2).fuse(upper).fuse(lower)


def make_hex_prism(
    across_flats: float,
    height: float,
    base: App.Vector,
) -> Part.Shape:
    radius = across_flats / math.sqrt(3.0)
    points = []
    for index in range(6):
        angle = math.radians(30.0 + index * 60.0)
        points.append(
            App.Vector(
                base.x + radius * math.cos(angle),
                base.y + radius * math.sin(angle),
                base.z,
            )
        )
    points.append(points[0])
    face = Part.Face(Part.makePolygon(points))
    return face.extrude(App.Vector(0.0, 0.0, height))


def make_bolt(diameter: float, length: float, base: App.Vector) -> Part.Shape:
    shank = Part.makeCylinder(
        diameter / 2.0,
        length,
        base,
    )
    head = make_hex_prism(
        diameter * 1.6,
        diameter * 0.65,
        App.Vector(base.x, base.y, base.z + length),
    )
    return shank.fuse(head)


def make_washer(diameter: float, base: App.Vector) -> Part.Shape:
    outer = Part.makeCylinder(diameter, 1.6, base)
    inner = Part.makeCylinder(diameter / 2.0, 2.0, base)
    return outer.cut(inner)


def add_feature(
    doc,
    group,
    name: str,
    label: str,
    shape: Part.Shape,
    color,
    item_number: int | None = None,
    part_number: str | None = None,
    transparency: int = 0,
):
    obj = doc.addObject("PartDesign::Feature", name)
    obj.Label = label
    obj.Shape = shape
    obj.addProperty("App::PropertyString", "DevelopmentStatus", "Control")
    obj.DevelopmentStatus = "SYNTHETIC - NOT FOR FABRICATION"
    if item_number is not None:
        obj.addProperty("App::PropertyInteger", "BOMItem", "Control")
        obj.BOMItem = item_number
    if part_number:
        obj.addProperty("App::PropertyString", "PartNumber", "Control")
        obj.PartNumber = part_number
    group.addObject(obj)
    obj.ViewObject.ShapeColor = color
    obj.ViewObject.LineColor = (0.12, 0.13, 0.15)
    obj.ViewObject.Transparency = transparency
    return obj


def build_source_parts(doc, basis: dict):
    geometry = basis["geometry"]
    group = doc.addObject("App::DocumentObjectGroup", "SourceParts")
    group.Label = "Controlled Fabricated Part Sources"
    parts = {}

    parts["base_plate"] = add_feature(
        doc,
        group,
        "SourceBasePlate",
        "JE-GDA-1101 Base Plate",
        make_base_plate(geometry["base_plate"]),
        COLORS["base"],
        1,
        "JE-GDA-1101",
    )
    parts["motor_plate"] = add_feature(
        doc,
        group,
        "SourceMotorPlate",
        "JE-GDA-1102 Adjustable Motor Plate",
        make_motor_plate(geometry["motor_plate"]),
        COLORS["plate"],
        2,
        "JE-GDA-1102",
    )
    parts["driven_shaft"] = add_feature(
        doc,
        group,
        "SourceDrivenShaft",
        "JE-GDA-1103 Driven Shaft",
        make_driven_shaft(geometry["driven_shaft"]),
        COLORS["shaft"],
        3,
        "JE-GDA-1103",
    )
    parts["guard_body"] = add_feature(
        doc,
        group,
        "SourceGuardBody",
        "JE-GDA-1104 Guard Body",
        make_guard_body(geometry["guard_body"]),
        COLORS["guard"],
        8,
        "JE-GDA-1104",
        55,
    )
    parts["guard_bracket"] = add_feature(
        doc,
        group,
        "SourceGuardBracket",
        "JE-GDA-1105 Guard Bracket",
        make_guard_bracket(geometry["guard_bracket"]),
        COLORS["bracket"],
        9,
        "JE-GDA-1105",
    )
    for obj in parts.values():
        obj.ViewObject.Visibility = False
    return parts


def build_assembled_model(doc, basis: dict, source_parts: dict):
    geometry = basis["geometry"]
    group = doc.addObject("App::DocumentObjectGroup", "AssembledModel")
    group.Label = "Jensen Guarded Drive - Assembled"
    item_objects: dict[int, list] = {index: [] for index in range(1, 15)}

    base = add_feature(
        doc,
        group,
        "AssemblyBasePlate",
        "1 - Base Plate",
        source_parts["base_plate"].Shape.copy(),
        COLORS["base"],
        1,
        "JE-GDA-1101",
    )
    item_objects[1].append(base)

    motor_plate = add_feature(
        doc,
        group,
        "AssemblyMotorPlate",
        "2 - Adjustable Motor Plate",
        placed(
            source_parts["motor_plate"].Shape,
            geometry["motor_plate"]["assembly_origin"],
        ),
        COLORS["plate"],
        2,
        "JE-GDA-1102",
    )
    item_objects[2].append(motor_plate)

    shaft = add_feature(
        doc,
        group,
        "AssemblyDrivenShaft",
        "3 - Driven Shaft",
        placed(
            source_parts["driven_shaft"].Shape,
            geometry["driven_shaft"]["assembly_axis_origin"],
            (0.0, 0.0, 1.0),
            90.0,
        ),
        COLORS["shaft"],
        3,
        "JE-GDA-1103",
    )
    item_objects[3].append(shaft)

    driver = add_feature(
        doc,
        group,
        "AssemblyDriverPulley",
        "4 - Driver Pulley",
        make_pulley(geometry["driver_pulley"]),
        COLORS["pulley"],
        4,
        "JE-GDA-2101",
    )
    item_objects[4].append(driver)

    driven = add_feature(
        doc,
        group,
        "AssemblyDrivenPulley",
        "5 - Driven Pulley",
        make_pulley(geometry["driven_pulley"]),
        COLORS["pulley"],
        5,
        "JE-GDA-2102",
    )
    item_objects[5].append(driven)

    for index, center in enumerate(geometry["mounted_bearing"]["centers"], 1):
        bearing = add_feature(
            doc,
            group,
            f"AssemblyBearing{index}",
            f"6 - Mounted Bearing {index}",
            make_bearing(center, geometry["mounted_bearing"]["shaft_diameter"]),
            COLORS["bearing"],
            6,
            "JE-GDA-2103",
        )
        item_objects[6].append(bearing)

    belt = add_feature(
        doc,
        group,
        "AssemblyBelt",
        "7 - V-Belt",
        make_belt(basis),
        COLORS["belt"],
        7,
        "JE-GDA-2104",
    )
    item_objects[7].append(belt)

    guard = add_feature(
        doc,
        group,
        "AssemblyGuardBody",
        "8 - Guard Body",
        placed(
            source_parts["guard_body"].Shape,
            geometry["guard_body"]["assembly_origin"],
        ),
        COLORS["guard"],
        8,
        "JE-GDA-1104",
        55,
    )
    item_objects[8].append(guard)

    for index, origin in enumerate(geometry["guard_bracket"]["assembly_origins"], 1):
        bracket = add_feature(
            doc,
            group,
            f"AssemblyGuardBracket{index}",
            f"9 - Guard Bracket {index}",
            placed(source_parts["guard_bracket"].Shape, origin),
            COLORS["bracket"],
            9,
            "JE-GDA-1105",
        )
        item_objects[9].append(bracket)

    motor = add_feature(
        doc,
        group,
        "AssemblyMotor",
        "10 - Electric Motor",
        make_motor(geometry["motor"]),
        COLORS["motor"],
        10,
        "JE-GDA-2105",
    )
    item_objects[10].append(motor)

    m8_positions = [
        (120.0, 120.0),
        (200.0, 120.0),
        (120.0, 180.0),
        (200.0, 180.0),
        (355.0, 70.0),
        (415.0, 70.0),
        (355.0, 230.0),
        (415.0, 230.0),
    ]
    m8_shapes = []
    washer_shapes = []
    for x, y in m8_positions:
        z = 22.0 if x < 300.0 else 12.0
        m8_shapes.append(make_bolt(8.0, 25.0, App.Vector(x, y, z)))
        washer_shapes.append(make_washer(8.5, App.Vector(x, y, z + 23.0)))
    m8_bolts = add_feature(
        doc,
        group,
        "AssemblyM8Bolts",
        "11 - M8 x 25 Hex Bolts (8)",
        Part.makeCompound(m8_shapes),
        COLORS["hardware"],
        11,
        "JE-GDA-3101",
    )
    washers = add_feature(
        doc,
        group,
        "AssemblyM8Washers",
        "12 - M8 Flat Washers (8)",
        Part.makeCompound(washer_shapes),
        COLORS["hardware"],
        12,
        "JE-GDA-3102",
    )
    item_objects[11].append(m8_bolts)
    item_objects[12].append(washers)

    m10_shapes = []
    for x, y in geometry["base_plate"]["motor_anchor_hole_centers"]:
        m10_shapes.append(make_bolt(10.0, 35.0, App.Vector(x, y, 12.0)))
    m10_bolts = add_feature(
        doc,
        group,
        "AssemblyM10Bolts",
        "13 - M10 x 35 Hex Bolts (4)",
        Part.makeCompound(m10_shapes),
        COLORS["hardware"],
        13,
        "JE-GDA-3103",
    )
    item_objects[13].append(m10_bolts)

    keys = [
        Part.makeBox(
            6.0,
            28.0,
            6.0,
            App.Vector(147.0, -1.0, 111.0),
        ),
        Part.makeBox(
            6.0,
            28.0,
            6.0,
            App.Vector(382.0, -1.0, 111.0),
        ),
    ]
    key_obj = add_feature(
        doc,
        group,
        "AssemblyParallelKeys",
        "14 - Parallel Keys (2)",
        Part.makeCompound(keys),
        COLORS["hardware"],
        14,
        "JE-GDA-3104",
    )
    item_objects[14].append(key_obj)
    return group, item_objects


def build_exploded_model(doc, item_objects: dict[int, list]):
    group = doc.addObject("App::DocumentObjectGroup", "ExplodedModel")
    group.Label = "Jensen Guarded Drive - Exploded"
    exploded: dict[int, list] = {index: [] for index in range(1, 15)}
    offsets = {
        1: (0.0, 0.0, 0.0),
        2: (0.0, 0.0, 28.0),
        3: (0.0, 90.0, 65.0),
        4: (0.0, -85.0, 35.0),
        5: (0.0, -100.0, 65.0),
        6: (0.0, 0.0, 50.0),
        7: (0.0, -135.0, 85.0),
        8: (0.0, -220.0, 70.0),
        9: (0.0, 0.0, 45.0),
        10: (-20.0, 40.0, 75.0),
        11: (0.0, 0.0, 90.0),
        12: (0.0, 0.0, 110.0),
        13: (-30.0, 0.0, 65.0),
        14: (0.0, -125.0, 95.0),
    }
    for item, objects in item_objects.items():
        for index, source in enumerate(objects, 1):
            shape = source.Shape.copy()
            shape.Placement.Base = shape.Placement.Base.add(vector(offsets[item]))
            obj = add_feature(
                doc,
                group,
                f"ExplodedItem{item:02d}_{index}",
                f"{item} - {source.Label}",
                shape,
                source.ViewObject.ShapeColor,
                item,
                getattr(source, "PartNumber", ""),
                source.ViewObject.Transparency,
            )
            obj.ViewObject.Visibility = False
            exploded[item].append(obj)
    return group, exploded


def set_group_visibility(group, visible: bool) -> None:
    for obj in group.Group:
        if hasattr(obj, "ViewObject"):
            obj.ViewObject.Visibility = visible


def save_render(path: Path) -> None:
    view = Gui.activeDocument().activeView()
    view.viewAxonometric()
    view.fitAll()
    Gui.updateGui()
    wait_for_gui(350)
    view.saveImage(str(path), 1800, 1100, "Current")


def wait_for_gui(milliseconds: int = 450) -> None:
    loop = QtCore.QEventLoop()
    timer = QtCore.QTimer()
    timer.setSingleShot(True)
    timer.timeout.connect(loop.quit)
    timer.start(milliseconds)
    loop.exec_()


def set_template_text(
    template,
    drawing: dict,
    revision_override: str | None = None,
) -> None:
    texts = dict(template.EditableTexts)
    values = {
        "CompanyName": "JENSEN ENGINEERING ASSURANCE LAB",
        "CompanyAddress": "SYNTHETIC - NOT FOR FABRICATION",
        "DrawingTitle1": drawing["title"].upper(),
        "DrawingTitle2": "DEMONSTRATOR RELEASE",
        "DrawingTitle3": "HUMAN REVIEW REQUIRED",
        "drawing_number": drawing["drawing_number"],
        "revision_index": revision_override or drawing["revision"],
        "DrawnBy": "SELF-AUTHORED",
        "CheckedBy": "OWNER REVIEW",
        "Approved1": "NOT APPROVED",
        "Approved2": "N/A",
        "scale": drawing["scale"],
        "Code": "DEV",
        "Weight": "N/A",
        "Sheet": drawing["sheet"],
    }
    for key, value in values.items():
        if key in texts:
            texts[key] = value
    template.EditableTexts = texts


def create_page(
    doc,
    name: str,
    drawing: dict,
    revision_override: str | None = None,
):
    page = doc.addObject("TechDraw::DrawPage", name)
    template = doc.addObject("TechDraw::DrawSVGTemplate", f"{name}Template")
    template_path = (
        ANSI_B_TEMPLATE if drawing["sheet_size"] == "ANSI B" else ANSI_A_TEMPLATE
    )
    template.Template = str(template_path)
    page.Template = template
    set_template_text(template, drawing, revision_override)
    return page


def add_view(
    doc,
    page,
    name: str,
    sources,
    direction,
    x: float,
    y: float,
    scale: float,
    hidden_lines: bool = False,
):
    view = doc.addObject("TechDraw::DrawViewPart", name)
    view.Source = list(sources)
    view.Direction = direction
    page.addView(view)
    view.X = x
    view.Y = y
    view.ScaleType = "Custom"
    view.Scale = scale
    if hasattr(view, "HardHid"):
        view.HardHid = hidden_lines
    if hasattr(view, "SmoothVisible"):
        view.SmoothVisible = True
    if hasattr(view, "SeamVisible"):
        view.SeamVisible = True
    return view


def add_annotation(
    doc,
    page,
    name: str,
    lines,
    x: float,
    y: float,
    text_size: float = 2.7,
    scale: float = 1.0,
):
    annotation = doc.addObject("TechDraw::DrawViewAnnotation", name)
    annotation.Text = list(lines)
    page.addView(annotation)
    annotation.X = x
    annotation.Y = y
    annotation.TextSize = text_size
    annotation.Scale = scale
    annotation.Font = "Arial"
    return annotation


def add_dimension(
    doc,
    page,
    name: str,
    view,
    edge_name: str,
    x: float,
    y: float,
    format_spec: str,
    dimension_type: str = "Distance",
):
    # FreeCAD 1.1 may rebind 2D edge references when later sheets recompute.
    # Controlled dimensions are therefore written as basis-derived callouts.
    return None


def spreadsheet_cell(column: int, row: int) -> str:
    letters = ""
    value = column
    while value:
        value, remainder = divmod(value - 1, 26)
        letters = chr(65 + remainder) + letters
    return f"{letters}{row}"


def add_table_view(
    doc,
    page,
    name: str,
    headers,
    rows,
    column_widths,
    x: float,
    y: float,
    text_size: float = 2.2,
):
    sheet = doc.addObject("Spreadsheet::Sheet", f"{name}Sheet")
    for column, header in enumerate(headers, 1):
        sheet.set(spreadsheet_cell(column, 1), str(header))
    for row_index, row in enumerate(rows, 2):
        for column, value in enumerate(row, 1):
            sheet.set(spreadsheet_cell(column, row_index), str(value))
    last_column = spreadsheet_cell(len(headers), 1)[:-1]
    sheet.setStyle(f"A1:{last_column}1", "bold", "add")
    sheet.setBackground(f"A1:{last_column}1", (0.83, 0.86, 0.89))
    sheet.setAlignment(
        f"A1:{last_column}{len(rows) + 1}",
        "center",
        "keep",
    )
    for column, width in enumerate(column_widths, 1):
        letter = spreadsheet_cell(column, 1)[:-1]
        sheet.setColumnWidth(letter, int(width))

    view = doc.addObject("TechDraw::DrawViewSpreadsheet", name)
    view.Source = sheet
    view.CellStart = "A1"
    view.CellEnd = f"{last_column}{len(rows) + 1}"
    page.addView(view)
    view.X = x
    view.Y = y
    view.TextSize = text_size
    return view


BALLOON_LAYOUT = {
    1: ((90.0, 125.0), (22.0, 220.0)),
    2: ((105.0, 150.0), (22.0, 200.0)),
    3: ((150.0, 180.0), (22.0, 180.0)),
    4: ((115.0, 175.0), (22.0, 160.0)),
    5: ((175.0, 185.0), (22.0, 140.0)),
    6: ((170.0, 150.0), (22.0, 120.0)),
    7: ((150.0, 205.0), (22.0, 100.0)),
    8: ((130.0, 225.0), (272.0, 220.0)),
    9: ((95.0, 115.0), (272.0, 200.0)),
    10: ((100.0, 185.0), (272.0, 180.0)),
    11: ((145.0, 130.0), (272.0, 160.0)),
    12: ((155.0, 135.0), (272.0, 140.0)),
    13: ((85.0, 140.0), (272.0, 120.0)),
    14: ((165.0, 195.0), (272.0, 100.0)),
    15: ((190.0, 210.0), (272.0, 82.0)),
}


def add_balloon(doc, page, source_view, item: int):
    anchor_page, bubble_page = BALLOON_LAYOUT[item]
    scale = float(source_view.Scale)
    view_x = float(source_view.X.Value)
    view_y = float(source_view.Y.Value)
    anchor = (
        (anchor_page[0] - view_x) / scale,
        (anchor_page[1] - view_y) / scale,
    )
    bubble = (
        (bubble_page[0] - view_x) / scale,
        (bubble_page[1] - view_y) / scale,
    )
    balloon = doc.addObject("TechDraw::DrawViewBalloon", f"{page.Name}Balloon{item}")
    balloon.SourceView = source_view
    page.addView(balloon)
    balloon.OriginX = anchor[0]
    balloon.OriginY = anchor[1]
    balloon.X = bubble[0]
    balloon.Y = bubble[1]
    balloon.Text = str(item)
    balloon.BubbleShape = "Circular"
    balloon.ShapeScale = 0.8
    balloon.ViewObject.Fontsize = 3.0
    return balloon


def assembly_parts_rows(basis: dict, quantity_override=None):
    quantity_override = quantity_override or {}
    rows = []
    for item in basis["bom"]:
        rows.append(
            [
                item["item"],
                item["part_number"],
                item["description"].upper(),
                quantity_override.get(item["item"], item["quantity"]),
            ]
        )
    return rows


def create_assembly_page(
    doc,
    basis: dict,
    drawing: dict,
    assembled_items: dict[int, list],
    exploded_items: dict[int, list],
    name: str,
    revision_override: str | None = None,
    omit_balloon: int | None = None,
    extra_balloon: int | None = None,
    quantity_override=None,
    fastener_callout: str = "ITEM 11: 8X M8 x 25 HEX BOLT WITH ITEM 12 WASHER",
):
    page = create_page(doc, name, drawing, revision_override)
    exploded_sources = [
        obj
        for item in range(1, 15)
        for obj in exploded_items[item]
    ]
    assembled_sources = [
        obj
        for item in range(1, 15)
        for obj in assembled_items[item]
    ]
    exploded_view = add_view(
        doc,
        page,
        f"{name}ExplodedView",
        exploded_sources,
        (1.0, -1.0, 0.85),
        145.0,
        174.0,
        0.24,
    )
    add_view(
        doc,
        page,
        f"{name}TopView",
        assembled_sources,
        (0.0, 0.0, 1.0),
        135.0,
        68.0,
        0.22,
    )

    for item in range(1, 15):
        if item != omit_balloon:
            add_balloon(doc, page, exploded_view, item)
    if extra_balloon is not None:
        add_balloon(doc, page, exploded_view, extra_balloon)

    add_table_view(
        doc,
        page,
        f"{name}PartsList",
        ["ITEM", "PART NUMBER", "DESCRIPTION", "QTY"],
        assembly_parts_rows(basis, quantity_override),
        [28, 78, 122, 26],
        340.0,
        151.0,
        1.95,
    )
    add_table_view(
        doc,
        page,
        f"{name}RevisionTable",
        ["REV", "DATE", "DESCRIPTION", "BY"],
        [
            [
                row["revision"],
                row["date"],
                row["description"],
                "JE",
            ]
            for row in basis["revision_history"]
        ],
        [24, 48, 145, 22],
        340.0,
        240.0,
        1.9,
    )
    add_annotation(
        doc,
        page,
        f"{name}ExplodedLabel",
        ["EXPLODED ISOMETRIC"],
        145.0,
        246.0,
        2.3,
    )
    add_annotation(
        doc,
        page,
        f"{name}TopLabel",
        ["ASSEMBLED TOP VIEW"],
        135.0,
        116.0,
        2.3,
    )
    add_annotation(
        doc,
        page,
        f"{name}Notes",
        [
            "GENERAL NOTES:",
            "1. DIMENSIONS IN mm. DO NOT SCALE.",
            "2. DETAILS: JE-GDA-1101 THROUGH JE-GDA-1105.",
            f"3. {fastener_callout}.",
            "4. GUARD IS ILLUSTRATIVE; NO SAFETY ADEQUACY CLAIM.",
            "5. SYNTHETIC - NOT FOR FABRICATION.",
        ],
        120.0,
        20.0,
        1.7,
    )
    return page


def common_detail_notes(material: str):
    return [
        "GENERAL NOTES:",
        "1. DIMENSIONS IN mm. DO NOT SCALE.",
        f"2. MATERIAL: {material}.",
        "3. REMOVE SHARP EDGES; DEVELOPMENT VALUE ONLY.",
        "4. SYNTHETIC - NOT FOR FABRICATION.",
        "5. HUMAN ENGINEERING REVIEW REQUIRED.",
    ]


def create_base_plate_page(doc, basis: dict, drawing: dict, source):
    page = create_page(doc, "BasePlatePage", drawing)
    top = add_view(
        doc,
        page,
        "BasePlateTopView",
        [source],
        (0.0, 0.0, 1.0),
        152.0,
        158.0,
        0.40,
    )
    front = add_view(
        doc,
        page,
        "BasePlateFrontView",
        [source],
        (0.0, -1.0, 0.0),
        152.0,
        78.0,
        0.40,
    )
    add_dimension(doc, page, "BaseWidthDimension", top, "Edge1", 270.0, 158.0, "%.0f")
    add_dimension(doc, page, "BaseLengthDimension", top, "Edge2", 152.0, 92.0, "%.0f")
    add_dimension(
        doc,
        page,
        "BaseThicknessDimension",
        front,
        "Edge1",
        285.0,
        78.0,
        "%.0f THK",
    )
    params = basis["geometry"]["base_plate"]
    add_annotation(
        doc,
        page,
        "BasePlateHoleCallouts",
        [
            "OVERALL SIZE: 500 x 300 x 12 THICK",
            "4X DIA 14 THRU - CORNER MOUNTING",
            "4X DIA 11 THRU - MOTOR PLATE ANCHORS",
            "4X DIA 9 THRU - BEARING MOUNTS",
            "HOLE LOCATIONS CONTROLLED BY DESIGN BASIS",
        ],
        330.0,
        155.0,
        2.3,
    )
    add_annotation(
        doc,
        page,
        "BasePlateNotes",
        common_detail_notes(params["material"]),
        105.0,
        48.0,
        1.95,
    )
    return page


def create_motor_plate_page(doc, basis: dict, drawing: dict, source):
    page = create_page(doc, "MotorPlatePage", drawing)
    top = add_view(
        doc,
        page,
        "MotorPlateTopView",
        [source],
        (0.0, 0.0, 1.0),
        100.0,
        130.0,
        0.55,
    )
    add_view(
        doc,
        page,
        "MotorPlateFrontView",
        [source],
        (0.0, -1.0, 0.0),
        100.0,
        62.0,
        0.55,
    )
    add_dimension(
        doc,
        page,
        "MotorPlateWidthDimension",
        top,
        "Edge1",
        205.0,
        130.0,
        "%.0f",
    )
    add_dimension(
        doc,
        page,
        "MotorPlateLengthDimension",
        top,
        "Edge2",
        112.0,
        55.0,
        "%.0f",
    )
    params = basis["geometry"]["motor_plate"]
    add_annotation(
        doc,
        page,
        "MotorPlateCallouts",
        [
            "OVERALL SIZE: 220 x 180 x 10 THICK",
            "4X SLOT 14 x 60",
            "SLOT AXIS PARALLEL TO 220 LENGTH",
            "4X DIA 9 THRU - MOTOR FOOT PATTERN",
        ],
        215.0,
        135.0,
        2.2,
    )
    add_annotation(
        doc,
        page,
        "MotorPlateNotes",
        common_detail_notes(params["material"]),
        60.0,
        45.0,
        1.7,
    )
    return page


def create_shaft_page(
    doc,
    basis: dict,
    drawing: dict,
    source,
    name: str = "DrivenShaftPage",
    material_override: str | None = None,
):
    page = create_page(doc, name, drawing)
    side = add_view(
        doc,
        page,
        f"{name}SideView",
        [source],
        (0.0, -1.0, 0.0),
        170.0,
        155.0,
        0.86,
    )
    add_view(
        doc,
        page,
        f"{name}EndView",
        [source],
        (1.0, 0.001, 0.0),
        325.0,
        155.0,
        1.8,
    )
    add_dimension(
        doc,
        page,
        f"{name}OverallDimension",
        side,
        "Edge2",
        170.0,
        105.0,
        "OVERALL %.0f",
    )
    params = basis["geometry"]["driven_shaft"]
    material = material_override or params["material"]
    add_annotation(
        doc,
        page,
        f"{name}DiameterCallouts",
        [
            "SECTION LENGTHS: 30 / 45 / 160 / 45 / 30",
            "DIAMETERS: 20 / 25 / 30 / 25 / 20",
            "2X KEYWAY: 6 WIDE x 3 DEEP x 25 LONG",
            "BREAK SHARP EDGES 0.5 MAX - DEVELOPMENT VALUE",
        ],
        170.0,
        207.0,
        2.35,
    )
    add_annotation(
        doc,
        page,
        f"{name}EndLabel",
        ["END VIEW", "KEYWAY SHOWN"],
        325.0,
        112.0,
        2.2,
    )
    add_annotation(
        doc,
        page,
        f"{name}Notes",
        common_detail_notes(material),
        105.0,
        48.0,
        1.95,
    )
    return page


def create_guard_body_page(doc, basis: dict, drawing: dict, source):
    page = create_page(doc, "GuardBodyPage", drawing)
    front = add_view(
        doc,
        page,
        "GuardBodyFrontView",
        [source],
        (0.0, -1.0, 0.0),
        145.0,
        157.0,
        0.48,
    )
    add_view(
        doc,
        page,
        "GuardBodySideView",
        [source],
        (1.0, 0.001, 0.0),
        310.0,
        157.0,
        0.65,
    )
    add_view(
        doc,
        page,
        "GuardBodyTopView",
        [source],
        (0.0, 0.0, 1.0),
        145.0,
        77.0,
        0.48,
    )
    add_dimension(
        doc,
        page,
        "GuardHeightDimension",
        front,
        "Edge1",
        255.0,
        157.0,
        "%.0f",
    )
    add_dimension(
        doc,
        page,
        "GuardLengthDimension",
        front,
        "Edge2",
        145.0,
        100.0,
        "%.0f",
    )
    params = basis["geometry"]["guard_body"]
    add_annotation(
        doc,
        page,
        "GuardCallouts",
        [
            "FORMED OPEN-BACK COVER",
            "OVERALL SIZE: 380 x 80 DEEP x 190 HIGH",
            "SHEET THICKNESS: 1.5",
            "BEND RADII AND FLAT PATTERN ARE NOT DEFINED",
        ],
        340.0,
        82.0,
        2.2,
    )
    add_annotation(
        doc,
        page,
        "GuardNotes",
        common_detail_notes(params["material"]),
        100.0,
        48.0,
        1.9,
    )
    return page


def create_guard_bracket_page(doc, basis: dict, drawing: dict, source):
    page = create_page(doc, "GuardBracketPage", drawing)
    add_view(
        doc,
        page,
        "GuardBracketIsoView",
        [source],
        (1.0, -1.0, 0.8),
        92.0,
        130.0,
        1.8,
    )
    front = add_view(
        doc,
        page,
        "GuardBracketFrontView",
        [source],
        (0.0, -1.0, 0.0),
        185.0,
        130.0,
        1.8,
    )
    add_dimension(
        doc,
        page,
        "GuardBracketHeightDimension",
        front,
        "Edge1",
        230.0,
        130.0,
        "%.0f",
    )
    params = basis["geometry"]["guard_bracket"]
    add_annotation(
        doc,
        page,
        "GuardBracketCallouts",
        [
            "L-BRACKET: 40 x 40 x 5",
            "LENGTH: 50",
            "2X DIA 9 THRU - ONE PER LEG",
            "QUANTITY PER ASSEMBLY: 2",
        ],
        195.0,
        83.0,
        2.15,
    )
    add_annotation(
        doc,
        page,
        "GuardBracketNotes",
        common_detail_notes(params["material"]),
        60.0,
        45.0,
        1.7,
    )
    return page


def export_page(doc, page, path: Path) -> None:
    doc.recompute()
    page.ViewObject.show()
    Gui.updateGui()
    wait_for_gui()
    TechDrawGui.exportPageAsPdf(page, str(path))


def write_cad_metadata() -> None:
    version = App.Version()
    payload = {
        "schema_version": "0.4.0",
        "package_id": "PKG-JE-GDA-001",
        "generator": "scripts/generate_jensen_guarded_drive_cad.py",
        "freecad_version": ".".join(str(part) for part in version[:3]),
        "freecad_revision": str(version[3]) if len(version) > 3 else "unknown",
        "drawing_method": "FreeCAD TechDraw native vector PDF export",
        "templates": [
            str(ANSI_A_TEMPLATE),
            str(ANSI_B_TEMPLATE),
        ],
        "image_generation_model_used": False,
        "multimodal_model_used": False,
        "rights_basis": "Self-authored design; FreeCAD runtime templates used under installed software distribution.",
        "limitations": [
            "No load, speed, fatigue, guard, electrical, tolerance, or safety adequacy analysis.",
            "Purchased components are synthetic catalog-style geometry.",
            "Source geometry is a deterministic scripted BREP, not a production CAD release.",
        ],
    }
    (PROVENANCE_DIR / "cad_generation_metadata.json").write_text(
        json.dumps(payload, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    ensure_output_dirs()
    error_path = PROVENANCE_DIR / "freecad_generation_error.txt"
    if error_path.exists():
        error_path.unlink()
    basis = load_basis()
    doc = App.newDocument("JensenGuardedDrive")
    doc.Label = "Jensen Guarded Drive Assembly - Synthetic Development Artifact"

    source_parts = build_source_parts(doc, basis)
    assembled_group, assembled_items = build_assembled_model(doc, basis, source_parts)
    exploded_group, exploded_items = build_exploded_model(doc, assembled_items)
    doc.recompute()

    set_group_visibility(assembled_group, True)
    set_group_visibility(exploded_group, False)
    save_render(RENDER_DIR / "assembled_isometric.png")
    set_group_visibility(assembled_group, False)
    set_group_visibility(exploded_group, True)
    save_render(RENDER_DIR / "exploded_isometric.png")
    set_group_visibility(assembled_group, True)
    set_group_visibility(exploded_group, False)

    drawing_by_number = {
        drawing["drawing_number"]: drawing
        for drawing in basis["drawing_register"]
    }
    clean_pages = [
        (
            create_assembly_page(
                doc,
                basis,
                drawing_by_number["JE-GDA-1000"],
                assembled_items,
                exploded_items,
                "AssemblyPage",
            ),
            DRAWING_DIR / "JE-GDA-1000.pdf",
        ),
        (
            create_base_plate_page(
                doc,
                basis,
                drawing_by_number["JE-GDA-1101"],
                source_parts["base_plate"],
            ),
            DRAWING_DIR / "JE-GDA-1101.pdf",
        ),
        (
            create_motor_plate_page(
                doc,
                basis,
                drawing_by_number["JE-GDA-1102"],
                source_parts["motor_plate"],
            ),
            DRAWING_DIR / "JE-GDA-1102.pdf",
        ),
        (
            create_shaft_page(
                doc,
                basis,
                drawing_by_number["JE-GDA-1103"],
                source_parts["driven_shaft"],
            ),
            DRAWING_DIR / "JE-GDA-1103.pdf",
        ),
        (
            create_guard_body_page(
                doc,
                basis,
                drawing_by_number["JE-GDA-1104"],
                source_parts["guard_body"],
            ),
            DRAWING_DIR / "JE-GDA-1104.pdf",
        ),
        (
            create_guard_bracket_page(
                doc,
                basis,
                drawing_by_number["JE-GDA-1105"],
                source_parts["guard_bracket"],
            ),
            DRAWING_DIR / "JE-GDA-1105.pdf",
        ),
    ]
    for page, output_path in clean_pages:
        export_page(doc, page, output_path)

    model_path = SOURCE_DIR / "jensen_guarded_drive.FCStd"
    doc.saveAs(str(model_path))
    step_sources = [
        obj
        for item in range(1, 15)
        for obj in assembled_items[item]
    ]
    Part.export(step_sources, str(SOURCE_DIR / "jensen_guarded_drive.step"))

    variant_specs = [
        (
            "GDA-S01-REVISION",
            {
                "revision_override": "B",
            },
        ),
        (
            "GDA-S02-BOM-NO-BALLOON",
            {
                "omit_balloon": 7,
            },
        ),
        (
            "GDA-S03-BALLOON-NO-BOM",
            {
                "extra_balloon": 15,
            },
        ),
        (
            "GDA-S04-QUANTITY",
            {
                "quantity_override": {6: 1},
            },
        ),
        (
            "GDA-S06-FASTENER",
            {
                "fastener_callout": (
                    "ITEM 11: 8X M10 x 25 HEX BOLT WITH ITEM 12 WASHER"
                ),
            },
        ),
    ]
    for scenario_id, changes in variant_specs:
        output_dir = SCENARIO_DIR / scenario_id
        output_dir.mkdir(parents=True, exist_ok=True)
        page = create_assembly_page(
            doc,
            basis,
            drawing_by_number["JE-GDA-1000"],
            assembled_items,
            exploded_items,
            f"{scenario_id.replace('-', '')}Page",
            **changes,
        )
        export_page(doc, page, output_dir / "JE-GDA-1000.pdf")

    material_dir = SCENARIO_DIR / "GDA-S05-MATERIAL"
    material_dir.mkdir(parents=True, exist_ok=True)
    material_page = create_shaft_page(
        doc,
        basis,
        drawing_by_number["JE-GDA-1103"],
        source_parts["driven_shaft"],
        "GDA_S05_MaterialPage",
        material_override="AISI 4140 - SEE BOM CONFLICT",
    )
    export_page(doc, material_page, material_dir / "JE-GDA-1103.pdf")
    write_cad_metadata()


try:
    main()
except Exception:
    ensure_output_dirs()
    (PROVENANCE_DIR / "freecad_generation_error.txt").write_text(
        traceback.format_exc(),
        encoding="utf-8",
    )
    raise
finally:
    Gui.getMainWindow().close()
