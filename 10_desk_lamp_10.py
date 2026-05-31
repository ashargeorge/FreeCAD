import FreeCAD, Part, FreeCADGui
from FreeCAD import Base
import math

doc = FreeCAD.newDocument("DeskLamp")

# Colors
base_color = (0.15, 0.15, 0.15)
arm_color = (0.25, 0.25, 0.25)
shade_color = (0.9, 0.75, 0.1)
silver = (0.75, 0.75, 0.78)
bulb_color = (1.0, 0.98, 0.85)
rubber_color = (0.1, 0.1, 0.1)
knob_color = (0.3, 0.3, 0.3)

# --- Base Plate ---
base = Part.makeCylinder(90, 18)
obj_base = doc.addObject("Part::Feature", "BasePlate")
obj_base.Shape = base
obj_base.ViewObject.ShapeColor = base_color

# --- Base Rubber Pad (anti-slip ring) ---
rubber = Part.makeCylinder(91, 4)
rubber_inner = Part.makeCylinder(70, 4)
rubber_ring = rubber.cut(rubber_inner)
rubber_ring.translate(Base.Vector(0, 0, -3))
obj_rubber = doc.addObject("Part::Feature", "RubberPad")
obj_rubber.Shape = rubber_ring
obj_rubber.ViewObject.ShapeColor = rubber_color

# --- Base Weight Disc (slightly smaller, decorative) ---
weight = Part.makeCylinder(75, 10)
weight.translate(Base.Vector(0, 0, 3))
obj_weight = doc.addObject("Part::Feature", "WeightDisc")
obj_weight.Shape = weight
obj_weight.ViewObject.ShapeColor = (0.2, 0.2, 0.2)

# --- Base Center Post ---
post = Part.makeCylinder(15, 30)
post.translate(Base.Vector(0, 0, 18))
obj_post = doc.addObject("Part::Feature", "BasePost")
obj_post.Shape = post
obj_post.ViewObject.ShapeColor = arm_color

# --- Cable Channel on Base ---
cable_channel = Part.makeBox(8, 80, 6)
cable_channel.translate(Base.Vector(-4, 10, 12))
obj_cc = doc.addObject("Part::Feature", "CableChannel")
obj_cc.Shape = cable_channel
obj_cc.ViewObject.ShapeColor = (0.12, 0.12, 0.12)

# --- Lower Arm Joint (pivot knob) ---
joint1 = Part.makeCylinder(18, 22)
joint1.translate(Base.Vector(0, 0, 48))
obj_j1 = doc.addObject("Part::Feature", "LowerJoint")
obj_j1.Shape = joint1
obj_j1.ViewObject.ShapeColor = silver

# --- Joint Knob Screw ---
screw1 = Part.makeCylinder(8, 10)
screw1.rotate(Base.Vector(0,0,0), Base.Vector(0,1,0), 90)
screw1.translate(Base.Vector(18, 0, 59))
obj_screw1 = doc.addObject("Part::Feature", "JointScrew1")
obj_screw1.Shape = screw1
obj_screw1.ViewObject.ShapeColor = knob_color

# --- Lower Arm ---
lower_arm = Part.makeBox(16, 16, 220)
lower_arm.translate(Base.Vector(-8, -8, 70))
obj_la = doc.addObject("Part::Feature", "LowerArm")
obj_la.Shape = lower_arm
obj_la.ViewObject.ShapeColor = arm_color

# --- Lower Arm Cable Clip ---
for i in range(3):
    clip = Part.makeBox(18, 6, 8)
    clip.translate(Base.Vector(-9, -3, 100 + i * 60))
    obj_clip = doc.addObject("Part::Feature", f"CableClip_{i+1}")
    obj_clip.Shape = clip
    obj_clip.ViewObject.ShapeColor = rubber_color

# --- Mid Joint ---
joint2 = Part.makeCylinder(18, 22)
joint2.translate(Base.Vector(0, 0, 290))
obj_j2 = doc.addObject("Part::Feature", "MidJoint")
obj_j2.Shape = joint2
obj_j2.ViewObject.ShapeColor = silver

# --- Mid Joint Screw ---
screw2 = Part.makeCylinder(8, 10)
screw2.rotate(Base.Vector(0,0,0), Base.Vector(0,1,0), 90)
screw2.translate(Base.Vector(18, 0, 301))
obj_screw2 = doc.addObject("Part::Feature", "JointScrew2")
obj_screw2.Shape = screw2
obj_screw2.ViewObject.ShapeColor = knob_color

