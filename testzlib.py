
from pathlib import Path
from techniques.zlib import compresser, decompresser

# Création d'un fichier de test
fichier_original = Path("test_original.txt")
fichier_original.write_text(
    "MULTIMEDIA-COMPRESSOR : test de compression Zlib. " * 100,
    encoding="utf-8"
)

# Compression
resultat = compresser(
    "test_original.txt",
    "fichiers_bin/test_zlib.bin"
)

print("\n===== RÉSULTAT DE LA COMPRESSION =====")
print("Taille originale :", resultat["taille_originale"], "octets")
print("Taille compressée :", resultat["taille_compressee"], "octets")
print("Taux de compression :", round(resultat["taux_compression"], 2), "%")
print("Temps :", round(resultat["temps_compression"], 6), "secondes")

# Décompression
resultat_dec = decompresser(
    "fichiers_bin/test_zlib.bin",
    "test_decompresse.txt"
)

print("\n===== RÉSULTAT DE LA DÉCOMPRESSION =====")
print("Taille compressée :", resultat_dec["taille_compressee"], "octets")
print("Taille décompressée :", resultat_dec["taille_decompressee"], "octets")
print("Temps :", round(resultat_dec["temps_decompression"], 6), "secondes")

# Vérification
original = fichier_original.read_bytes()
decompresse = Path("test_decompresse.txt").read_bytes()

print("\nVérification :", "RÉUSSIE" if original == decompresse else "ÉCHEC")
