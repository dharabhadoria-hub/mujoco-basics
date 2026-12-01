"""Convert a URDF to MJCF using MuJoCo's built-in URDF importer.

Usage: python urdf_conversion/urdf_to_mjcf.py urdf_conversion/furuta_pendulum.urdf out.xml

Note: URDFs that reference meshes need the mesh files next to the URDF
(or set <mujoco><compiler meshdir="..."/></mujoco> inside the URDF).
Unexpanded .xacro files must be run through `xacro` first.
"""
import sys

import mujoco

if len(sys.argv) != 3:
    raise SystemExit(__doc__)

model = mujoco.MjModel.from_xml_path(sys.argv[1])
mujoco.mj_saveLastXML(sys.argv[2], model)
print(f"Wrote {sys.argv[2]}  (nq={model.nq}, nbody={model.nbody})")
