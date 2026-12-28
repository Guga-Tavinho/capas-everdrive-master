import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pause_patch as p;from pathlib import Path
o=Path(sys.argv[1]);o.mkdir(parents=True,exist_ok=True)
for f in sorted(Path(sys.argv[2]).iterdir()):
    r,m=p.aplicar(f.read_bytes(),menu=True)
    if r:(o/f'{f.stem} [pause].sms').write_bytes(r)
