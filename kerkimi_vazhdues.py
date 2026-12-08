# =====================================================================
# MORPHING ROVERS - KERKIMI VAZHDUES (nga hapi 160)
# Fillon nga best_step160_candidate.npy dhe provon ndryshime te vogla.
# Pranon vetem kandidatet qe e ulin fitness-in ZYRTAR (30 skenare).
# Pas cdo permiresimi ruan .npy dhe zip-in backup.
# Ekzekutimi ne Kaggle:  !python kerkimi_vazhdues.py
# =====================================================================
import os, sys, json, time, glob, shutil, zipfile
import numpy as np

OUT = os.environ.get("OUT", "/kaggle/working")
WORK = os.environ.get("WORK", os.path.join(OUT, "morphing_rovers"))
MINUTA = float(os.environ.get("MINUTA", "120"))      # sa minuta te punoje
PROCESE = int(os.environ.get("PROCESE", str(os.cpu_count() or 4)))
SEED = int(os.environ.get("SEED", str(int(time.time()) % 100000)))
SCALE = float(os.environ.get("SCALE", "1.0"))  # madhesia e ndryshimeve
DRIFT = os.environ.get("DRIFT", "1") == "1"   # prano edhe kandidatet me fitness te barabarte (levizje neutrale)

BEST_NPY = os.path.join(OUT, "best_vazhdues.npy")
REPORT = os.path.join(OUT, "vazhdues_progress.json")
BACKUP = os.path.join(OUT, "ESA_VAZHDUES_SAFE.zip")


def rikthe_projektin():
    """Gjen ESA_STEP160_SAFE.zip (ose fajllat e shpaketuar) dhe i vendos ne WORK."""
    need = ["best_step160_candidate.npy", "morphing_kaggle.py", "data/coordinates.txt"]
    if all(os.path.exists(os.path.join(WORK, f)) for f in need):
        return
    os.makedirs(WORK, exist_ok=True)
    for z in glob.glob("/kaggle/input/**/*.zip", recursive=True) + glob.glob(os.path.join(OUT, "*.zip")):
        with zipfile.ZipFile(z) as zf:
            if all(f in zf.namelist() for f in need):
                zf.extractall(WORK); print("U rikthye nga:", z); return
    for p in glob.glob("/kaggle/input/**/best_step160_candidate.npy", recursive=True):
        d = os.path.dirname(p)
        if all(os.path.exists(os.path.join(d, f)) for f in need):
            shutil.copytree(d, WORK, dirs_exist_ok=True); print("U rikthye nga:", d); return
    raise SystemExit("Nuk u gjet ESA_STEP160_SAFE.zip! Shtoje si dataset ne Kaggle.")


# ---------------- Puna ne secilin proces ----------------
_udp = None
def _init():
    global _udp, esa, torch
    os.chdir(WORK); sys.path.insert(0, WORK)
    import torch as _t; _t.set_num_threads(1)
    import morphing_kaggle as _e
    globals()["torch"], globals()["esa"] = _t, _e
    _udp = _e.morphing_rover_UDP()

def vlereso(x):
    with torch.inference_mode():
        return float(_udp.fitness(x)[0])


# ---------------- Mutacionet ----------------
NB = 2 + 8 + 16 + 40 + 40 + 40          # numri i bias-eve
NW = 19133 - 484 - 7 - NB               # numri i peshave
OUT_W = 484 + NB + np.arange(NW - 80, NW)
OUT_B = 484 + np.arange(NB - 2, NB)

