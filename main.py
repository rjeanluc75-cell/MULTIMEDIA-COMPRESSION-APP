
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from techniques.zlib import compresser, decompresser


class MultimediaCompressorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MULTIMEDIA-COMPRESSOR")
        self.root.geometry("1000x700")
        self.root.minsize(850, 600)

        self.fichier = None
        self.resultat_compression = None
        self.fichier_bin = None

        self.creer_interface()

    def creer_interface(self):
        titre = ttk.Label(
            self.root,
            text="MULTIMEDIA-COMPRESSOR",
            font=("Arial", 22, "bold")
        )
        titre.pack(pady=15)

        ttk.Label(
            self.root,
            text="Plateforme de compression et décompression multimédia",
            font=("Arial", 11)
        ).pack()

        cadre = ttk.LabelFrame(
            self.root, text="Configuration", padding=15
        )
        cadre.pack(fill="x", padx=20, pady=15)

        ttk.Label(cadre, text="Type de fichier :").grid(
            row=0, column=0, sticky="w", pady=8
        )

        self.type_fichier = tk.StringVar(value="Texte / Document")

        ttk.Combobox(
            cadre,
            textvariable=self.type_fichier,
            values=["Image", "Audio", "Vidéo", "Texte / Document"],
            state="readonly",
            width=25
        ).grid(row=0, column=1, padx=10)

        ttk.Label(cadre, text="Technique :").grid(
            row=1, column=0, sticky="w", pady=8
        )

        self.technique = tk.StringVar(value="Zlib")

        ttk.Combobox(
            cadre,
            textvariable=self.technique,
            values=["Zlib"],
            state="readonly",
            width=25
        ).grid(row=1, column=1, padx=10)

        ttk.Button(
            cadre,
            text="Choisir un fichier",
            command=self.choisir_fichier
        ).grid(row=2, column=0, pady=12)

        self.label_fichier = ttk.Label(
            cadre, text="Aucun fichier sélectionné"
        )
        self.label_fichier.grid(row=2, column=1, sticky="w")

        actions = ttk.Frame(self.root)
        actions.pack(pady=10)

        ttk.Button(
            actions,
            text="COMPRESSER",
            command=self.lancer_compression
        ).pack(side="left", padx=10)

        ttk.Button(
            actions,
            text="DÉCOMPRESSER",
            command=self.lancer_decompression
        ).pack(side="left", padx=10)

        resultat = ttk.LabelFrame(
            self.root, text="Résultats du traitement", padding=15
        )
        resultat.pack(fill="both", expand=True, padx=20, pady=15)

        self.zone_resultat = tk.Text(
            resultat,
            height=18,
            font=("Consolas", 11),
            wrap="word"
        )
        self.zone_resultat.pack(fill="both", expand=True)

        ttk.Label(
            self.root,
            text="Projet académique MULTIMEDIA-COMPRESSOR",
            font=("Arial", 9)
        ).pack(pady=8)

    def choisir_fichier(self):
        chemin = filedialog.askopenfilename(
            title="Sélectionner un fichier"
        )

        if chemin:
            self.fichier = Path(chemin)
            self.label_fichier.config(text=self.fichier.name)
            self.zone_resultat.delete("1.0", tk.END)
            self.zone_resultat.insert(
                tk.END, f"Fichier sélectionné : {self.fichier}\n"
            )

    def lancer_compression(self):
        if not self.fichier:
            messagebox.showwarning(
                "Attention", "Sélectionnez d'abord un fichier."
            )
            return

        try:
            self.fichier_bin = (
                Path("fichiers_bin") /
                f"{self.fichier.stem}_zlib.bin"
            )

            resultat = compresser(
                self.fichier,
                self.fichier_bin
            )

            self.resultat_compression = resultat

            self.zone_resultat.delete("1.0", tk.END)
            self.zone_resultat.insert(
                tk.END,
                "========== COMPRESSION ZLIB ==========\n\n"
                f"Fichier original : {self.fichier.name}\n"
                f"Taille originale : {resultat['taille_originale']} octets\n"
                f"Taille compressée : {resultat['taille_compressee']} octets\n"
                f"Taux de compression : {resultat['taux_compression']:.2f} %\n"
                f"Temps de compression : {resultat['temps_compression']:.6f} secondes\n\n"
                f"Fichier BIN créé : {self.fichier_bin}\n"
            )

            messagebox.showinfo(
                "Succès", "Compression Zlib terminée !"
            )

        except Exception as erreur:
            messagebox.showerror("Erreur", str(erreur))

    def lancer_decompression(self):
        if not self.fichier_bin or not self.fichier_bin.exists():
            messagebox.showwarning(
                "Attention",
                "Effectuez d'abord une compression avec Zlib."
            )
            return

        try:
            sortie = (
                Path("resultats") /
                f"{self.fichier.stem}_decompresse{self.fichier.suffix}"
            )

            resultat = decompresser(
                self.fichier_bin, sortie
            )

            original = self.fichier.read_bytes()
            restaure = sortie.read_bytes()
            identique = original == restaure

            self.zone_resultat.insert(
                tk.END,
                "\n\n========== DÉCOMPRESSION ZLIB ==========\n\n"
                f"Taille compressée : {resultat['taille_compressee']} octets\n"
                f"Taille décompressée : {resultat['taille_decompressee']} octets\n"
                f"Temps de décompression : {resultat['temps_decompression']:.6f} secondes\n"
                f"Vérification du fichier : {'RÉUSSIE' if identique else 'ÉCHEC'}\n"
                f"Fichier restauré : {sortie}\n"
            )

            messagebox.showinfo(
                "Succès", "Décompression terminée !"
            )

        except Exception as erreur:
            messagebox.showerror("Erreur", str(erreur))


if __name__ == "__main__":
    fenetre = tk.Tk()
    application = MultimediaCompressorApp(fenetre)
    fenetre.mainloop()
