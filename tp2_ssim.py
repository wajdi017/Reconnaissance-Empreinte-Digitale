import os
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageFilter, ImageOps
from skimage.metrics import structural_similarity as compare_ssim

# ── Dossier de sortie ─────────────────────────────────────────────────────────
os.makedirs("results", exist_ok=True)


# ── Partie 1 : Prétraitement ──────────────────────────────────────────────────
def preprocess(image_path: str) -> np.ndarray:
    """
    Prétraite une image d'empreinte digitale :
    - Niveaux de gris
    - Redimensionnement 300x300
    - Égalisation histogramme
    - Binarisation (seuil=128)
    - Extraction des contours
    """
    # Chargement + niveaux de gris
    img = Image.open(image_path).convert("L")

    # Redimensionnement
    img = img.resize((300, 300))

    # Égalisation de l'histogramme
    img = ImageOps.equalize(img)

    # Binarisation seuil = 128
    img = img.point(lambda p: 255 if p > 128 else 0)

    # Extraction des contours
    img = img.filter(ImageFilter.FIND_EDGES)

    # Conversion en tableau numpy
    return np.array(img)


# ── Partie 2 : Calcul SSIM ────────────────────────────────────────────────────
def compute_ssim(img1: np.ndarray, img2: np.ndarray) -> float:
    """
    Calcule la similarité structurelle entre deux images prétraitées.
    Retourne une valeur entre -1 et 1.
    """
    similarity = compare_ssim(img1, img2, data_range=255)
    return similarity


# ── Partie 3 : Décision ───────────────────────────────────────────────────────
SEUIL = 0.75

def decision(similarity: float) -> str:
    if similarity >= SEUIL:
        return "ACCEPTÉE"
    else:
        return "REJETÉE"


# ── Pipeline principal ────────────────────────────────────────────────────────
def match_fingerprints(path1: str, path2: str):

    # Prétraitement
    img1 = preprocess(path1)
    img2 = preprocess(path2)

    # Calcul SSIM
    score = compute_ssim(img1, img2)

    # Décision
    resultat = decision(score)

    # Affichage console
    print(f"Score SSIM     : {score:.4f}")
    print(f"Seuil          : {SEUIL}")
    print(f"Décision       : {resultat}")

    # ── Visualisation ─────────────────────────────────────────────────────────
    fig, axes = plt.subplots(1, 3, figsize=(14, 4))

    axes[0].imshow(img1, cmap="gray")
    axes[0].set_title("Empreinte 1\n(prétraitée)")
    axes[0].axis("off")

    axes[1].imshow(img2, cmap="gray")
    axes[1].set_title("Empreinte 2\n(prétraitée)")
    axes[1].axis("off")

    couleur = "green" if resultat == "ACCEPTÉE" else "red"
    axes[2].text(
        0.5, 0.6,
        f"SSIM = {score:.4f}",
        ha="center", va="center",
        fontsize=16,
        transform=axes[2].transAxes
    )
    axes[2].text(
        0.5, 0.35,
        resultat,
        ha="center", va="center",
        fontsize=22,
        fontweight="bold",
        color=couleur,
        transform=axes[2].transAxes
    )
    axes[2].set_title("Résultat")
    axes[2].axis("off")

    plt.suptitle("TP02 — Méthode SSIM : Reconnaissance d'empreinte", fontsize=13)
    plt.tight_layout()
    plt.savefig("results/ssim_resultat.png")
    plt.close()

    print("Image sauvegardée dans results/ssim_resultat.png")

    return score, resultat


# ── Lancement ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Modifie ces deux chemins selon tes images
    match_fingerprints("empreinte1.jpg", "empreinte2.jpg")