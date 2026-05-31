import FreeCAD, Part, FreeCADGui
from FreeCAD import Base

doc = FreeCAD.newDocument("ModernHouse")

# --- Foundation ---
foundation = Part.makeBox(12000, 8000, 300)
foundation.translate(Base.Vector(0, 0, 0))
obj_found = doc.addObject("Part::Feature", "Foundation")
obj_found.Shape = foundation
obj_found.ViewObject.ShapeColor = (0.6, 0.6, 0.6)

# --- Main Walls (hollow box via cut) ---
outer = Part.makeBox(12000, 8000, 3000)
outer.translate(Base.Vector(0, 0, 300))
inner = Part.makeBox(11600, 7600, 3000)
inner.translate(Base.Vector(200, 200, 300))
walls = outer.cut(inner)
obj_walls = doc.addObject("Part::Feature", "Walls")
obj_walls.Shape = walls
obj_walls.ViewObject.ShapeColor = (0.95, 0.92, 0.88)

# --- Flat Roof with Overhang ---
roof = Part.makeBox(12600, 8600, 300)
roof.translate(Base.Vector(-300, -300, 3300))
obj_roof = doc.addObject("Part::Feature", "Roof")
obj_roof.Shape = roof
obj_roof.ViewObject.ShapeColor = (0.25, 0.25, 0.25)

# --- Front Door ---
door = Part.makeBox(1000, 200, 2200)
door.translate(Base.Vector(5500, 0, 300))
obj_door = doc.addObject("Part::Feature", "FrontDoor")
obj_door.Shape = door
obj_door.ViewObject.ShapeColor = (0.4, 0.25, 0.1)

# --- Windows Front (3 windows) ---
win_positions = [1500, 3200, 8000]
for i, x in enumerate(win_positions):
    win = Part.makeBox(1400, 150, 1200)
    win.translate(Base.Vector(x, 0, 1400))
    obj_win = doc.addObject("Part::Feature", f"WindowFront_{i+1}")
    obj_win.Shape = win
    obj_win.ViewObject.ShapeColor = (0.6, 0.85, 1.0)
    obj_win.ViewObject.Transparency = 30

# --- Windows Side (2 windows) ---
side_win_positions = [1500, 4500]
for i, y in enumerate(side_win_positions):
    win = Part.makeBox(150, 1400, 1200)
    win.translate(Base.Vector(11850, y, 1400))
    obj_win = doc.addObject("Part::Feature", f"WindowSide_{i+1}")
    obj_win.Shape = win
    obj_win.ViewObject.ShapeColor = (0.6, 0.85, 1.0)
    obj_win.ViewObject.Transparency = 30

# --- Garage Door ---
garage = Part.makeBox(3000, 200, 2400)
garage.translate(Base.Vector(8500, 0, 300))
obj_garage = doc.addObject("Part::Feature", "GarageDoor")
obj_garage.Shape = garage
obj_garage.ViewObject.ShapeColor = (0.7, 0.7, 0.7)

# --- Driveway ---
driveway = Part.makeBox(3200, 3000, 50)
driveway.translate(Base.Vector(8400, -3000, 250))
obj_drive = doc.addObject("Part::Feature", "Driveway")
obj_drive.Shape = driveway
obj_drive.ViewObject.ShapeColor = (0.5, 0.5, 0.5)

# --- Ground Slab ---
ground = Part.makeBox(16000, 14000, 50)
ground.translate(Base.Vector(-2000, -4000, 0))
obj_ground = doc.addObject("Part::Feature", "Ground")
obj_ground.Shape = ground
obj_ground.ViewObject.ShapeColor = (0.55, 0.75, 0.45)

# --- Chimney ---
chimney = Part.makeBox(600, 600, 1200)
chimney.translate(Base.Vector(2000, 3000, 3300))
obj_chimney = doc.addObject("Part::Feature", "Chimney")
obj_chimney.Shape = chimney
obj_chimney.ViewObject.ShapeColor = (0.6, 0.3, 0.2)

# --- Entrance Step ---
step1 = Part.makeBox(1400, 400, 150)
step1.translate(Base.Vector(5300, -400, 300))
obj_step1 = doc.addObject("Part::Feature", "Step1")
obj_step1.Shape = step1
obj_step1.ViewObject.ShapeColor = (0.7, 0.7, 0.65)

step2 = Part.makeBox(1200, 300, 150)
step2.translate(Base.Vector(5400, -700, 150))
obj_step2 = doc.addObject("Part::Feature", "Step2")
obj_step2.Shape = step2
obj_step2.ViewObject.ShapeColor = (0.7, 0.7, 0.65)

doc.recompute()
FreeCADGui.activeDocument().activeView().viewIsometric()
FreeCADGui.SendMsgToActiveView("ViewFit")

print("✅ Modern House loaded successfully!")
