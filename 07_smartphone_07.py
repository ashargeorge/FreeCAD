import FreeCAD, Part, FreeCADGui
from FreeCAD import Base
import math

doc = FreeCAD.newDocument("Smartphone")

# --- Main Body ---
body = Part.makeBox(75, 8, 160)
body.translate(Base.Vector(0, 0, 0))
obj_body = doc.addObject("Part::Feature", "PhoneBody")
obj_body.Shape = body
obj_body.ViewObject.ShapeColor = (0.08, 0.08, 0.10)

# --- Screen Glass (front face) ---
screen_glass = Part.makeBox(69, 1, 148)
screen_glass.translate(Base.Vector(3, -1, 6))
obj_glass = doc.addObject("Part::Feature", "ScreenGlass")
obj_glass.Shape = screen_glass
obj_glass.ViewObject.ShapeColor = (0.05, 0.05, 0.15)
obj_glass.ViewObject.Transparency = 20

# --- Screen Display Area ---
display = Part.makeBox(65, 0.5, 135)
display.translate(Base.Vector(5, -0.5, 12))
obj_display = doc.addObject("Part::Feature", "DisplayArea")
obj_display.Shape = display
obj_display.ViewObject.ShapeColor = (0.1, 0.3, 0.6)
obj_display.ViewObject.Transparency = 10

# --- Notch / Dynamic Island ---
notch = Part.makeCylinder(8, 1)
notch.rotate(Base.Vector(0,0,0), Base.Vector(1,0,0), 90)
notch.translate(Base.Vector(37.5, -1, 150))
obj_notch = doc.addObject("Part::Feature", "DynamicIsland")
obj_notch.Shape = notch
obj_notch.ViewObject.ShapeColor = (0.02, 0.02, 0.02)

# --- Front Camera (small circle inside notch) ---
front_cam = Part.makeCylinder(3, 1)
front_cam.rotate(Base.Vector(0,0,0), Base.Vector(1,0,0), 90)
front_cam.translate(Base.Vector(37.5, -1.5, 150))
obj_fcam = doc.addObject("Part::Feature", "FrontCamera")
obj_fcam.Shape = front_cam
obj_fcam.ViewObject.ShapeColor = (0.15, 0.15, 0.4)

# --- Back Panel ---
back_panel = Part.makeBox(73, 1, 158)
back_panel.translate(Base.Vector(1, 8, 1))
obj_back = doc.addObject("Part::Feature", "BackPanel")
obj_back.Shape = back_panel
obj_back.ViewObject.ShapeColor = (0.12, 0.12, 0.14)

# --- Camera Module Housing ---
cam_housing = Part.makeBox(28, 4, 32)
cam_housing.translate(Base.Vector(6, 8, 118))
obj_cam_housing = doc.addObject("Part::Feature", "CameraHousing")
obj_cam_housing.Shape = cam_housing
obj_cam_housing.ViewObject.ShapeColor = (0.05, 0.05, 0.07)

# --- Camera Lenses (3 lenses) ---
lens_positions = [(14, 136), (26, 136), (14, 124)]
for i, (x, z) in enumerate(lens_positions):
    lens_outer = Part.makeCylinder(5.5, 3)
    lens_outer.rotate(Base.Vector(0,0,0), Base.Vector(1,0,0), 90)
    lens_outer.translate(Base.Vector(x, 12, z))
    obj_lo = doc.addObject("Part::Feature", f"LensRing_{i+1}")
    obj_lo.Shape = lens_outer
    obj_lo.ViewObject.ShapeColor = (0.25, 0.25, 0.27)

    lens_glass = Part.makeCylinder(4, 2)
    lens_glass.rotate(Base.Vector(0,0,0), Base.Vector(1,0,0), 90)
    lens_glass.translate(Base.Vector(x, 12, z))
    obj_lg = doc.addObject("Part::Feature", f"LensGlass_{i+1}")
    obj_lg.Shape = lens_glass
    obj_lg.ViewObject.ShapeColor = (0.1, 0.2, 0.5)
    obj_lg.ViewObject.Transparency = 15

# --- Flash ---
flash = Part.makeCylinder(3, 2)
flash.rotate(Base.Vector(0,0,0), Base.Vector(1,0,0), 90)
flash.translate(Base.Vector(26, 12, 124))
obj_flash = doc.addObject("Part::Feature", "Flash")
obj_flash.Shape = flash
obj_flash.ViewObject.ShapeColor = (1.0, 0.95, 0.7)

