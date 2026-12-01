
import zlib
import time
from pathlib import Path


def compresser(fichier_entree, fichier_sortie):
    """Compresse un fichier avec Zlib et enregistre le résultat en .bin."""

    debut = time.perf_counter()

    fichier_entree = Path(fichier_entree)
    fichier_sortie = Path(fichier_sortie)

    donnees = fichier_entree.read_bytes()
    donnees_compressees = zlib.compress(donnees, level=9)

    fichier_sortie.parent.mkdir(parents=True, exist_ok=True)
    fichier_sortie.write_bytes(donnees_compressees)

    temps = time.perf_counter() - debut

    return {
        "taille_originale": len(donnees),
        "taille_compressee": len(donnees_compressees),
        "temps_compression": temps,
        "taux_compression": (
            100 * (1 - len(donnees_compressees) / len(donnees))
            if donnees else 0
        )
    }


def decompresser(fichier_entree, fichier_sortie):
    """Décompresse un fichier Zlib."""

    debut = time.perf_counter()

    donnees_compressees = Path(fichier_entree).read_bytes()
    donnees_originales = zlib.decompress(donnees_compressees)

    fichier_sortie = Path(fichier_sortie)
    fichier_sortie.parent.mkdir(parents=True, exist_ok=True)
    fichier_sortie.write_bytes(donnees_originales)

    temps = time.perf_counter() - debut

    return {
        "taille_compressee": len(donnees_compressees),
        "taille_decompressee": len(donnees_originales),
        "temps_decompression": temps
    }
