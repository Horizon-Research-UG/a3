# Brauchen wir für Zeit-Funktionen
import time
# Brauchen wir um herauszufinden, welche Datei uns aufruft
import inspect

# Name unserer Log-Datei
log_name = "MeinLogger"
log_path = "log.txt"

# Zähler für alle Aufrufe
call_counter = 0
# Dictionary um zu zählen, wie oft jede Datei uns aufruft
file_call_frequency = {}

def log_check():
    """Schaut ob Log-Datei existiert, wenn nicht wird sie erstellt"""
    try:
        # Versuche die Datei zu öffnen
        with open(log_path, "r") as f:
            print("✓ Log-Datei gefunden")
            return True
    except FileNotFoundError:
        # Datei nicht da -> erstelle sie neu
        print("✗ Log-Datei nicht gefunden -> erstelle neue")
        with open(log_path, "w") as f:
            f.write(f"=== {log_name} ===\n")
            f.write("Log gestartet!\n")
            f.write("=" * 40 + "\n\n")
        return False

def simple_log(message):
    """Eine einfache Log-Funktion - das ist alles was wir brauchen!"""
    global call_counter
    
    # Zähle einen Aufruf hoch
    call_counter += 1
    
    # Hole aktuelle Zeit und Datum
    now = time.strftime("%Y-%m-%d %H:%M:%S")
    
    # Finde heraus, welche Datei uns aufgerufen hat
    caller = inspect.stack()[1].filename.split("\\")[-1]  # Nur Dateiname
    
    # Zähle Aufrufe pro Datei
    if caller in file_call_frequency:
        file_call_frequency[caller] += 1
    else:
        file_call_frequency[caller] = 1
    
    # Schreibe alles in die Log-Datei (neue Einträge oben)
    try:
        # Lese alten Inhalt
        with open(log_path, "r") as f:
            old_content = f.read()
        
        # Schreibe neuen Eintrag + alten Inhalt
        with open(log_path, "w") as f:
            f.write(f"[{now}] Aufruf #{call_counter}\n")
            f.write(f"Von: {caller} (#{file_call_frequency[caller]}x)\n")
            f.write(f"Nachricht: {message}\n")
            f.write("-" * 40 + "\n")
            f.write(old_content)
    except:
        print("Fehler beim Schreiben ins Log!")

def main():
    """Hauptprogramm - startet alles"""
    print("🚀 Logger startet...")
    
    # Prüfe/erstelle Log-Datei
    log_check()
    
    # Teste den Logger
    simple_log("Logger erfolgreich gestartet!")
    simple_log("Das ist ein Test-Eintrag")
    
    print("✅ Logger fertig!")

# Starte das Programm nur wenn diese Datei direkt ausgeführt wird
if __name__ == "__main__":
    main()