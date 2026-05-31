import FreeCAD, Part, FreeCADGui
from FreeCAD import Base
import math

doc = FreeCAD.newDocument("CarEngineBracket")

# --- Main Base Plate ---
base = Part.makeBox(200, 120, 15)
base.translate(Base.Vector(0, 0, 0))

# Mounting holes on base plate (4 corners)
hole_positions = [(15, 15), (15, 105), (185, 15), (185, 105)]
holes = []
for (x, y) in hole_positions:
    cyl = Part.makeCylinder(6, 15)
    cyl.translate(Base.Vector(x, y, 0))
    holes.append(cyl)

base_with_holes = base
for h in holes:
    base_with_holes = base_with_holes.cut(h)

# Center lightening hole
center_hole = Part.makeCylinder(20, 15)
center_hole.translate(Base.Vector(100, 60, 0))
base_with_holes = base_with_holes.cut(center_hole)

obj_base = doc.addObject("Part::Feature", "BasePlate")
obj_base.Shape = base_with_holes
obj_base.ViewObject.ShapeColor = (0.6, 0.62, 0.65)

# --- Vertical Mounting Wall ---
wall = Part.makeBox(15, 120, 100)
wall.translate(Base.Vector(185, 0, 15))

# Bolt holes on wall (2 holes)
wall_hole1 = Part.makeCylinder(7, 15)
wall_hole1.rotate(Base.Vector(0,0,0), Base.Vector(0,1,0), 90)
wall_hole1.translate(Base.Vector(185, 30, 65))
wall_hole2 = Part.makeCylinder(7, 15)
wall_hole2.rotate(Base.Vector(0,0,0), Base.Vector(0,1,0), 90)
wall_hole2.translate(Base.Vector(185, 90, 65))

wall_with_holes = wall.cut(wall_hole1).cut(wall_hole2)
obj_wall = doc.addObject("Part::Feature", "MountingWall")
obj_wall.Shape = wall_with_holes
obj_wall.ViewObject.ShapeColor = (0.6, 0.62, 0.65)

# --- Gusset Ribs (3 reinforcement ribs) ---
rib_positions = [20, 60, 100]
for i, y in enumerate(rib_positions):
    # triangular rib via wedge
    rib_pts = [
        Base.Vector(100, y, 15),
        Base.Vector(185, y, 15),
        Base.Vector(185, y, 100),
        Base.Vector(100, y, 15),
    ]
    poly = Part.makePolygon(rib_pts)
    face = Part.Face(Part.Wire(poly))
    rib = face.extrude(Base.Vector(0, 10, 0))
    obj_rib = doc.addObject("Part::Feature", f"Rib_{i+1}")
    obj_rib.Shape = rib
    obj_rib.ViewObject.ShapeColor = (0.55, 0.57, 0.60)

# --- Top Flange ---
flange = Part.makeBox(200, 120, 12)
flange.translate(Base.Vector(0, 0, 115))

# Flange holes (4 holes)
flange_holes = [(30, 20), (30, 100), (160, 20), (160, 100)]
for (x, y) in flange_holes:
    fh = Part.makeCylinder(5, 12)
    fh.translate(Base.Vector(x, y, 115))
    flange = flange.cut(fh)

obj_flange = doc.addObject("Part::Feature", "TopFlange")
obj_flange.Shape = flange
obj_flange.ViewObject.ShapeColor = (0.6, 0.62, 0.65)

# --- Side Stiffener Left ---
stiff_left = Part.makeBox(185, 10, 100)
stiff_left.translate(Base.Vector(0, 0, 15))
obj_sl = doc.addObject("Part::Feature", "StiffenerLeft")
obj_sl.Shape = stiff_left
obj_sl.ViewObject.ShapeColor = (0.58, 0.60, 0.63)

# --- Side Stiffener Right ---
stiff_right = Part.makeBox(185, 10, 100)
stiff_right.translate(Base.Vector(0, 110, 15))
obj_sr = doc.addObject("Part::Feature", "StiffenerRight")
obj_sr.Shape = stiff_right
obj_sr.ViewObject.ShapeColor = (0.58, 0.60, 0.63)

# --- Engine Mount Boss (cylindrical pad) ---
boss_outer = Part.makeCylinder(25, 20)
boss_outer.translate(Base.Vector(60, 60, 115))
boss_inner = Part.makeCylinder(10, 20)
boss_inner.translate(Base.Vector(60, 60, 115))
boss = boss_outer.cut(boss_inner)
obj_boss = doc.addObject("Part::Feature", "MountBoss")
obj_boss.Shape = boss
obj_boss.ViewObject.ShapeColor = (0.5, 0.52, 0.55)

# --- Bolt Hex Heads (decorative, on base plate) ---
for (x, y) in hole_positions:
    hex_pts = []
    for k in range(6):
        angle = math.radians(k * 60)
        hex_pts.append(Base.Vector(x + 9 * math.cos(angle), y + 9 * math.sin(angle), 15))
    hex_pts.append(hex_pts[0])
    poly = Part.makePolygon(hex_pts)
    face = Part.Face(Part.Wire(poly))
    bolt_head = face.extrude(Base.Vector(0, 0, 6))
    obj_bolt = doc.addObject("Part::Feature", f"BoltHead_{x}_{y}")
    obj_bolt.Shape = bolt_head
    obj_bolt.ViewObject.ShapeColor = (0.3, 0.3, 0.32)

doc.recompute()
FreeCADGui.activeDocument().activeView().viewIsometric()
FreeCADGui.SendMsgToActiveView("ViewFit")

print("✅ Car Engine Bracket loaded successfully!")
