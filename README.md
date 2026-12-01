# MuJoCo Basics

Small MuJoCo models and scripts from learning MJCF and simulation.

| Path | What |
|---|---|
| `models/inverted_pendulum.xml` | Pendulum on a pivot with a torque motor (±10 N·m) and a noisy encoder |
| `models/falling_box_with_force_site.xml` | Free-falling box with a `force_site` for applying external forces |
| `models/static_box_scene.xml` | Minimal scene: plane + static box |
| `models/go2_quadruped.xml` | Unitree Go2 body/legs (primitive geoms only, fixed base, no actuators) converted from URDF |
| `scripts/apply_external_force.py` | Drops the box and pushes it with −4 N in x between t = 3 s and 4 s (force applied at the site → wrench at the body) |
| `scripts/view_model.py` | Open any MJCF model in the viewer |
| `urdf_conversion/urdf_to_mjcf.py` | Convert a URDF to MJCF with MuJoCo's importer |
| `urdf_conversion/furuta_pendulum.urdf` | Furuta (rotary) pendulum URDF |

## Run
```bash
pip install -r requirements.txt
python scripts/view_model.py models/inverted_pendulum.xml
python scripts/apply_external_force.py
python urdf_conversion/urdf_to_mjcf.py urdf_conversion/furuta_pendulum.urdf furuta.xml
```
All models were checked to compile and simulate 2000 steps with MuJoCo 3.x.
