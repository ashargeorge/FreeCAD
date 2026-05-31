import FreeCAD, Part, FreeCADGui
from FreeCAD import Base
import math

doc = FreeCAD.newDocument("PipeFlange")

# --- Main Flange Disc ---
flange_outer = Part.makeCylinder(100, 20)
flange_inner = Part.makeCylinder(35, 20)
flange_disc = flange_outer.cut(flange_inner)

obj_flange = doc.addObject("Part::Feature", "FlangDisc")
obj_flange.Shape = flange_disc
obj_flange.ViewObject.ShapeColor = (0.55, 0.57, 0.62)

# --- Bolt Holes (8 evenly spaced on bolt circle radius 75) ---
bolt_circle_r = 75
num_bolts = 8
for i in range(num_bolts):
    angle = math.radians(i * (360 / num_bolts))
    x = bolt_circle_r * math.cos(angle)
    y = bolt_circle_r * math.sin(angle)
    bolt_hole = Part.makeCylinder(8, 20)
    bolt_hole.translate(Base.Vector(x, y, 0))
    flange_disc = flange_disc.cut(bolt_hole)

obj_flange.Shape = flange_disc

# --- Pipe Neck (stub extending from back) ---
neck_outer = Part.makeCylinder(40, 60)
neck_outer.translate(Base.Vector(0, 0, -60))
neck_inner = Part.makeCylinder(35, 60)
neck_inner.translate(Base.Vector(0, 0, -60))
neck = neck_outer.cut(neck_inner)

obj_neck = doc.addObject("Part::Feature", "PipeNeck")
obj_neck.Shape = neck
obj_neck.ViewObject.ShapeColor = (0.55, 0.57, 0.62)

# --- Raised Face (sealing face, slightly raised center ring) ---
raised_face_outer = Part.makeCylinder(60, 4)
raised_face_inner = Part.makeCylinder(35, 4)
raised_face = raised_face_outer.cut(raised_face_inner)
raised_face.translate(Base.Vector(0, 0, 20))

obj_rf = doc.addObject("Part::Feature", "RaisedFace")
obj_rf.Shape = raised_face
obj_rf.ViewObject.ShapeColor = (0.65, 0.67, 0.70)

# --- Bolt Studs (8 studs with hex nuts) ---
for i in range(num_bolts):
    angle = math.radians(i * (360 / num_bolts))
    x = bolt_circle_r * math.cos(angle)
    y = bolt_circle_r * math.sin(angle)

    # Stud shaft
    stud = Part.makeCylinder(5, 45)
    stud.translate(Base.Vector(x, y, 20))
    obj_stud = doc.addObject("Part::Feature", f"Stud_{i+1}")
    obj_stud.Shape = stud
    obj_stud.ViewObject.ShapeColor = (0.3, 0.3, 0.32)

    # Hex nut
    hex_pts = []
    for k in range(6):
        a = math.radians(k * 60 + 30)
        hex_pts.append(Base.Vector(x + 9 * math.cos(a), y + 9 * math.sin(a), 55))
    hex_pts.append(hex_pts[0])
    poly = Part.makePolygon(hex_pts)
    face = Part.Face(Part.Wire(poly))
    nut = face.extrude(Base.Vector(0, 0, 10))

    # Nut hole
    nut_hole = Part.makeCylinder(5, 10)
    nut_hole.translate(Base.Vector(x, y, 55))
    nut = nut.cut(nut_hole)

    obj_nut = doc.addObject("Part::Feature", f"Nut_{i+1}")
    obj_nut.Shape = nut
    obj_nut.ViewObject.ShapeColor = (0.35, 0.35, 0.37)

# --- Weld Bead (fillet ring between neck and flange) ---
weld_outer = Part.makeCylinder(48, 8)
weld_outer.translate(Base.Vector(0, 0, -8))
weld_inner = Part.makeCylinder(40, 8)
weld_inner.translate(Base.Vector(0, 0, -8))
weld = weld_outer.cut(weld_inner)

obj_weld = doc.addObject("Part::Feature", "WeldBead")
obj_weld.Shape = weld
obj_weld.ViewObject.ShapeColor = (0.45, 0.42, 0.40)

# --- Gasket (thin rubber-like ring on raised face) ---
gasket_outer = Part.makeCylinder(59, 2)
gasket_inner = Part.makeCylinder(36, 2)
gasket = gasket_outer.cut(gasket_inner)
gasket.translate(Base.Vector(0, 0, 24))

obj_gasket = doc.addObject("Part::Feature", "Gasket")
obj_gasket.Shape = gasket
obj_gasket.ViewObject.ShapeColor = (0.15, 0.15, 0.15)

doc.recompute()
FreeCADGui.activeDocument().activeView().viewIsometric()
FreeCADGui.SendMsgToActiveView("ViewFit")

print("✅ Pipe Flange loaded successfully!")
