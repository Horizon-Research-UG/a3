````

# datei name - log 6

  

# aufbau

  

## 1 - bibliotheken laden

## 2 - syncro skill laden

## 3 - Globale Variablen

## 4 - main

## 5 - unterfunktionen

### 5.1 - startfunktion

### 5.2 - finde oder erstelle log datei

### 5.3 - update log datei

## 6 - main aufruf

  
  

## los gehts ##

  

## 1 - bibliotheken laden

import time

##########################

  
  
  
  
  
  
  
  
  
  

## 2 - syncro skill laden

### log path automatisch finden

def find(log_name: str):

    import os

    base_dir = os.path.dirname(os.path.abspath(__file__))  # aktuelles verzeichnis

    log_dir = os.path.join(base_dir, log_name.lower())

    if not os.path.exists(log_dir):

        os.makedirs(log_dir)

    return os.path.join(log_dir, log_name.lower() + ".log")

##########################

  
  
  
  
  

# 3 - Globale Variablen

log_name = "MeinLogger"

log_path = find(log_name)

##########################

  
  
  
  
  
  

# 4 - main

def main():

    startfunktion()

    print("ende - startfunktion()")

    find_or_create_log()

    print("ende - find_or_create_log()")

    update_log()

    print("ende - update_log")

    print("ende")

    time.sleep(1)

###########################

  
  
  
  
  
  
  

# 5 - unterfunktionen

  

# 5.1 - startfunktion

def startfunktion():

    print("🚀 Starte Programm...")

    time.sleep(1)

############################

  
  
  

# 5.2 - finde oder erstelle log datei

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

#############################

  
  
  
  
  

### 5.3 - update log datei

def update_log():

    """Funktion ermöglicht das tracken der summe der aufrufe"""

    print("🔄 Aktualisiere Log-Datei...")

    time.sleep(1)

    open(log_path, "a").write("Log aktualisiert!\n")

    print("✅ Log-Datei aktualisiert!")

    time.sleep(1)

#############################

  
  
  

#############################

  

# 6 - main aufruf

  

if __name__ == "__main__":

    main()

```