"""Gera t400_antenna_cover.stl e t400_antenna_cover_orca.stl sem OpenSCAD.

Geometria do desenho em corte do usuário (16/12/2026), igual a t400_antenna_cover.scad.
Uso: python gen_stl.py   (precisa de manifold3d, trimesh e numpy)
"""
import math
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold

# --- parâmetros (mantenha iguais aos do .scad) ---
total_length = 81.0    # altura total, da base reta até o topo da cúpula
base_od = 15.6         # diâmetro externo na base
tip_od = 11.0          # diâmetro externo no início da cúpula
dome_h = 3.0           # altura da cúpula da ponta (desenho: cúpula baixa)

# furo interno, a partir da base: (diâmetro, comprimento)
bore_steps = [(11.3, 10.0),   # encaixe no colar
              (9.3, 7.0),     # degrau do meio
              (7.0, 58.0)]    # túnel da mola, topo a 75 mm; acima é maciço

fn = 128


def outer_profile():
    z_dome = total_length - dome_h
    r = tip_od / 2
    R = (r * r + dome_h * dome_h) / (2 * dome_h)   # raio da esfera da cúpula
    zc = total_length - R                          # centro da esfera
    pts = [(0, 0), (base_od / 2, 0), (r, z_dome)]
    a0 = math.atan2(z_dome - zc, r)
    n = 32
    for i in range(1, n + 1):
        a = a0 + (math.pi / 2 - a0) * i / n
        pts.append((R * math.cos(a), zc + R * math.sin(a)))
    pts[-1] = (0, total_length)
    return CrossSection([pts])


def inner_profile():
    pts = [(0, -1)]
    z = -1
    for d, h in bore_steps:
        pts.append((d / 2, z))
        z = (0 if z < 0 else z) + h
        pts.append((d / 2, z))
    pts.append((0, z))
    return CrossSection([pts])


def build():
    return Manifold.revolve(outer_profile() - inner_profile(), fn)


def to_trimesh(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3],
                           faces=np.asarray(mesh.tri_verts), process=True)


if __name__ == "__main__":
    here = Path(__file__).parent
    t = to_trimesh(build())
    t.export(here / "t400_antenna_cover.stl")
    t.export(here / "t400_antenna_cover_orca.stl")   # peça redonda: não precisa girar
    print("limites:", t.bounds.round(2).tolist(), "volume:", round(t.volume, 1),
          "fechado:", t.is_watertight)
