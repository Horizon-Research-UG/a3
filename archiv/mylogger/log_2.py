# log

# bibliotheken

import time


# funktionen 1
# der path wird automatisch gefunden
def find(name):
    import os
    base_dir = os.path.dirname(os.path.abspath(__file__))  # aktuelles verzeichnis
    log_dir = os.path.join(base_dir, name.lower())
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    return os.path.join(log_dir, path)

# variablen 1

name = "log_2"
path = find(name)

# finde oder erselle log datei
def check_or_create_log():
    print("🔍 Prüfe/erstelle Log-Datei...")
    time.sleep(1)
    try:
        with open(path, "r") as f:
            print("✅ Log-Datei gefunden!")
            return True
    except FileNotFoundError:
        print("✗ Log-Datei nicht gefunden -> erstelle neue")
        with open(path, "w") as f:
            f.write(f"=== {name} ===\n")
            f.write("Log gestartet!\n")
            f.write("=" * 40 + "\n\n")
        return False


# main
def main():
    if check_or_create_log():
        print("✅ Log-Datei ist bereit!")
    else:
        print("✗ Log-Datei konnte nicht erstellt werden.")
    print("✅ log_2 main läuft!")
    time.sleep(1)
    print(f"Log-Datei Pfad: {path}")
    time.sleep(1)

if __name__ == "__main__":
    main()