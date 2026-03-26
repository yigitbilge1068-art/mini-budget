"""
mini-budget v1 — Gelistirilmis implementasyon
Ogrenci: Yiğit Bilge (251478059)

--- V1 GÖREV LİSTESİ (TASKS) ---
1. 'list' komutunu while döngüsü kullanarak implemente et.
2. ledger.dat dosyası boşsa, SPEC'te istendiği gibi "No transactions found." uyarısı ver.
3. Çıktı formatını güzelleştir: Liste ([]) kullanmak yasak olduğu için, dosyadaki '|' karakterlerini boşluklarla değiştirerek (replace ile) ekrana temiz yazdır.
--------------------------------
"""
import sys
import os

def initialize():
    """minibudget dizini ve bos ledger.dat dosyasini olusturur."""
    if os.path.exists(".minibudget"):
        return "Already initialized"
    os.mkdir(".minibudget")
    f = open(".minibudget/ledger.dat", "w")
    f.close()
    return "Initialized empty minibudget in .minibudget/"

def add_transaction(t_type, amount, category):
    """Yeni gelir veya gider ekler."""
    if not os.path.exists(".minibudget"):
        return "Not initialized. Run: python solution_v1.py init"
    
    if t_type != "INCOME" and t_type != "EXPENSE":
        return "Error: Type must be INCOME or EXPENSE"

    f = open(".minibudget/ledger.dat", "r")
    content = f.read()
    f.close()
    
    transaction_id = content.count("\n") + 1
    
    f = open(".minibudget/ledger.dat", "a")
    f.write(str(transaction_id) + "|" + t_type + "|" + str(amount) + "|" + category + "|2026-03-27\n")
    f.close()
    
    return "Added transaction #" + str(transaction_id) + ": " + t_type + " " + str(amount) + " for " + category

def list_transactions():
    """V1 YENİ ÖZELLİK: Dosyayı while döngüsü ile satır satır okur."""
    if not os.path.exists(".minibudget/ledger.dat"):
        return "Not initialized. Run: python solution_v1.py init"
    
    f = open(".minibudget/ledger.dat", "r")
    # Ilk satiri oku
    line = f.readline()
    
    # Eger ilk satir bossa dosya bostur (SPEC kurali)
    if not line:
        f.close()
        return "No transactions found."
    
    print("--- Islem Gecmisi ---")
    
    # While dongusu ile satirlari oku (Liste yasagi oldugu icin split kullanilmiyor)
    while line:
        # Satir sonundaki gizli enter karakterini temizle
        clean_line = line.strip()
        # Dik cizgileri ( | ) ekranda guzel gorunmesi icin tire ile degistir
        formatted_line = clean_line.replace("|", " - ")
        print(formatted_line)
        
        # Dongunun devam etmesi icin bir sonraki satiri oku
        line = f.readline()
        
    f.close()
    return "---------------------"

def show_not_implemented(command_name):
    return "Command '" + command_name + "' will be implemented in future weeks."

# --- Ana Program ---
if len(sys.argv) < 2:
    print("Usage: python solution_v1.py <command> [args]")
elif sys.argv[1] == "init":
    print(initialize())
elif sys.argv[1] == "add":
    if len(sys.argv) < 5:
        print("Usage: python solution_v1.py add <type> <amount> <category>")
    else:
        print(add_transaction(sys.argv[2], sys.argv[3], sys.argv[4]))
elif sys.argv[1] == "list":
    # V1'de yapilan guncelleme ile list komutu calistiriliyor
    print(list_transactions())
elif sys.argv[1] == "summary":
    print(show_not_implemented("summary"))
else:
    print("Unknown command: " + sys.argv[1])
