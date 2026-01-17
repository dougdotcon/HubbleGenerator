
import os
from pathlib import Path

files = [
    "tests/teste_16_9_completo.py",
    "tests/teste_classificador_rapido.py",
    "tests/teste_enhancement.py",
    "tests/teste_novo_cliente.py",
    "tests/teste_rapido.py",
    "tests/teste_sistema_inteligente.py",
    "tests/teste_sistema_padrao_16_9.py"
]

injection = """
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
"""

for file_rel in files:
    file_path = Path(file_rel)
    if not file_path.exists():
        print(f"Skipping {file_path}, not found.")
        continue

    print(f"Processing {file_path}...")
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Determine insertion point
    insert_idx = 0
    
    # Skip shebang
    if lines and lines[0].startswith("#!"):
        insert_idx += 1
    
    # Skip docstrings (simple heurisitc)
    if len(lines) > insert_idx and (lines[insert_idx].strip().startswith('"""') or lines[insert_idx].strip().startswith("'''")):
        insert_idx += 1
        while insert_idx < len(lines):
            line = lines[insert_idx].strip()
            if line.endswith('"""') or line.endswith("'''"):
                insert_idx += 1
                break
            insert_idx += 1
            
    # Check if already has sys.path
    content = "".join(lines)
    if "sys.path.insert" in content and "parent.parent" in content:
        print("Already updated.")
        continue

    # Insert
    new_lines = lines[:insert_idx] + [injection] + lines[insert_idx:]
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("Updated.")
