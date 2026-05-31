import FreeCAD, Part, FreeCADGui
from FreeCAD import Base
import math

doc = FreeCAD.newDocument("WaterBottle")

# Colors
bottle_color = (0.15, 0.45, 0.80)
cap_color = (0.08, 0.08, 0.08)
silver = (0.75, 0.75, 0.78)
rubber_color = (0.12, 0.12, 0.12)
logo_color = (1.0, 1.0, 1.0)

# --- Main Bottle Body (cylinder) ---
body_outer = Part.makeCylinder(45, 220)
body_inner = Part.makeCylinder(42, 218)
body_inner.translate(Base.Vector(0, 0, 1))
body = body_outer.cut(body_inner)
obj_body = doc.addObject("Part::Feature", "BottleBody")
obj_body.Shape = body
obj_body.ViewObject.ShapeColor = bottle_color
obj_body.ViewObject.Transparency = 15

# --- Bottom Base (solid disc) ---
base_disc = Part.makeCylinder(45, 5)
obj_base = doc.addObject("Part::Feature", "BottomBase")
obj_base.Shape = base_disc
obj_base.ViewObject.ShapeColor = bottle_color

# --- Base Indent Ring (decorative) ---
indent_outer = Part.makeCylinder(38, 3)
indent_inner = Part.makeCylinder(30, 3)
indent = indent_outer.cut(indent_inner)
indent.translate(Base.Vector(0, 0, 1))
obj_indent = doc.addObject("Part::Feature", "BaseIndent")
obj_indent.Shape = indent
obj_indent.ViewObject.ShapeColor = (0.1, 0.35, 0.65)

# --- Shoulder Taper (transition from body to neck) ---
# Approximate taper with stacked shrinking rings
for i in range(8):
    r_outer = 45 - i * 2.8
    r_inner = r_outer - 3
    ring = Part.makeCylinder(r_outer, 5)
    ring_hole = Part.makeCylinder(r_inner, 5)
    ring = ring.cut(ring_hole)
    ring.translate(Base.Vector(0, 0, 220 + i * 5))
    obj_ring = doc.addObject("Part::Feature", f"ShoulderRing_{i+1}")
    obj_ring.Shape = ring
    obj_ring.ViewObject.ShapeColor = bottle_color

# --- Neck ---
neck_outer = Part.makeCylinder(22, 45)
neck_inner = Part.makeCylinder(19, 45)
neck = neck_outer.cut(neck_inner)
neck.translate(Base.Vector(0, 0, 260))
obj_neck = doc.addObject("Part::Feature", "BottleNeck")
obj_neck.Shape = neck
obj_neck.ViewObject.ShapeColor = bottle_color

# --- Thread Ridges on Neck (decorative rings) ---
for i in range(5):
    thread = Part.makeCylinder(23, 2)
    thread_inner = Part.makeCylinder(22, 2)
    thread_ring = thread.cut(thread_inner)
    thread_ring.translate(Base.Vector(0, 0, 268 + i * 7))
    obj_thread = doc.addObject("Part::Feature", f"ThreadRidge_{i+1}")
    obj_thread.Shape = thread_ring
    obj_thread.ViewObject.ShapeColor = (0.1, 0.35, 0.65)

# --- Cap Body ---
cap_outer = Part.makeCylinder(25, 35)
cap_inner = Part.makeCylinder(22, 30)
cap_inner.translate(Base.Vector(0, 0, 5))
cap = cap_outer.cut(cap_inner)
cap.translate(Base.Vector(0, 0, 305))
obj_cap = doc.addObject("Part::Feature", "Cap")
obj_cap.Shape = cap
obj_cap.ViewObject.ShapeColor = cap_color

# --- Cap Top Disc ---
cap_top = Part.makeCylinder(25, 5)
cap_top.translate(Base.Vector(0, 0, 335))
obj_cap_top = doc.addObject("Part::Feature", "CapTop")
obj_cap_top.Shape = cap_top
obj_cap_top.ViewObject.ShapeColor = cap_color

