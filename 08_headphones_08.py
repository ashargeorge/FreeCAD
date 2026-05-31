import FreeCAD, Part, FreeCADGui
from FreeCAD import Base
import math

doc = FreeCAD.newDocument("Headphones")

# Colors
black = (0.08, 0.08, 0.08)
dark_grey = (0.2, 0.2, 0.2)
mid_grey = (0.4, 0.4, 0.4)
silver = (0.75, 0.75, 0.78)
cushion_color = (0.15, 0.12, 0.10)
accent_color = (0.85, 0.65, 0.1)

# --- Headband Arc ---
# We approximate the arc with segments
num_segments = 20
arc_radius = 90
arc_height = 80
band_width = 18
band_thickness = 10

for i in range(num_segments):
    angle1 = math.radians(180 + i * (180.0 / num_segments))
    angle2 = math.radians(180 + (i + 1) * (180.0 / num_segments))

    x1 = arc_radius * math.cos(angle1)
    z1 = arc_height + arc_radius * math.sin(angle1)
    x2 = arc_radius * math.cos(angle2)
    z2 = arc_height + arc_radius * math.sin(angle2)

    seg_len = math.sqrt((x2 - x1)**2 + (z2 - z1)**2)
    seg_angle = math.degrees(math.atan2(z2 - z1, x2 - x1))

    seg = Part.makeBox(seg_len + 1, band_width, band_thickness)
    seg.translate(Base.Vector(0, -band_width / 2, 0))
    seg.rotate(Base.Vector(0, 0, 0), Base.Vector(0, 1, 0), -seg_angle)
    seg.translate(Base.Vector(x1, 0, z1))

    obj_seg = doc.addObject("Part::Feature", f"HeadbandSeg_{i+1}")
    obj_seg.Shape = seg
    obj_seg.ViewObject.ShapeColor = dark_grey

# --- Headband Padding (inner cushion strip) ---
for i in range(num_segments):
    angle1 = math.radians(180 + i * (180.0 / num_segments))
    angle2 = math.radians(180 + (i + 1) * (180.0 / num_segments))

    x1 = (arc_radius - 6) * math.cos(angle1)
    z1 = arc_height + (arc_radius - 6) * math.sin(angle1)
    x2 = (arc_radius - 6) * math.cos(angle2)
    z2 = arc_height + (arc_radius - 6) * math.sin(angle2)

    seg_len = math.sqrt((x2 - x1)**2 + (z2 - z1)**2)
    seg_angle = math.degrees(math.atan2(z2 - z1, x2 - x1))

    pad = Part.makeBox(seg_len + 1, band_width - 4, 6)
    pad.translate(Base.Vector(0, -(band_width - 4) / 2, 0))
    pad.rotate(Base.Vector(0, 0, 0), Base.Vector(0, 1, 0), -seg_angle)
    pad.translate(Base.Vector(x1, 0, z1))

    obj_pad = doc.addObject("Part::Feature", f"HeadbandPad_{i+1}")
    obj_pad.Shape = pad
    obj_pad.ViewObject.ShapeColor = cushion_color

# --- Slider Arms (left and right) ---
for side, sx in [("Left", -arc_radius), ("Right", arc_radius)]:
    # Outer slider
    slider = Part.makeBox(14, 10, 60)
    slider.translate(Base.Vector(sx - 7, -5, arc_height - 60))
    obj_slider = doc.addObject("Part::Feature", f"Slider_{side}")
    obj_slider.Shape = slider
    obj_slider.ViewObject.ShapeColor = mid_grey

    # Inner slider rail
    rail = Part.makeBox(8, 6, 55)
    rail.translate(Base.Vector(sx - 4, -3, arc_height - 58))
    obj_rail = doc.addObject("Part::Feature", f"Rail_{side}")
    obj_rail.Shape = rail
    obj_rail.ViewObject.ShapeColor = dark_grey

    # Size markings (3 notch lines)
    for n in range(3):
        notch = Part.makeBox(14, 1, 2)
        notch.translate(Base.Vector(sx - 7, -5, arc_height - 20 - n * 15))
        obj_notch = doc.addObject("Part::Feature", f"Notch_{side}_{n+1}")
        obj_notch.Shape = notch
        obj_notch.ViewObject.ShapeColor = silver

