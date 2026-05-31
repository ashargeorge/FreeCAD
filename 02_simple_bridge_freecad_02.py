import FreeCAD, Part, FreeCADGui
from FreeCAD import Base

doc = FreeCAD.newDocument("SimpleBridge")

# --- River / Ground Base ---
river = Part.makeBox(20000, 6000, 200)
river.translate(Base.Vector(0, 0, 0))
obj_river = doc.addObject("Part::Feature", "River")
obj_river.Shape = river
obj_river.ViewObject.ShapeColor = (0.2, 0.5, 0.85)

ground_left = Part.makeBox(5000, 6000, 400)
ground_left.translate(Base.Vector(-5000, 0, 0))
obj_gl = doc.addObject("Part::Feature", "GroundLeft")
obj_gl.Shape = ground_left
obj_gl.ViewObject.ShapeColor = (0.55, 0.75, 0.45)

ground_right = Part.makeBox(5000, 6000, 400)
ground_right.translate(Base.Vector(20000, 0, 0))
obj_gr = doc.addObject("Part::Feature", "GroundRight")
obj_gr.Shape = ground_right
obj_gr.ViewObject.ShapeColor = (0.55, 0.75, 0.45)

# --- Bridge Deck ---
deck = Part.makeBox(20000, 4000, 400)
deck.translate(Base.Vector(0, 1000, 2800))
obj_deck = doc.addObject("Part::Feature", "BridgeDeck")
obj_deck.Shape = deck
obj_deck.ViewObject.ShapeColor = (0.75, 0.72, 0.68)

# --- Support Piers (4 piers) ---
pier_x_positions = [3500, 7500, 11500, 15500]
for i, x in enumerate(pier_x_positions):
    pier = Part.makeBox(800, 4000, 2800)
    pier.translate(Base.Vector(x, 1000, 200))
    obj_pier = doc.addObject("Part::Feature", f"Pier_{i+1}")
    obj_pier.Shape = pier
    obj_pier.ViewObject.ShapeColor = (0.65, 0.62, 0.58)

# --- Abutments (left and right ends) ---
abut_left = Part.makeBox(1000, 4000, 3200)
abut_left.translate(Base.Vector(-1000, 1000, 0))
obj_al = doc.addObject("Part::Feature", "AbutmentLeft")
obj_al.Shape = abut_left
obj_al.ViewObject.ShapeColor = (0.65, 0.62, 0.58)

abut_right = Part.makeBox(1000, 4000, 3200)
abut_right.translate(Base.Vector(20000, 1000, 0))
obj_ar = doc.addObject("Part::Feature", "AbutmentRight")
obj_ar.Shape = abut_right
obj_ar.ViewObject.ShapeColor = (0.65, 0.62, 0.58)

# --- Railing Posts (left side) ---
for i in range(21):
    post = Part.makeBox(100, 100, 1000)
    post.translate(Base.Vector(i * 1000, 1000, 3200))
    obj_post = doc.addObject("Part::Feature", f"PostLeft_{i+1}")
    obj_post.Shape = post
    obj_post.ViewObject.ShapeColor = (0.9, 0.9, 0.9)

# --- Railing Posts (right side) ---
for i in range(21):
    post = Part.makeBox(100, 100, 1000)
    post.translate(Base.Vector(i * 1000, 4900, 3200))
    obj_post = doc.addObject("Part::Feature", f"PostRight_{i+1}")
    obj_post.Shape = post
    obj_post.ViewObject.ShapeColor = (0.9, 0.9, 0.9)

# --- Handrail (left side) ---
rail_left = Part.makeBox(20000, 120, 120)
rail_left.translate(Base.Vector(0, 1000, 4100))
obj_rl = doc.addObject("Part::Feature", "RailLeft")
obj_rl.Shape = rail_left
obj_rl.ViewObject.ShapeColor = (0.8, 0.8, 0.8)

# --- Handrail (right side) ---
rail_right = Part.makeBox(20000, 120, 120)
rail_right.translate(Base.Vector(0, 4880, 4100))
obj_rr = doc.addObject("Part::Feature", "RailRight")
obj_rr.Shape = rail_right
obj_rr.ViewObject.ShapeColor = (0.8, 0.8, 0.8)

# --- Road Markings (center line) ---
for i in range(10):
    stripe = Part.makeBox(800, 120, 10)
    stripe.translate(Base.Vector(i * 2000 + 200, 1940, 3201))
    obj_stripe = doc.addObject("Part::Feature", f"Stripe_{i+1}")
    obj_stripe.Shape = stripe
    obj_stripe.ViewObject.ShapeColor = (1.0, 1.0, 0.0)

# --- Pier Footing Caps ---
for i, x in enumerate(pier_x_positions):
    cap = Part.makeBox(1200, 4400, 200)
    cap.translate(Base.Vector(x - 200, 800, 2600))
    obj_cap = doc.addObject("Part::Feature", f"PierCap_{i+1}")
    obj_cap.Shape = cap
    obj_cap.ViewObject.ShapeColor = (0.7, 0.67, 0.63)

doc.recompute()
FreeCADGui.activeDocument().activeView().viewIsometric()
FreeCADGui.SendMsgToActiveView("ViewFit")

print("✅ Simple Bridge loaded successfully!")
