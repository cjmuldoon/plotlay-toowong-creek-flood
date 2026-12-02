"""Recount the showcase's numbers from the study's own ASCII grids, separately from Plotlay's engine.

For each event: the area under water (depth over 0), the area deeper than 1 m, the deepest cell, the ARR 2019 hazard
class of every wet cell from depth and velocity (Australian Rainfall and Runoff 2019, Book 6, Chapter 7, Table
6.7.4), and the residential address points whose 1 m cell is wet. Needs numpy and pyproj.
  python check_counts.py <folder with the .asc files> <addresses csv: lat,lon>
"""
import sys, glob, os, csv
import numpy as np
from pyproj import Transformer

EVENTS = [('5% AEP', '05PC'), ('1% AEP', '01PC'), ('0.2% AEP', '0P20')]
# (DV limit, depth limit, velocity limit) for H1..H5; anything beyond H5 is H6
LIMITS = [(0.3, 0.3, 2.0), (0.6, 0.5, 2.0), (0.6, 1.2, 2.0), (1.0, 2.0, 2.0), (4.0, 4.0, 4.0)]


def read_asc(path):
    head = {}
    with open(path, 'r', encoding='latin-1') as f:
        for _ in range(6):
            k, v = f.readline().split()
            head[k.lower()] = float(v)
        data = np.loadtxt(f, dtype=np.float32)
    data[data == head['nodata_value']] = np.nan
    return head, data


def hazard(d, v):
    h = np.full(d.shape, 6, dtype=np.int8)
    dv = d * v
    for code in range(5, 0, -1):
        dl, dd, vl = LIMITS[code - 1]
        h[(dv <= dl) & (d <= dd) & (v <= vl)] = code
    return h


def main(folder, addresses):
    to_mga = Transformer.from_crs('EPSG:4283', 'EPSG:28356', always_xy=True)
    pts = []
    with open(addresses, newline='') as f:
        for r in csv.DictReader(f):
            pts.append((float(r['lon']), float(r['lat'])))
    xs, ys = to_mga.transform(*zip(*pts))
    for label, code in EVENTS:
        dpath = glob.glob(os.path.join(folder, f'*_{code}_*_d_Max*.asc'))[0]
        vpath = glob.glob(os.path.join(folder, f'*_{code}_*_V_Max*.asc'))[0]
        hd, d = read_asc(dpath)
        _, v = read_asc(vpath)
        cell = hd['cellsize']
        top = hd['yllcorner'] + hd['nrows'] * cell
        wet = d > 0
        hz = hazard(np.where(wet, d, 0), np.nan_to_num(v))
        c = np.floor((np.array(xs) - hd['xllcorner']) / cell).astype(int)
        r = np.floor((top - np.array(ys)) / cell).astype(int)
        inside = (c >= 0) & (r >= 0) & (c < d.shape[1]) & (r < d.shape[0])
        aw = np.zeros(len(pts), bool)
        aw[inside] = wet[r[inside], c[inside]]
        ah = hz[r[aw], c[aw]]
        print(f"{label}: {wet.sum() * cell * cell / 1e4:.1f} ha wet, {(d > 1).sum() * cell * cell / 1e4:.1f} ha over 1 m, deepest {np.nanmax(d):.2f} m, "
              f"{aw.sum()} residential address points wet, by hazard " + ', '.join(f"H{k} {(ah == k).sum()}" for k in range(1, 7)))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
