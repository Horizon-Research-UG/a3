# easy log.py

# bibliotheken
import time

def find(name):
    """Finde die Log-Datei automatisch"""
    import os
    base_dir = os.path.dirname(os.path.abspath(__file__))  # Aktuelles Verzeichnis
    log_dir = os.path.join(base_dir, log_name.lower())
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    return os.path.join(log_dir, log_path)

# variablen
log_name = "MeinLogger"
## log path automatisch finden
log_path = find(log_name)
log_path_hard = "logs/my_log.txt"

# start nachricht
def start_message():
    print("🚀 Starte Programm...")
    time.sleep(1)

def check_or_create_log():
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

def run_main():
    start_message()
    print("✅ easy log run_main läuft!")
    time.sleep(1)
    check_or_create_log()
    print("✅ easy log check_or_create_log läuft!")
    time.sleep(1)

if __name__ == "__main__":
    run_main()