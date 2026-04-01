# TP02 — Reconnaissance d'Empreinte Digitale

Travaux pratiques de biométrie et tatouage numérique.  
Ce projet implémente et compare quatre approches de reconnaissance d'empreintes digitales.

## Approches implémentées

| Méthode | Type | Fichier |
|---------|------|---------|
| ORB | Locale (points clés) | tp2_orb.py |
| FFT | Globale fréquentielle | tp2_fft.py |
| Gabor | Texture orientée | tp2_gabor.py |
| SSIM | Similarité structurelle | tp2_ssim.py |

## Prérequis

- Python 3.x
- Installer les dépendances :

```
pip install scikit-image numpy pillow matplotlib opencv-python
```

## Structure du projet

```
tp2/
├── tp2_ssim.py         # Méthode SSIM
├── tp2_orb.py          # Méthode ORB
├── tp2_fft.py          # Méthode FFT
├── tp2_gabor.py        # Méthode Gabor
├── empreinte1.jpg      # Image de référence (enrolled)
├── empreinte2.jpg      # Image à tester (probe)
└── results/            # Résultats générés automatiquement
```

## Lancer le projet

```
python tp2_ssim.py
```

## Méthode SSIM — Détail

### Principe

La méthode SSIM (Structural Similarity Index) mesure la similarité entre deux images selon trois critères :
- **Luminance** : comparaison de la brillance moyenne
- **Contraste** : comparaison de l'écart-type des intensités
- **Structure locale** : comparaison des motifs spatiaux

Valeurs retournées :
- `1.0` → images identiques
- `0.0` → aucune similarité
- `< 0` → très différentes

### Pipeline de prétraitement

1. Conversion en niveaux de gris
2. Redimensionnement (300×300 px)
3. Égalisation de l'histogramme
4. Binarisation (seuil = 128)
5. Extraction des contours (FIND_EDGES)

### Seuil de décision

| Score SSIM | Décision |
|------------|----------|
| ≥ 0.75 | ACCEPTÉE |
| < 0.75 | REJETÉE |

> Le seuil de 0.75 a été déterminé expérimentalement.  
> Il peut être ajusté selon la qualité des images utilisées.

## Images utilisées

- `empreinte1.jpg` : photo directe du doigt (smartphone)
- `empreinte2.jpg` : empreinte encre sur feuille blanche (crayon HB)

> Ces deux modes d'acquisition produisent des images visuellement différentes,
> ce qui illustre les limites de SSIM face aux variations d'acquisition.

## Résultats générés dans `results/`

| Fichier | Contenu |
|---------|---------|
| `ssim_resultat.png` | Les deux empreintes prétraitées + score SSIM + décision |

## Technologies utilisées

- [Pillow](https://pillow.readthedocs.io/) — prétraitement des images
- [scikit-image](https://scikit-image.org/) — calcul SSIM
- [NumPy](https://numpy.org/) — manipulation des tableaux
- [Matplotlib](https://matplotlib.org/) — visualisation et sauvegarde
