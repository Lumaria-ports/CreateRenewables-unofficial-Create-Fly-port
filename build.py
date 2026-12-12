"""Zip each pack into build/: a .jar for the mods folder and a .zip for a world's datapacks folder."""
import pathlib, zipfile

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / 'build'
OUT.mkdir(exist_ok=True)
for name in ('create-stones', 'create-renewable-netherite'):
    pack = ROOT / name
    files = [p for p in sorted(pack.rglob('*')) if p.is_file()]
    for suffix in ('jar', 'zip'):
        target = OUT / f'{name}-26.3-2.0.1.{suffix}'
        with zipfile.ZipFile(target, 'w', zipfile.ZIP_DEFLATED) as z:
            for p in files:
                if suffix == 'jar' or p.name != 'fabric.mod.json':
                    z.write(p, p.relative_to(pack).as_posix())
            z.write(ROOT / 'LICENSE', 'LICENSE')
        print(target.relative_to(ROOT).as_posix())