# --- Side Frame (aluminum band) ---
# Left side
left_frame = Part.makeBox(2, 8, 160)
left_frame.translate(Base.Vector(0, 0, 0))
obj_lf = doc.addObject("Part::Feature", "LeftFrame")
obj_lf.Shape = left_frame
obj_lf.ViewObject.ShapeColor = (0.75, 0.75, 0.78)

# Right side
right_frame = Part.makeBox(2, 8, 160)
right_frame.translate(Base.Vector(73, 0, 0))
obj_rf = doc.addObject("Part::Feature", "RightFrame")
obj_rf.Shape = right_frame
obj_rf.ViewObject.ShapeColor = (0.75, 0.75, 0.78)

# Top side
top_frame = Part.makeBox(75, 8, 2)
top_frame.translate(Base.Vector(0, 0, 158))
obj_tf = doc.addObject("Part::Feature", "TopFrame")
obj_tf.Shape = top_frame
obj_tf.ViewObject.ShapeColor = (0.75, 0.75, 0.78)

# Bottom side
bottom_frame = Part.makeBox(75, 8, 2)
bottom_frame.translate(Base.Vector(0, 0, 0))
obj_bf = doc.addObject("Part::Feature", "BottomFrame")
obj_bf.Shape = bottom_frame
obj_bf.ViewObject.ShapeColor = (0.75, 0.75, 0.78)

# --- Power Button (right side) ---
power_btn = Part.makeBox(3, 2, 22)
power_btn.translate(Base.Vector(73, 2, 100))
obj_pwr = doc.addObject("Part::Feature", "PowerButton")
obj_pwr.Shape = power_btn
obj_pwr.ViewObject.ShapeColor = (0.7, 0.7, 0.72)

# --- Volume Buttons (left side) ---
vol_up = Part.makeBox(3, 2, 18)
vol_up.translate(Base.Vector(-3, 2, 100))
obj_vu = doc.addObject("Part::Feature", "VolumeUp")
obj_vu.Shape = vol_up
obj_vu.ViewObject.ShapeColor = (0.7, 0.7, 0.72)

vol_down = Part.makeBox(3, 2, 18)
vol_down.translate(Base.Vector(-3, 2, 78))
obj_vd = doc.addObject("Part::Feature", "VolumeDown")
obj_vd.Shape = vol_down
obj_vd.ViewObject.ShapeColor = (0.7, 0.7, 0.72)

# --- Mute Switch ---
mute = Part.makeBox(3, 2, 10)
mute.translate(Base.Vector(-3, 2, 120))
obj_mute = doc.addObject("Part::Feature", "MuteSwitch")
obj_mute.Shape = mute
obj_mute.ViewObject.ShapeColor = (0.7, 0.7, 0.72)

# --- USB-C Port (bottom) ---
usb_outer = Part.makeBox(14, 4, 4)
usb_outer.translate(Base.Vector(30.5, 2, -2))
obj_usb = doc.addObject("Part::Feature", "USBPort")
obj_usb.Shape = usb_outer
obj_usb.ViewObject.ShapeColor = (0.3, 0.3, 0.32)

# --- Speaker Grille (bottom, small holes row) ---
for i in range(6):
    spk = Part.makeCylinder(1.2, 4)
    spk.rotate(Base.Vector(0,0,0), Base.Vector(1,0,0), 90)
    spk.translate(Base.Vector(52 + i * 3.5, 2, 5))
    obj_spk = doc.addObject("Part::Feature", f"SpeakerHole_{i+1}")
    obj_spk.Shape = spk
    obj_spk.ViewObject.ShapeColor = (0.15, 0.15, 0.15)

# --- Apple-style Logo on back ---
logo = Part.makeCylinder(8, 0.5)
logo.rotate(Base.Vector(0,0,0), Base.Vector(1,0,0), 90)
logo.translate(Base.Vector(37.5, 9, 75))
obj_logo = doc.addObject("Part::Feature", "BackLogo")
obj_logo.Shape = logo
obj_logo.ViewObject.ShapeColor = (0.55, 0.55, 0.58)

doc.recompute()
FreeCADGui.activeDocument().activeView().viewIsometric()
FreeCADGui.SendMsgToActiveView("ViewFit")

print("✅ Smartphone Body loaded successfully!")
