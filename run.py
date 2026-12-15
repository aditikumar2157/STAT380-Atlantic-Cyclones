from pathlib import Path
import subprocess, sys, hashlib
root=Path(__file__).resolve().parent
out=root/'output'
out.mkdir(exist_ok=True)
from snapshot import extract
extract(root/"raw.csv.gz")
with (out/'checks.txt').open('w') as f:
    subprocess.run([sys.executable,str(root/'analysis.py')],stdout=f,check=True)
subprocess.run([sys.executable,str(root/'report.py')],check=True)
print(out/'Atlantic_Cyclones.pdf')
