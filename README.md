# MULTIMEDIA-COMPRESSOR

Application Python destinée à comparer des techniques de compression et de décompression multimédias.

## Techniques prévues
- Zstandard, Zlib et Lzip : compression générale / sans perte
- AVIF et DjVu : image et document
- WMA, DTS et E-AC-3 : audio
- VP8 : vidéo

## Mesures prévues
- Taille avant et après traitement
- Temps de compression et de décompression
- Images : SSIM, MSE et PSNR
- Audio : MSE, MAE et PSNR
- Enregistrement des résultats dans des fichiers `.bin` lorsque le format le permet

## Lancer l'interface
Dans le terminal, depuis le dossier du projet :

```bash
python main.py
```

## Installer les dépendances
```bash
python -m pip install -r requirements.txt
```

## Organisation
- `interface/` : écrans de l'application
- `techniques/` : modules de compression et décompression
- `evaluation/` : mesures de qualité et de performance
- `fichiers_bin/` : fichiers de résultats binaires
- `captures/` : captures d'écran du projet

**Note :** cette archive est la base initiale du projet. Les algorithmes et les traitements de chaque format seront implémentés et validés progressivement.
