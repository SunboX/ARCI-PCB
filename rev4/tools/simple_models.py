"""Simple 3D models of the key switch and the double encoder, made from boxes and cylinders.

For fit checks and pictures only. They replace the makers' own models, which must not be in this repository.
Main sizes: data sheets of TL3301 and EC11EBB24C03 and the footprints in this repository.
Unit mm, z = 0 is the board, x to the right, y up (KiCad footprint y with the sign changed).
The origin is the origin of the footprint: in KiCad use offset 0, scale 1, rotation 0.

Needs Python 3.12 with cadquery-ocp. Run: python simple_models.py OUTPUT_FOLDER
"""
import sys
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
from OCP.STEPCAFControl import STEPCAFControl_Writer
from OCP.STEPControl import STEPControl_AsIs
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDocStd import TDocStd_Document
from OCP.TDataStd import TDataStd_Name
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorType
from OCP.Quantity import Quantity_Color, Quantity_TypeOfColor

BLACK, STEEL, GOLD, GREY = (.08, .08, .09), (.72, .73, .75), (.85, .65, .2), (.35, .36, .38)


def box(x0, x1, y0, y1, z0, z1):
    return BRepPrimAPI_MakeBox(gp_Pnt(x0, y0, z0), gp_Pnt(x1, y1, z1)).Shape()


def cyl(x, y, d, z0, z1):
    return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, y, z0), gp_Dir(0, 0, 1)), d / 2, z1 - z0).Shape()


def save(name, parts, folder):
    doc = TDocStd_Document(TCollection_ExtendedString('MDTV-XCAF'))
    shapes = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    colors = XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
    for label, shape, color in parts:
        node = shapes.AddShape(shape, False)
        TDataStd_Name.Set_s(node, TCollection_ExtendedString(label))
        colors.SetColor(node, Quantity_Color(*color, Quantity_TypeOfColor.Quantity_TOC_RGB), XCAFDoc_ColorType.XCAFDoc_ColorGen)
    writer = STEPCAFControl_Writer()
    writer.Transfer(doc, STEPControl_AsIs)
    writer.Write(f'{folder}/{name}.step')


def switch():
    """TL3301, turned 90 degrees as in our footprint: the legs point up and down."""
    parts = [('BODY', box(-3, 3, -3, 3, .1, 3.5), BLACK),
             ('ACTUATOR', box(-1.4, 1.4, -1.4, 1.4, 3.5, 7.6), GREY)]
    for x in (-2.25, 2.25):
        for s in (-1, 1):
            y = sorted((s * 3, s * 5))
            parts.append(('LEG', box(x - .35, x + .35, *y, 0, .3), STEEL))
    return parts


def encoder():
    """EC11EBB24C03: outer shaft 15 and inner shaft 25 above the body, pins in the holes of the footprint."""
    x, y, top = 2.5, 7.5, 8
    parts = [('BODY', box(x - 5.85, x + 5.85, y - 6, y + 6, 0, top), STEEL),
             ('BUSHING', cyl(x, y, 7, top, top + 7), STEEL),
             ('OUTER_SHAFT', cyl(x, y, 6, top + 7, top + 15), STEEL),
             ('INNER_SHAFT', cyl(x, y, 3.5, top + 15, top + 25), STEEL)]
    pins = [(0, 0), (2.5, 0), (5, 0), (-.04, 17), (2.5, 17), (5.04, 17), (0, 14.5), (5, 14.5)]
    parts += [('PIN', box(a - .4, a + .4, b - .15, b + .15, -3.5, 1), GOLD) for a, b in pins]
    parts += [('TAB', box(a - .5, a + .5, y - 1, y + 1, -3.5, 1), STEEL) for a in (-3, 8)]
    return parts


if __name__ == '__main__':
    save('TL3301_simple', switch(), sys.argv[1])
    save('EC11EBB24C03_simple', encoder(), sys.argv[1])
