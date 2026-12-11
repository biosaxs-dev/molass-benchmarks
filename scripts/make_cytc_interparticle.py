"""
make_cytc_interparticle.py

CYTC_INTERPARTICLE is the measured data set 20200630_1 (cytochrome C, CytC_03uL_min_3sec_irr, 2000 frames with a UV file;
the frames 500-1499 of XR and UV are kept: with the whole run the long noisy baselines make the automatic mapping of the single
peak wrong, slope 0.54 instead of 0.97), the cytochrome C example of the legacy MOLASS paper (Yonezawa et al., Biophys. Physicobiol. 20, e200001 (2023), Figure 3):
a single narrow peak on long baselines with a concentration-dependent (interparticle) effect. Its files are named
CYTC_INTERPARTICLE_*.dat.

    py -3.14 -X utf8 make_cytc_interparticle.py
"""
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../molass-library')))
from molass import get_version

assert get_version() >= '1.4.1', "Incompatible molass version"

import numpy as np
from molass.Local import get_local_settings
from molass.Global.Options import set_molass_options
set_molass_options(flowchange='auto')
local_settings = get_local_settings()
DATA_ROOT_FOLDER = local_settings['DATA_ROOT_FOLDER']

DATA = os.path.join(DATA_ROOT_FOLDER, "20200630_1")
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, '..', 'molass_benchmarks', 'CYTC_INTERPARTICLE')

from molass.DataObjects import SecSaxsData as SSD
FRAMES = slice(500, 1500)       # frames of the source folder kept, for XR and UV alike (both are indexed 0-1999 in the run)
source = SSD(DATA)
frames = (slice(None), FRAMES)
ssd = source.copy(xr_slices=frames, uv_slices=frames)
if os.path.isdir(FOLDER):
    for name in os.listdir(FOLDER):
        os.remove(os.path.join(FOLDER, name))   # no stale files of an earlier, longer export
ssd.export(FOLDER, 'CYTC_INTERPARTICLE_', fmt='%.8e')

# the exported folder must hold the same data as the source (to the 8 digits written)
check_ssd = SSD(FOLDER)
for name in ("M", "E", "qv", "jv"):
    a, b = getattr(ssd.xr, name), getattr(check_ssd.xr, name)
    if name == "jv":
        a, b = a - a[0], b - b[0]       # the exported files are numbered from 0
    assert np.allclose(a, b, rtol=1e-6, atol=0), f"xr.{name} differs after the round trip"
assert np.allclose(ssd.uv.M, check_ssd.uv.M, rtol=1e-6, atol=1e-12), "uv.M differs after the round trip"
print("exported", FOLDER, "xr", check_ssd.xr.M.shape, "uv", check_ssd.uv.M.shape)
