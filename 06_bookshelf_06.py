import FreeCAD, Part, FreeCADGui
from FreeCAD import Base
import math

doc = FreeCAD.newDocument("Bookshelf")

# --- Dimensions ---
shelf_width = 900
shelf_depth = 300
shelf_thickness = 20
panel_thickness = 20
total_height = 1800
num_shelves = 5
shelf_spacing = (total_height - shelf_thickness) // num_shelves

wood_color = (0.72, 0.52, 0.30)
dark_wood = (0.45, 0.30, 0.15)
back_color = (0.65, 0.45, 0.25)

# --- Left Side Panel ---
left_panel = Part.makeBox(panel_thickness, shelf_depth, total_height)
left_panel.translate(Base.Vector(0, 0, 0))
obj_lp = doc.addObject("Part::Feature", "LeftPanel")
obj_lp.Shape = left_panel
obj_lp.ViewObject.ShapeColor = wood_color

# --- Right Side Panel ---
right_panel = Part.makeBox(panel_thickness, shelf_depth, total_height)
right_panel.translate(Base.Vector(shelf_width + panel_thickness, 0, 0))
obj_rp = doc.addObject("Part::Feature", "RightPanel")
obj_rp.Shape = right_panel
obj_rp.ViewObject.ShapeColor = wood_color

# --- Top Panel ---
top_panel = Part.makeBox(shelf_width + panel_thickness * 2, shelf_depth, shelf_thickness)
top_panel.translate(Base.Vector(0, 0, total_height - shelf_thickness))
obj_tp = doc.addObject("Part::Feature", "TopPanel")
obj_tp.Shape = top_panel
obj_tp.ViewObject.ShapeColor = wood_color

# --- Bottom Panel ---
bottom_panel = Part.makeBox(shelf_width + panel_thickness * 2, shelf_depth, shelf_thickness)
bottom_panel.translate(Base.Vector(0, 0, 0))
obj_bp = doc.addObject("Part::Feature", "BottomPanel")
obj_bp.Shape = bottom_panel
obj_bp.ViewObject.ShapeColor = wood_color

# --- Back Panel ---
back_panel = Part.makeBox(shelf_width + panel_thickness * 2, 10, total_height)
back_panel.translate(Base.Vector(0, shelf_depth - 10, 0))
obj_back = doc.addObject("Part::Feature", "BackPanel")
obj_back.Shape = back_panel
obj_back.ViewObject.ShapeColor = back_color

# --- Shelves ---
for i in range(1, num_shelves):
    z = i * shelf_spacing
    shelf = Part.makeBox(shelf_width, shelf_depth, shelf_thickness)
    shelf.translate(Base.Vector(panel_thickness, 0, z))
    obj_shelf = doc.addObject("Part::Feature", f"Shelf_{i}")
    obj_shelf.Shape = shelf
    obj_shelf.ViewObject.ShapeColor = wood_color

# --- Shelf Edge Strips (decorative front edge on each shelf) ---
for i in range(1, num_shelves):
    z = i * shelf_spacing
    edge = Part.makeBox(shelf_width, 8, shelf_thickness + 5)
    edge.translate(Base.Vector(panel_thickness, -8, z - 2))
    obj_edge = doc.addObject("Part::Feature", f"ShelfEdge_{i}")
    obj_edge.Shape = edge
    obj_edge.ViewObject.ShapeColor = dark_wood

# --- Plinth / Base Trim ---
plinth_front = Part.makeBox(shelf_width + panel_thickness * 2, 15, 60)
plinth_front.translate(Base.Vector(0, -15, 0))
obj_pf = doc.addObject("Part::Feature", "PlinthFront")
obj_pf.Shape = plinth_front
obj_pf.ViewObject.ShapeColor = dark_wood

plinth_left = Part.makeBox(15, shelf_depth, 60)
plinth_left.translate(Base.Vector(-15, 0, 0))
obj_pl = doc.addObject("Part::Feature", "PlinthLeft")
obj_pl.Shape = plinth_left
obj_pl.ViewObject.ShapeColor = dark_wood

