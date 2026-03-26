"""
mini-budget SPEC test senaryolari
Ogrenci: Yiğit Bilge (251478059)
Proje: mini-budget
"""
import subprocess
import os
import shutil

# --- Yardimci Fonksiyon ---
def run_cmd(args):
    """Komutu calistir, stdout dondur."""
    # V1 guncellemesi: Artik solution_v1.py dosyasini test ediyor
    result = subprocess.run(
        ["python", "solution_v1.py"] + args,
        capture_output=True,
        text=True
    )
    return result.stdout.strip()

def setup_function():
    """Her testten once temiz baslangic saglar."""
    if os.path.exists(".minibudget"):
        shutil.rmtree(".minibudget")

# --- init testleri ---
def test_init_creates_directory():
    output = run_cmd(["init"])
    assert os.path.exists(".minibudget"), ".minibudget dizini olusturulmali"
    assert os.path.exists(".minibudget/ledger.dat"), "ledger.dat dosyasi olusturulmali"

def test_init_already_exists():
    run_cmd(["init"])
    output = run_cmd(["init"])
    assert "Already initialized" in output

# --- add testleri ---
def test_add_income_success():
    run_cmd(["init"])
    output = run_cmd(["add", "INCOME", "500.0", "Harclik"])
    assert "Added transaction #1" in output
    assert "INCOME" in output

def test_add_expense_success():
    run_cmd(["init"])
    run_cmd(["add", "INCOME", "500.0", "Harclik"])
    output = run_cmd(["add", "EXPENSE", "120.0", "Yemek"])
    assert "Added transaction #2" in output
    assert "EXPENSE" in output

def test_add_invalid_type():
    run_cmd(["init"])
    output = run_cmd(["add", "MAGIC", "100.0", "Test"])
    assert "Error: Type must be INCOME or EXPENSE" in output

# --- list testleri ---
def test_list_empty():
    run_cmd(["init"])
    output = run_cmd(["list"])
    assert "No transactions found" in output

def test_list_shows_transactions():
    run_cmd(["init"])
    run_cmd(["add", "INCOME", "500.0", "Harclik"])
    output = run_cmd(["list"])
    assert "500.0" in output
    assert "Harclik" in output

# --- summary testleri ---
def test_summary_calculates_correctly():
    run_cmd(["init"])
    run_cmd(["add", "INCOME", "500.0", "Harclik"])
    run_cmd(["add", "EXPENSE", "100.0", "Fatura"])
    output = run_cmd(["summary"])
    assert "Total Income: 500.0" in output
    assert "Total Expense: 100.0" in output
    assert "Net Balance: 400.0" in output

# --- hata testleri ---
def test_command_before_init():
    output = run_cmd(["add", "INCOME", "500.0", "Harclik"])
    assert "Not initialized" in output

def test_unknown_command():
    run_cmd(["init"])
    output = run_cmd(["uc"])
    assert "Unknown command" in output

def test_add_missing_args():
    run_cmd(["init"])
    output = run_cmd(["add", "INCOME", "500.0"])
    assert "Usage: python solution_v1.py add" in output