# --- Cap Grip Ridges ---
num_ridges = 12
for i in range(num_ridges):
    angle = math.radians(i * (360.0 / num_ridges))
    rx = 25 * math.cos(angle)
    ry = 25 * math.sin(angle)
    ridge = Part.makeBox(4, 2, 30)
    ridge.translate(Base.Vector(-2, 0, 305))
    ridge.rotate(Base.Vector(0, 0, 0), Base.Vector(0, 0, 1), math.degrees(angle))
    ridge.translate(Base.Vector(rx * 0.05, ry * 0.05, 0))
    obj_ridge = doc.addObject("Part::Feature", f"CapRidge_{i+1}")
    obj_ridge.Shape = ridge
    obj_ridge.ViewObject.ShapeColor = (0.15, 0.15, 0.15)

# --- Carry Loop on Cap ---
loop_outer = Part.makeCylinder(8, 28)
loop_inner = Part.makeCylinder(5, 28)
loop = loop_outer.cut(loop_inner)
loop.rotate(Base.Vector(0,0,0), Base.Vector(1,0,0), 90)
loop.translate(Base.Vector(0, 14, 348))
obj_loop = doc.addObject("Part::Feature", "CarryLoop")
obj_loop.Shape = loop
obj_loop.ViewObject.ShapeColor = cap_color

# --- Loop Base Attachment ---
loop_base = Part.makeCylinder(10, 8)
loop_base.translate(Base.Vector(0, 0, 340))
obj_lb = doc.addObject("Part::Feature", "LoopBase")
obj_lb.Shape = loop_base
obj_lb.ViewObject.ShapeColor = cap_color

# --- Rubber Base Ring (anti-slip) ---
rubber = Part.makeCylinder(46, 6)
rubber_inner = Part.makeCylinder(42, 6)
rubber_ring = rubber.cut(rubber_inner)
rubber_ring.translate(Base.Vector(0, 0, -1))
obj_rubber = doc.addObject("Part::Feature", "RubberRing")
obj_rubber.Shape = rubber_ring
obj_rubber.ViewObject.ShapeColor = rubber_color

# --- Measurement Lines on Body (horizontal rings) ---
measure_heights = [50, 100, 150, 200]
for i, h in enumerate(measure_heights):
    line_outer = Part.makeCylinder(45.5, 1.5)
    line_inner = Part.makeCylinder(45, 1.5)
    measure_line = line_outer.cut(line_inner)
    measure_line.translate(Base.Vector(0, 0, h))
    obj_ml = doc.addObject("Part::Feature", f"MeasureLine_{i+1}")
    obj_ml.Shape = measure_line
    obj_ml.ViewObject.ShapeColor = logo_color

# --- Logo Patch (flat rect on front) ---
logo = Part.makeBox(30, 1, 40)
logo.translate(Base.Vector(-15, 44, 90))
obj_logo = doc.addObject("Part::Feature", "LogoPatch")
obj_logo.Shape = logo
obj_logo.ViewObject.ShapeColor = logo_color

# --- Grip Texture Bands (middle section) ---
for i in range(6):
    grip_outer = Part.makeCylinder(46, 3)
    grip_inner = Part.makeCylinder(45, 3)
    grip = grip_outer.cut(grip_inner)
    grip.translate(Base.Vector(0, 0, 110 + i * 12))
    obj_grip = doc.addObject("Part::Feature", f"GripBand_{i+1}")
    obj_grip.Shape = grip
    obj_grip.ViewObject.ShapeColor = (0.08, 0.30, 0.60)

doc.recompute()
FreeCADGui.activeDocument().activeView().viewIsometric()
FreeCADGui.SendMsgToActiveView("ViewFit")

print("✅ Water Bottle loaded successfully!")
