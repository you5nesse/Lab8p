
import csv
from datetime import datetime


class BatchProcessor:

    def __init__(self, fichier_csv, fichier_log="journal.log"):
        self.fichier_csv = fichier_csv
        self.fichier_log = fichier_log
        self.csv_file = None
        self.log_file = None

    def __enter__(self):
        try:
            self.csv_file = open(
                self.fichier_csv, "r", encoding="utf-8", newline=""
            )

            self.log_file = open(
                self.fichier_log, "a", encoding="utf-8"
            )

            self.journaliser("Début du traitement")

            print("Fichiers ouverts avec succès.")

            return self

        except (OSError, UnicodeError) as e:
            self.fermer_fichiers()
            raise RuntimeError(
                f"Erreur lors de l'ouverture des fichiers : {e}"
            ) from e

    def journaliser(self, message):
        try:
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.log_file.write(f"[{date}] {message}\n")
            self.log_file.flush()

        except (OSError, UnicodeError) as e:
            raise RuntimeError(
                f"Erreur d'écriture dans le journal : {e}"
            ) from e

    # Traitement des opérations du fichier CSV
    def traiter(self):
        try:
            lecteur = csv.reader(self.csv_file)

            for numero, ligne in enumerate(lecteur, start=1):

                if not ligne:
                    continue

                operation = ligne[0]

                self.journaliser(
                    f"Début de l'opération {numero} : {operation}"
                )

                print(f"Traitement de l'opération : {operation}")

                self.journaliser(
                    f"Fin de l'opération {numero} : {operation}"
                )

        except (OSError, csv.Error, UnicodeError) as e:
            self.journaliser(f"Erreur de lecture : {e}")

            raise RuntimeError(
                f"Erreur pendant le traitement du CSV : {e}"
            ) from e

    # Fermeture des fichiers
    def fermer_fichiers(self):

        if self.csv_file is not None:
            self.csv_file.close()
            self.csv_file = None

        if self.log_file is not None:
            self.log_file.close()
            self.log_file = None

    # Sortie du gestionnaire de contexte
    def __exit__(self, exc_type, exc_value, traceback):

        try:
            if exc_type is None:
                self.journaliser("Fin du traitement avec succès")

            else:
                self.journaliser(
                    f"Traitement interrompu : {exc_value}"
                )

        finally:
            self.fermer_fichiers()
            print("Fichiers fermés.")

        return False


try:

    with BatchProcessor("operations.csv") as processeur:
        processeur.traiter()

except (RuntimeError, OSError) as e:
    print("Erreur :", e)



