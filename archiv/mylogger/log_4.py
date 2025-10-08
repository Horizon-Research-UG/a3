# log 4
# geplantes Upgrade
## def wahrnehmenungsrate()

# bibliotheken
from importlib.resources import path
import time

# Globale Variablen
name = "log_4.txt"  # Log-Dateiname
call_counter = 0  # Zählt alle Aufrufe
file_call_frequency = {}  # Speichert Häufigkeit pro Aufruf


# funktionen
def start_message():
    
    print("_____________________________")
    print("")
    print("start_message")
    wr()

# funktionen 1
# der path wird automatisch gefunden
def find(name):
    import os
    base_dir = os.path.dirname(os.path.abspath(__file__))  # aktuelles verzeichnis
    log_dir = os.path.join(base_dir, name.lower())
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    return os.path.join(log_dir, path)

# Super einfache Wahrnehmungsrate - FUNKTIONIERT GARANTIERT!
def wr():
    """Wartezeit zwischen Schritten - einfach und zuverlässig"""
    import time
    global call_counter
    
    # Zähle jeden Aufruf
    if 'call_counter' not in globals():
        call_counter = 0
    call_counter += 1
    
    # Zeige Status
    print(f"⏱️ Schritt {call_counter} - Warte...")
    
    # Einfache Wartezeit (kann später angepasst werden)
    time.sleep(0.8)  # Nicht zu schnell, nicht zu langsam
    
    print("✅ Weiter!")
    return True

# Hauptprogramm
def main():
    print("🚀 Log_4 startet...")
    wr()
    
    start_message()
    wr()
    
    print("✅ start - log_4 - main")
    wr()
    
    print("🎯 Teste Wahrnehmungsrate mehrmals:")
    for i in range(3):
        print(f"Test {i+1}/3")
        wr()
    
    print("✅ Log_4 - Programm durch - ende")

# Programm starten
if __name__ == "__main__":
    main()