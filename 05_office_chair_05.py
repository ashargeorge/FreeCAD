import FreeCAD, Part, FreeCADGui
from FreeCAD import Base
import math

doc = FreeCAD.newDocument("OfficeChair")

# --- Seat Cushion ---
seat = Part.makeBox(500, 480, 80)
seat.translate(Base.Vector(-250, -240, 450))
obj_seat = doc.addObject("Part::Feature", "SeatCushion")
obj_seat.Shape = seat
obj_seat.ViewObject.ShapeColor = (0.15, 0.15, 0.55)

# --- Seat Cushion Rounded Look (front edge bevel via cut) ---
bevel = Part.makeBox(500, 40, 40)
bevel.translate(Base.Vector(-250, -240, 450))
obj_seat.Shape = obj_seat.Shape.cut(bevel)

# --- Backrest ---
back = Part.makeBox(480, 60, 520)
back.translate(Base.Vector(-240, 180, 460))
obj_back = doc.addObject("Part::Feature", "Backrest")
obj_back.Shape = back
obj_back.ViewObject.ShapeColor = (0.15, 0.15, 0.55)

# --- Backrest Frame ---
back_frame_left = Part.makeBox(20, 20, 540)
back_frame_left.translate(Base.Vector(-240, 175, 450))
obj_bfl = doc.addObject("Part::Feature", "BackFrameLeft")
obj_bfl.Shape = back_frame_left
obj_bfl.ViewObject.ShapeColor = (0.2, 0.2, 0.2)

back_frame_right = Part.makeBox(20, 20, 540)
back_frame_right.translate(Base.Vector(220, 175, 450))
obj_bfr = doc.addObject("Part::Feature", "BackFrameRight")
obj_bfr.Shape = back_frame_right
obj_bfr.ViewObject.ShapeColor = (0.2, 0.2, 0.2)

back_frame_top = Part.makeBox(480, 20, 20)
back_frame_top.translate(Base.Vector(-240, 175, 970))
obj_bft = doc.addObject("Part::Feature", "BackFrameTop")
obj_bft.Shape = back_frame_top
obj_bft.ViewObject.ShapeColor = (0.2, 0.2, 0.2)

# --- Lumbar Support ---
lumbar = Part.makeBox(440, 30, 120)
lumbar.translate(Base.Vector(-220, 178, 580))
obj_lumbar = doc.addObject("Part::Feature", "LumbarSupport")
obj_lumbar.Shape = lumbar
obj_lumbar.ViewObject.ShapeColor = (0.12, 0.12, 0.45)

# --- Armrests ---
for side, x in [("Left", -310), ("Right", 250)]:
    # Arm pad
    arm_pad = Part.makeBox(180, 60, 20)
    arm_pad.translate(Base.Vector(x, -60, 600))
    obj_ap = doc.addObject("Part::Feature", f"ArmPad{side}")
    obj_ap.Shape = arm_pad
    obj_ap.ViewObject.ShapeColor = (0.15, 0.15, 0.15)

    # Arm support post
    arm_post = Part.makeBox(30, 30, 160)
    arm_post.translate(Base.Vector(x + 75, -45, 440))
    obj_apost = doc.addObject("Part::Feature", f"ArmPost{side}")
    obj_apost.Shape = arm_post
    obj_apost.ViewObject.ShapeColor = (0.25, 0.25, 0.25)

# --- Seat Pan (hard shell under cushion) ---
pan = Part.makeBox(520, 500, 25)
pan.translate(Base.Vector(-260, -250, 422))
obj_pan = doc.addObject("Part::Feature", "SeatPan")
obj_pan.Shape = pan
obj_pan.ViewObject.ShapeColor = (0.2, 0.2, 0.2)

# --- Central Gas Cylinder ---
cylinder_outer = Part.makeCylinder(30, 280)
cylinder_outer.translate(Base.Vector(0, 0, 140))
obj_cyl = doc.addObject("Part::Feature", "GasCylinder")
obj_cyl.Shape = cylinder_outer
obj_cyl.ViewObject.ShapeColor = (0.7, 0.7, 0.72)

# --- Cylinder Cap (top) ---
cap = Part.makeCylinder(55, 20)
cap.translate(Base.Vector(0, 0, 420))
obj_cap = doc.addObject("Part::Feature", "CylinderCap")
obj_cap.Shape = cap
obj_cap.ViewObject.ShapeColor = (0.25, 0.25, 0.25)

# --- Base Hub ---
hub = Part.makeCylinder(60, 50)
hub.translate(Base.Vector(0, 0, 90))
obj_hub = doc.addObject("Part::Feature", "BaseHub")
obj_hub.Shape = hub
obj_hub.ViewObject.ShapeColor = (0.2, 0.2, 0.2)

# --- 5-Star Base Arms ---
num_arms = 5
arm_length = 280
for i in range(num_arms):
    angle = math.radians(i * 72)
    arm = Part.makeBox(arm_length, 30, 18)
    arm.translate(Base.Vector(0, -15, 72))
    arm.rotate(Base.Vector(0, 0, 0), Base.Vector(0, 0, 1), math.degrees(angle))
    obj_arm = doc.addObject("Part::Feature", f"BaseArm_{i+1}")
    obj_arm.Shape = arm
    obj_arm.ViewObject.ShapeColor = (0.2, 0.2, 0.2)

    # Caster wheel at end of each arm
    ex = (arm_length + 20) * math.cos(angle)
    ey = (arm_length + 20) * math.sin(angle)

    caster_stem = Part.makeCylinder(10, 40)
    caster_stem.translate(Base.Vector(ex, ey, 30))
    obj_cs = doc.addObject("Part::Feature", f"CasterStem_{i+1}")
    obj_cs.Shape = caster_stem
    obj_cs.ViewObject.ShapeColor = (0.3, 0.3, 0.3)

    wheel = Part.makeCylinder(22, 22)
    wheel.rotate(Base.Vector(0,0,0), Base.Vector(1,0,0), 90)
    wheel.translate(Base.Vector(ex, ey + 11, 10))
    obj_wheel = doc.addObject("Part::Feature", f"Wheel_{i+1}")
    obj_wheel.Shape = wheel
    obj_wheel.ViewObject.ShapeColor = (0.1, 0.1, 0.1)

# --- Tilt Mechanism ---
tilt = Part.makeBox(160, 120, 30)
tilt.translate(Base.Vector(-80, -60, 390))
obj_tilt = doc.addObject("Part::Feature", "TiltMechanism")
obj_tilt.Shape = tilt
obj_tilt.ViewObject.ShapeColor = (0.3, 0.3, 0.3)

# --- Height Adjustment Lever ---
lever = Part.makeBox(120, 15, 12)
lever.translate(Base.Vector(-60, -250, 400))
obj_lever = doc.addObject("Part::Feature", "HeightLever")
obj_lever.Shape = lever
obj_lever.ViewObject.ShapeColor = (0.1, 0.1, 0.1)

doc.recompute()
FreeCADGui.activeDocument().activeView().viewIsometric()
FreeCADGui.SendMsgToActiveView("ViewFit")

print("✅ Office Chair loaded successfully!")
