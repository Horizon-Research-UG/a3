# log


# Globale Variable (ist automatisch global, weil außerhalb von Funktionen)
name = "log_3.txt"

# Level 1

# startnachricht
def start_message():
    import time
    print("_____________________________")
    print("")
    print("log_3 - start_message")
    time.sleep(1)

# main ###############
def main():
    import time
    start_message()
    print("log_3 - main")
    time.sleep(1)
    print("gehe zu find_or_create_log()")
    time.sleep(1)
    find_or_create_log()
    print("log_3 - find_or_create_log durch - ende")
    time.sleep(1)
    print("gehe zu update_log()")
    time.sleep(1)
    update_log()
    print("log_3 - update_log durch - ende")
    end_message()


def find_or_create_log():
    import time
    print("log_3 - find_or_create_log - start")
    time.sleep(1)
    print("_____________________________")
    time.sleep(1)
    try:
        with open(name, "r") as f:
            print("✅ Log-Datei gefunden!")
            print(" weg 1 - ende")
            time.sleep(1)
            return True
    except FileNotFoundError:
        print("✗ Log-Datei nicht gefunden -> erstelle neue")
        with open(name, "w") as f:
            f.write(f"=== {name} ===\n")
            f.write("Log gestartet!\n")
            f.write("=" * 40 + "\n\n")
            print(" weg 2 - ende")
            time.sleep(1)
        return False
    print("try - ende")
    time.sleep(1)
    
def update_log():# funktion ermöglicht das tracken der summe der aufrufe
    import time
    global name  # ← Sage Python: "Ich will die globale Variable ändern"
    print("log_3 - update_log - start")
    time.sleep(1)
    print("_____________________________")
    time.sleep(1)
    open(name, "a").write("Log aktualisiert!\n")
    print("✅ Log-Datei aktualisiert!")
    time.sleep(1)

def end_message():
    import time
    print("log_3 - end_message")
    print("_____________________________")
    time.sleep(1)

# run main

if __name__ == "__main__":
    main()