def mutacion(x, rng, lo, hi):
    y = x.copy()
    lloji = rng.integers(0, 4)
    if lloji == 0:      # disa qeliza te nje forme
        m = rng.integers(0, 4); k = rng.integers(1, 6)
        idx = m * 121 + rng.choice(121, k, replace=False)
        s = np.std(x[m*121:(m+1)*121]) + 1e-3
        y[idx] += rng.normal(0, 0.01*SCALE, k) * s
        emri = f"forma{m}_{k}qeliza"
    elif lloji == 1:    # shkallezim i vogel i nje forme
        m = rng.integers(0, 4); a = 1 + rng.normal(0, 0.003*SCALE)
        y[m*121:(m+1)*121] *= a
        emri = f"forma{m}_shkallezim"
    elif lloji == 2:    # shtresa dalese
        idx = np.concatenate([OUT_W, OUT_B]); k = rng.integers(1, 8)
        sel = rng.choice(idx, k, replace=False)
        y[sel] += rng.normal(0, 0.005*SCALE, k) * (np.abs(x[sel]) + 0.01)
        emri = f"dalja_{k}"
    else:               # pak pesha te rastit ne te gjithe rrjetin
        k = rng.integers(1, 20)
        sel = rng.choice(np.arange(484, 19133 - 7), k, replace=False)
        y[sel] += rng.normal(0, 0.01*SCALE, k) * (np.abs(x[sel]) + 0.01)
        emri = f"rrjeti_{k}"
    y[:-7] = np.clip(y[:-7], lo[:-7], hi[:-7])
    return y, emri


def ruaj(best, best_fit, histori):
    tmp = BEST_NPY + ".tmp.npy"; np.save(tmp, best); os.replace(tmp, BEST_NPY)
    with open(REPORT, "w") as f:
        json.dump({"start": 1.9969292879104614, "best": best_fit, "history": histori}, f, indent=2)
    tmpz = BACKUP + ".tmp"
    with zipfile.ZipFile(tmpz, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(BEST_NPY, "best_vazhdues.npy"); z.write(REPORT, "vazhdues_progress.json")
        z.write(os.path.join(WORK, "best_step160_candidate.npy"), "best_step160_candidate.npy")
        z.write(os.path.join(WORK, "morphing_kaggle.py"), "morphing_kaggle.py")
        for root, _, files in os.walk(os.path.join(WORK, "data")):
            for fn in files:
                p = os.path.join(root, fn); z.write(p, os.path.relpath(p, WORK))
    os.replace(tmpz, BACKUP)


if __name__ == "__main__":
    import multiprocessing as mp
    rikthe_projektin()
    _init()
    if not os.path.exists(BEST_NPY):
        gjetur = glob.glob("/kaggle/input/**/best_vazhdues.npy", recursive=True)
        if gjetur:
            shutil.copy2(gjetur[0], BEST_NPY); print("Vazhdon nga:", gjetur[0])
    lo, hi = map(np.asarray, _udp.get_bounds())
    start = BEST_NPY if os.path.exists(BEST_NPY) else os.path.join(WORK, "best_step160_candidate.npy")
    best = np.load(start, allow_pickle=False)
    best_fit = vlereso(best)
    print("=" * 60); print("FILLIMI:", start); print("FITNESS ZYRTAR:", best_fit)
    print("PROCESE:", PROCESE, "| MINUTA:", MINUTA, "| SEED:", SEED); print("=" * 60, flush=True)

    rng = np.random.default_rng(SEED); histori = []; t0 = time.time(); prova = 0
    with mp.get_context("spawn").Pool(PROCESE, initializer=_init) as pool:
        while time.time() - t0 < MINUTA * 60:
            kandidatet = [mutacion(best, rng, lo, hi) for _ in range(PROCESE)]
            fits = pool.map(vlereso, [c[0] for c in kandidatet])
            prova += len(fits)
            i = int(np.argmin(fits))
            if fits[i] < best_fit - 1e-7:
                best, best_fit = kandidatet[i][0], fits[i]
                histori.append({"prova": prova, "lloji": kandidatet[i][1], "fitness": best_fit})
                ruaj(best, best_fit, histori)
                print(f"*** REKORD I RI *** {best_fit:.9f} | {kandidatet[i][1]} | prova {prova}", flush=True)
            elif DRIFT and fits[i] <= best_fit:
                best = kandidatet[i][0]; ruaj(best, best_fit, histori)
            if prova % (PROCESE * 10) == 0:
                print(f"prova {prova} | me e mira {best_fit:.9f} | {(time.time()-t0)/60:.1f} min", flush=True)

    print("=" * 60); print("PERFUNDOI. FITNESS MA I MIRE:", best_fit)
    print("Fajlli:", BEST_NPY if histori else "(s'pati permiresim)"); print("=" * 60)
