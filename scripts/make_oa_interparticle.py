"""
make_oa_interparticle.py

OA_INTERPARTICLE is the measured data set 20180526/OA (ovalbumin alone), the run of one protein measured with OAGI_INTERPARTICLE
(20180526/OAGI) and SAMPLE3 of molass_data (20180526/GI). The analysis output folders of the source are not included.
Its files are named OA_INTERPARTICLE_*.dat.

    py -3.14 -X utf8 make_oa_interparticle.py
"""
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../molass-library')))
from molass import get_version

assert get_version() >= '1.2.4', "Incompatible molass version"

import numpy as np
from molass.Local import get_local_settings
from molass.Global.Options import set_molass_options
set_molass_options(flowchange='auto')
local_settings = get_local_settings()
DATA_ROOT_FOLDER = local_settings['DATA_ROOT_FOLDER']

DATA = os.path.join(DATA_ROOT_FOLDER, "20180526", "OA")
HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, '..', 'molass_benchmarks', 'OA_INTERPARTICLE')

from molass.DataObjects import SecSaxsData as SSD
ssd = SSD(DATA)
ssd.export(FOLDER, 'OA_INTERPARTICLE_', fmt='%.8e')

# the exported folder must hold the same data as the source (to the 8 digits written)
check_ssd = SSD(FOLDER)
for name in ("M", "E", "qv", "jv"):
    a, b = getattr(ssd.xr, name), getattr(check_ssd.xr, name)
    assert np.allclose(a, b, rtol=1e-6, atol=0), f"xr.{name} differs after the round trip"
assert np.allclose(ssd.uv.M, check_ssd.uv.M, rtol=1e-6, atol=1e-12), "uv.M differs after the round trip"
print("exported", FOLDER, "xr", check_ssd.xr.M.shape, "uv", check_ssd.uv.M.shape)
