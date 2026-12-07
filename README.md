# ESA SpOC-2 – Morphing Rovers

## Informacionet e projektit

- **Studentja:** Jola Shala
- **Universiteti:** Universiteti i Prishtinës
- **Fakulteti:** Fakulteti i Inxhinierisë Elektrike dhe Kompjuterike (FIEK)
- **Lënda:** Dizajni dhe Analiza e Algoritmeve (DAA)
- **Viti akademik:** 2026/2027

## 1. Përshkrimi i projektit

Ky projekt trajton problemin Morphing Rovers, pjesë e
Space Optimisation Competition (SpOC-2) të ESA-s.

Problemi konsiston në optimizimin e një roveri autonom,
i cili mund të ndryshojë formën e tij për t'u përshtatur
me terrene të ndryshme dhe për të mbledhur mostra.

Qëllimi është gjetja e një konfigurimi sa më efikas
duke optimizuar formën fizike dhe kontrolluesin neural
të roverit.

## 2. Objektivat

- Minimizimi i funksionit të fitness-it.
- Optimizimi i katër formave të roverit.
- Përmirësimi i kontrolluesit neural.
- Rritja e numrit të skenarëve të suksesshëm.
- Analiza dhe krahasimi i algoritmeve të optimizimit.
- Analiza e kompleksitetit kohor dhe hapësinor.

## 3. Karakteristikat e problemit

| Parametri | Vlera |
|---|---:|
| Numri i hartave | 6 |
| Skenarët për hartë | 5 |
| Numri total i skenarëve | 30 |
| Numri i formave | 4 |
| Dimensionet e një forme | 11 × 11 |
| Parametrat e formave | 484 |
| Parametrat e kontrolluesit neural | 18,649 |
| Numri total i parametrave | 19,133 |

## 4. Algoritmet dhe metodat e përdorura

Gjatë zhvillimit të projektit janë eksperimentuar
metoda të ndryshme të optimizimit:

- Gradient-based Optimization
- Local Search
- Adaptive Local Search
- Coordinate Search
- Structured Evolutionary Search
- Hybrid Block Search
- Failure-Guided Neural Optimization
- Balanced Coordinate Search

Metodat janë kombinuar me vlerësim paraprak të
kandidatëve dhe verifikim të zgjidhjeve më të mira
në të gjithë 30 skenarët.

## 5. Teknologjitë e përdorura

- Python
- NumPy
- PyTorch
- Torchvision
- Matplotlib
- ImageIO
- Jupyter Notebook
- Kaggle
- GitHub

## 6. Rezultatet eksperimentale

Sa më e vogël të jetë vlera e fitness-it,
aq më e mirë është zgjidhja.

| Hapi | Fitness |
|---|---:|
| 110 | 2.178241604 |
| 128 | 2.148460648 |
| 129 | 2.110914147 |
| 130 | 2.091334662 |
| 132 | 2.078087312 |
| 137 | 2.069183826 |
| 140 | 2.051962137 |
| 142 | 2.046526909 |
| 143 | 2.044472694 |

### Rezultati më i mirë aktual

- Fitness: **2.044472694**
- Skenarë të suksesshëm: **28/30**
- Norma e suksesit: **93.33%**
- Përmirësimi nga hapi 110: **6.15%**

Optimizimi është realizuar në mënyrë iterative,
duke ruajtur zgjidhjen më të mirë pas çdo përmirësimi.

## 7. Struktura e projektit

- `notebooks/` – Eksperimentet dhe implementimi.
- `morphing-rovers-daa-final.ipynb` – Notebook i projektit.

## 8. Burimet

- ESA SpOC-2:
  https://github.com/esa/SpOC2

- Kaggle Notebook:
  https://www.kaggle.com/code/jolashala/morphing-rovers-daa-final

## 9. Përfundimi

Projekti demonstron përdorimin e algoritmeve
heuristike dhe evolucionare për zgjidhjen e një
problemi kompleks optimizimi.

Rezultatet eksperimentale tregojnë se kombinimi
i metodave të kërkimit lokal, optimizimit të formave
dhe përshtatjes së kontrolluesit neural mund të
përmirësojë performancën e roverit në terrene
të ndryshme.
