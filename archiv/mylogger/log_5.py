# log 5

# bibliotheken
import time



# log path automatisch finden
def find(log_name: str):
    import os
    base_dir = os.path.dirname(os.path.abspath(__file__))  # aktuelles verzeichnis
    log_dir = os.path.join(base_dir, log_name.lower())
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    return os.path.join(log_dir, log_name.lower() + ".log")


# Globale Variablen
log_name = "MeinLogger"

log_path = find(log_name)



# main
def main():


    startfunktion()
    print("main zu find_or_create_log()")


    find_or_create_log()
    print("main zu update_log()")


    update_log()
    print("ende - update_log")


    print("ende")


    time.sleep(1)

def startfunktion():
    print("🚀 Starte Programm...")
    time.sleep(1)

def find_or_create_log():
    """Prüfe oder erstelle die Log-Datei"""
    print("🔍 Prüfe/erstelle Log-Datei...")
    time.sleep(1)
    try:
        with open(log_path, "r") as f:
            print("✅ Log-Datei gefunden!")
            return True
    except FileNotFoundError:
        print("✗ Log-Datei nicht gefunden -> erstelle neue")
        with open(log_path, "w") as f:
            f.write(f"=== {log_name} ===\n")
            f.write("Log gestartet!\n")
            f.write("=" * 40 + "\n\n")
        return False

def update_log():
    global log_name  # ← Sage Python: "Ich will die globale Variable ändern"
    open(log_path, "a").write("Log aktualisiert!\n")
    print("✅ Log-Datei aktualisiert!")
    time.sleep(1)



if __name__ == "__main__":
    main()
    
