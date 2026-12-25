import os
import sys
sys.path.insert(0, '../../molass-library')
sys.path.insert(0, '..')
from molass_benchmarks import get_version, PROTEINS5, OAGI_INTERPARTICLE, OA_INTERPARTICLE, CYTC_INTERPARTICLE, FOLDUNFOLD_CONTINUUM, FOLDUNFOLD_DISCRETE
print("Library version:", get_version())
print("PROTEINS5 path:", PROTEINS5)
print("OAGI_INTERPARTICLE path:", OAGI_INTERPARTICLE)
print("OA_INTERPARTICLE path:", OA_INTERPARTICLE)
print("CYTC_INTERPARTICLE path:", CYTC_INTERPARTICLE)
print("FOLDUNFOLD_CONTINUUM path:", FOLDUNFOLD_CONTINUUM)
print("FOLDUNFOLD_DISCRETE path:", FOLDUNFOLD_DISCRETE)

def test_oagi_interparticle_files():
    names = os.listdir(OAGI_INTERPARTICLE)
    dat = sorted(n for n in names if n.endswith('.dat'))
    assert len(dat) == 372
    assert dat[0] == "OAGI_INTERPARTICLE_00000.dat" and dat[-1] == "OAGI_INTERPARTICLE_00371.dat"
    assert "OAGI_INTERPARTICLE_UV.txt" in names

def test_oa_interparticle_files():
    names = os.listdir(OA_INTERPARTICLE)
    dat = sorted(n for n in names if n.endswith('.dat'))
    assert len(dat) == 360
    assert dat[0] == "OA_INTERPARTICLE_00000.dat" and dat[-1] == "OA_INTERPARTICLE_00359.dat"
    assert "OA_INTERPARTICLE_UV.txt" in names

def test_cytc_interparticle_files():
    names = os.listdir(CYTC_INTERPARTICLE)
    dat = sorted(n for n in names if n.endswith('.dat'))
    assert len(dat) == 1000
    assert dat[0] == "CYTC_INTERPARTICLE_00500.dat" and dat[-1] == "CYTC_INTERPARTICLE_01499.dat"     # the frame numbers of the source run
    assert "CYTC_INTERPARTICLE_UV.txt" in names
