import os
import subprocess
from datetime import datetime

# === CONFIGURAZIONE ===
BRANCH = "main"  # nome del branch principale (di solito "main")
COMMIT_MESSAGE = f"Aggiornamento automatico Render - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

def run_command(command):
    """Esegue un comando di sistema e mostra l’output in tempo reale."""
    process = subprocess.Popen(command, shell=True)
    process.communicate()

def update_render():
    print("🚀 Avvio aggiornamento su Render...\n")

    # 1️⃣ Aggiungi tutti i file modificati
    print("📦 Aggiungo i file modificati...")
    run_command("git add .")

    # 2️⃣ Crea un commit con timestamp
    print("📝 Creo il commit...")
    run_command(f'git commit -m "{COMMIT_MESSAGE}"')

    # 3️⃣ Invia su GitHub (Render farà il deploy automatico)
    print("⬆️ Invio le modifiche su GitHub...")
    run_command(f"git push origin {BRANCH}")

    print("\n✅ Aggiornamento completato! Render inizierà il deploy in pochi secondi.")

if __name__ == "__main__":
    update_render()