# --- Upper Arm (angled forward) ---
upper_arm_len = 200
for i in range(upper_arm_len // 10):
    seg = Part.makeBox(16, 16, 10)
    seg.translate(Base.Vector(-8, i * 10 * 0.3 - 8, 312 + i * 10))
    obj_seg = doc.addObject("Part::Feature", f"UpperArmSeg_{i+1}")
    obj_seg.Shape = seg
    obj_seg.ViewObject.ShapeColor = arm_color

# --- Upper Joint (neck) ---
joint3 = Part.makeCylinder(15, 20)
joint3.translate(Base.Vector(0, 55, 512))
obj_j3 = doc.addObject("Part::Feature", "UpperJoint")
obj_j3.Shape = joint3
obj_j3.ViewObject.ShapeColor = silver

# --- Neck Tube ---
neck_outer = Part.makeCylinder(10, 50)
neck_inner = Part.makeCylinder(7, 50)
neck = neck_outer.cut(neck_inner)
neck.rotate(Base.Vector(0,0,0), Base.Vector(1,0,0), -30)
neck.translate(Base.Vector(0, 60, 530))
obj_neck = doc.addObject("Part::Feature", "NeckTube")
obj_neck.Shape = neck
obj_neck.ViewObject.ShapeColor = arm_color

# --- Lamp Shade (cone shape via stacked rings) ---
shade_base_z = 570
shade_tip_z = 640
num_shade_rings = 12
for i in range(num_shade_rings):
    t = i / num_shade_rings
    r_outer = 65 - t * 45
    r_inner = r_outer - 4
    ring = Part.makeCylinder(r_outer, 6)
    ring_hole = Part.makeCylinder(r_inner, 6)
    shade_ring = ring.cut(ring_hole)
    shade_ring.translate(Base.Vector(0, 55, shade_base_z + i * 6))
    obj_sr = doc.addObject("Part::Feature", f"ShadeRing_{i+1}")
    obj_sr.Shape = shade_ring
    obj_sr.ViewObject.ShapeColor = shade_color

# --- Shade Top Cap ---
shade_cap = Part.makeCylinder(22, 10)
shade_cap.translate(Base.Vector(0, 55, shade_tip_z + 4))
obj_sc = doc.addObject("Part::Feature", "ShadeCap")
obj_sc.Shape = shade_cap
obj_sc.ViewObject.ShapeColor = shade_color

# --- Shade Bottom Rim ---
rim_outer = Part.makeCylinder(67, 6)
rim_inner = Part.makeCylinder(63, 6)
rim = rim_outer.cut(rim_inner)
rim.translate(Base.Vector(0, 55, shade_base_z - 4))
obj_rim = doc.addObject("Part::Feature", "ShadeRim")
obj_rim.Shape = rim
obj_rim.ViewObject.ShapeColor = (0.7, 0.58, 0.05)

# --- Bulb Socket ---
socket = Part.makeCylinder(14, 20)
socket.translate(Base.Vector(0, 55, shade_base_z + 10))
obj_socket = doc.addObject("Part::Feature", "BulbSocket")
obj_socket.Shape = socket
obj_socket.ViewObject.ShapeColor = (0.4, 0.4, 0.4)

# --- Bulb ---
bulb_body = Part.makeCylinder(12, 30)
bulb_body.translate(Base.Vector(0, 55, shade_base_z + 30))
obj_bulb = doc.addObject("Part::Feature", "Bulb")
obj_bulb.Shape = bulb_body
obj_bulb.ViewObject.ShapeColor = bulb_color
obj_bulb.ViewObject.Transparency = 40

# --- Bulb Dome (top hemisphere approx) ---
for i in range(5):
    r = 12 - i * 1.5
    dome_ring = Part.makeCylinder(r, 5)
    dome_ring.translate(Base.Vector(0, 55, shade_base_z + 60 + i * 4))
    obj_dr = doc.addObject("Part::Feature", f"BulbDome_{i+1}")
    obj_dr.Shape = dome_ring
    obj_dr.ViewObject.ShapeColor = bulb_color
    obj_dr.ViewObject.Transparency = 40

# --- On/Off Switch on Base ---
switch_base = Part.makeBox(20, 10, 6)
switch_base.translate(Base.Vector(-10, 60, 18))
obj_sb = doc.addObject("Part::Feature", "SwitchBase")
obj_sb.Shape = switch_base
obj_sb.ViewObject.ShapeColor = (0.2, 0.2, 0.2)

switch_btn = Part.makeCylinder(5, 8)
switch_btn.translate(Base.Vector(0, 65, 24))
obj_sbtn = doc.addObject("Part::Feature", "SwitchButton")
obj_sbtn.Shape = switch_btn
obj_sbtn.ViewObject.ShapeColor = (0.9, 0.1, 0.1)

# --- Dimmer Dial ---
dial = Part.makeCylinder(9, 8)
dial.translate(Base.Vector(25, 65, 18))
obj_dial = doc.addObject("Part::Feature", "DimmerDial")
obj_dial.Shape = dial
obj_dial.ViewObject.ShapeColor = knob_color

dial_mark = Part.makeBox(2, 9, 3)
dial_mark.translate(Base.Vector(24, 65, 26))
obj_dm = doc.addObject("Part::Feature", "DimmerMark")
obj_dm.Shape = dial_mark
obj_dm.ViewObject.ShapeColor = silver

# --- Power Cable ---
for i in range(8):
    cable_seg = Part.makeCylinder(3, 12)
    cable_seg.translate(Base.Vector(0, 70 + i * 8, -3))
    obj_cable = doc.addObject("Part::Feature", f"CableSeg_{i+1}")
    obj_cable.Shape = cable_seg
    obj_cable.ViewObject.ShapeColor = rubber_color

doc.recompute()
FreeCADGui.activeDocument().activeView().viewIsometric()
FreeCADGui.SendMsgToActiveView("ViewFit")

print("✅ Desk Lamp loaded successfully!")
