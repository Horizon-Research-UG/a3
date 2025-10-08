# 01 - imports
import time
import sys
import os

# Gehe ein Verzeichnis hoch (von live/ zu a3/)
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, parent_dir)

# Jetzt können wir mylogger als Paket importieren
try:
    import archiv.log_1 as logger
    logger.main()
    print("✅ Logger erfolgreich geladen!")
except ImportError as e:
    print(f"❌ Fehler beim Laden des Loggers: {e}")
    print("Versuche alternative Methode...")
    
    # Alternative: Direkt zum mylogger Ordner
    mylogger_path = os.path.join(parent_dir, 'mylogger')
    sys.path.insert(0, mylogger_path)
    import log_1
    log_1.main()
    print("✅ Logger mit alternativer Methode geladen!")

print("Main Modul durch")