# --- Ear Cup Housings (left and right) ---
for side, sx in [("Left", -arc_radius), ("Right", arc_radius)]:
    # Main cup (cylinder)
    cup_outer = Part.makeCylinder(45, 30)
    cup_outer.rotate(Base.Vector(0,0,0), Base.Vector(0,1,0), 90)
    if side == "Left":
        cup_outer.translate(Base.Vector(sx - 30, 0, arc_height - 80))
    else:
        cup_outer.translate(Base.Vector(sx, 0, arc_height - 80))

    obj_cup = doc.addObject("Part::Feature", f"EarCup_{side}")
    obj_cup.Shape = cup_outer
    obj_cup.ViewObject.ShapeColor = dark_grey

    # Cup face plate
    face_plate = Part.makeCylinder(44, 4)
    face_plate.rotate(Base.Vector(0,0,0), Base.Vector(0,1,0), 90)
    if side == "Left":
        face_plate.translate(Base.Vector(sx - 34, 0, arc_height - 80))
    else:
        face_plate.translate(Base.Vector(sx + 30, 0, arc_height - 80))

    obj_fp = doc.addObject("Part::Feature", f"FacePlate_{side}")
    obj_fp.Shape = face_plate
    obj_fp.ViewObject.ShapeColor = black

    # Accent ring
    accent_outer = Part.makeCylinder(44, 3)
    accent_inner = Part.makeCylinder(36, 3)
    accent_ring = accent_outer.cut(accent_inner)
    accent_ring.rotate(Base.Vector(0,0,0), Base.Vector(0,1,0), 90)
    if side == "Left":
        accent_ring.translate(Base.Vector(sx - 33, 0, arc_height - 80))
    else:
        accent_ring.translate(Base.Vector(sx + 30, 0, arc_height - 80))

    obj_ar = doc.addObject("Part::Feature", f"AccentRing_{side}")
    obj_ar.Shape = accent_ring
    obj_ar.ViewObject.ShapeColor = accent_color

    # Ear cushion (foam ring)
    cushion_outer = Part.makeCylinder(43, 18)
    cushion_inner = Part.makeCylinder(28, 18)
    cushion = cushion_outer.cut(cushion_inner)
    cushion.rotate(Base.Vector(0,0,0), Base.Vector(0,1,0), 90)
    if side == "Left":
        cushion.translate(Base.Vector(sx - 4, 0, arc_height - 80))
    else:
        cushion.translate(Base.Vector(sx + 4, 0, arc_height - 80))

    obj_cushion = doc.addObject("Part::Feature", f"EarCushion_{side}")
    obj_cushion.Shape = cushion
    obj_cushion.ViewObject.ShapeColor = cushion_color

    # Swivel joint (connects slider to cup)
    swivel = Part.makeCylinder(10, 18)
    swivel.rotate(Base.Vector(0,0,0), Base.Vector(0,0,1), 90)
    swivel.translate(Base.Vector(sx - 9, 0, arc_height - 60))
    obj_swivel = doc.addObject("Part::Feature", f"Swivel_{side}")
    obj_swivel.Shape = swivel
    obj_swivel.ViewObject.ShapeColor = silver

# --- Control Buttons on Right Cup ---
btn_positions = [(arc_radius + 31, -20, arc_height - 68),
                 (arc_radius + 31, 0,  arc_height - 68),
                 (arc_radius + 31, 20, arc_height - 68)]
btn_labels = ["VolUp", "PlayPause", "VolDown"]
for i, (bx, by, bz) in enumerate(btn_positions):
    btn = Part.makeCylinder(4, 3)
    btn.rotate(Base.Vector(0,0,0), Base.Vector(0,1,0), 90)
    btn.translate(Base.Vector(bx, by, bz))
    obj_btn = doc.addObject("Part::Feature", f"Btn_{btn_labels[i]}")
    obj_btn.Shape = btn
    obj_btn.ViewObject.ShapeColor = mid_grey

# --- USB-C Port on Right Cup ---
usb = Part.makeBox(8, 3, 3)
usb.translate(Base.Vector(arc_radius + 30, -4, arc_height - 95))
obj_usb = doc.addObject("Part::Feature", "USBPort")
obj_usb.Shape = usb
obj_usb.ViewObject.ShapeColor = (0.3, 0.3, 0.32)

# --- 3.5mm Jack on Left Cup ---
jack = Part.makeCylinder(2.5, 8)
jack.rotate(Base.Vector(0,0,0), Base.Vector(0,1,0), 90)
jack.translate(Base.Vector(-arc_radius - 38, 0, arc_height - 95))
obj_jack = doc.addObject("Part::Feature", "AudioJack")
obj_jack.Shape = jack
obj_jack.ViewObject.ShapeColor = (0.3, 0.3, 0.32)

doc.recompute()
FreeCADGui.activeDocument().activeView().viewIsometric()
FreeCADGui.SendMsgToActiveView("ViewFit")

print("✅ Headphones loaded successfully!")