plinth_right = Part.makeBox(15, shelf_depth, 60)
plinth_right.translate(Base.Vector(shelf_width + panel_thickness * 2, 0, 0))
obj_pr = doc.addObject("Part::Feature", "PlinthRight")
obj_pr.Shape = plinth_right
obj_pr.ViewObject.ShapeColor = dark_wood

# --- Crown Molding (top trim) ---
crown_front = Part.makeBox(shelf_width + panel_thickness * 2 + 30, 20, 30)
crown_front.translate(Base.Vector(-15, -20, total_height))
obj_cf = doc.addObject("Part::Feature", "CrownFront")
obj_cf.Shape = crown_front
obj_cf.ViewObject.ShapeColor = dark_wood

crown_left = Part.makeBox(20, shelf_depth + 20, 30)
crown_left.translate(Base.Vector(-20, -20, total_height))
obj_cl = doc.addObject("Part::Feature", "CrownLeft")
obj_cl.Shape = crown_left
obj_cl.ViewObject.ShapeColor = dark_wood

crown_right = Part.makeBox(20, shelf_depth + 20, 30)
crown_right.translate(Base.Vector(shelf_width + panel_thickness * 2, -20, total_height))
obj_cr = doc.addObject("Part::Feature", "CrownRight")
obj_cr.Shape = crown_right
obj_cr.ViewObject.ShapeColor = dark_wood

# --- Books on shelves (decorative blocks) ---
book_colors = [
    (0.8, 0.1, 0.1),
    (0.1, 0.4, 0.8),
    (0.1, 0.7, 0.2),
    (0.9, 0.6, 0.1),
    (0.6, 0.1, 0.7),
    (0.9, 0.3, 0.5),
    (0.2, 0.7, 0.7),
]

book_widths = [35, 28, 42, 30, 38, 25, 33, 40, 27, 36]

for shelf_i in range(1, num_shelves):
    z = shelf_i * shelf_spacing + shelf_thickness
    x = panel_thickness + 10
    for b, bw in enumerate(book_widths):
        if x + bw > shelf_width + panel_thickness - 10:
            break
        bh = 180 + (b % 3) * 30
        book = Part.makeBox(bw - 3, shelf_depth - 40, bh)
        book.translate(Base.Vector(x, 20, z))
        obj_book = doc.addObject("Part::Feature", f"Book_S{shelf_i}_B{b+1}")
        obj_book.Shape = book
        obj_book.ViewObject.ShapeColor = book_colors[b % len(book_colors)]

        # Book spine label strip
        spine = Part.makeBox(bw - 3, 3, bh)
        spine.translate(Base.Vector(x, 17, z))
        obj_spine = doc.addObject("Part::Feature", f"Spine_S{shelf_i}_B{b+1}")
        obj_spine.Shape = spine
        obj_spine.ViewObject.ShapeColor = (1.0, 1.0, 1.0)

        x += bw

# --- Decorative Object (small vase on top shelf) ---
vase_outer = Part.makeCylinder(25, 80)
vase_outer.translate(Base.Vector(shelf_width - 60, 80, total_height - shelf_thickness - 80))
vase_inner = Part.makeCylinder(20, 75)
vase_inner.translate(Base.Vector(shelf_width - 60, 80, total_height - shelf_thickness - 80))
vase = vase_outer.cut(vase_inner)
obj_vase = doc.addObject("Part::Feature", "DecorativeVase")
obj_vase.Shape = vase
obj_vase.ViewObject.ShapeColor = (0.85, 0.75, 0.5)

# --- Small Picture Frame on top ---
frame_outer = Part.makeBox(120, 10, 160)
frame_outer.translate(Base.Vector(panel_thickness + 20, 60, total_height - shelf_thickness - 160))
frame_inner = Part.makeBox(90, 10, 120)
frame_inner.translate(Base.Vector(panel_thickness + 35, 58, total_height - shelf_thickness - 140))
frame = frame_outer.cut(frame_inner)
obj_frame = doc.addObject("Part::Feature", "PictureFrame")
obj_frame.Shape = frame
obj_frame.ViewObject.ShapeColor = dark_wood

doc.recompute()
FreeCADGui.activeDocument().activeView().viewIsometric()
FreeCADGui.SendMsgToActiveView("ViewFit")

print("✅ Bookshelf loaded successfully!")
