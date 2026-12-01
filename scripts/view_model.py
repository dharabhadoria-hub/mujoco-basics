"""Open any MJCF model in the MuJoCo viewer.

Usage: python scripts/view_model.py models/inverted_pendulum.xml
"""
import sys

import mujoco
import mujoco.viewer

if len(sys.argv) != 2:
    raise SystemExit(__doc__)

model = mujoco.MjModel.from_xml_path(sys.argv[1])
data = mujoco.MjData(model)
mujoco.viewer.launch(model, data)  # blocking; close the window to exit
