"""Package the compiled Operit2 tools and offline Superpowers library."""
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parent
skills = root / 'skills'
documents = {}
for path in sorted(skills.rglob('*')):
    if path.is_file():
        name, file = path.relative_to(skills).as_posix().split('/', 1)
        documents.setdefault(name, {})[file] = path.read_bytes().decode('utf-8')

# A fixed CommonJS import avoids filesystem privileges and runtime path resolution.
module = 'exports.documents = ' + json.dumps(documents, ensure_ascii=False, indent=2) + ';\n'
(root / 'dist/library.js').write_text(module, encoding='utf-8')

output = root.parent / 'artifacts' / 'Superpowers.toolpkg'
output.parent.mkdir(exist_ok=True)
with ZipFile(output, 'w', compression=ZIP_DEFLATED) as package:
    for name in ('manifest.json', 'LICENSE', 'README.md', 'package.json', 'tsconfig.json', 'build.py',
                 'dist/main.js', 'dist/tools.js', 'dist/library.js'):
        package.write(root / name, name)
    for folder in ('src', 'skills'):
        for path in sorted((root / folder).rglob('*')):
            if path.is_file():
                package.write(path, path.relative_to(root).as_posix())
print(f'{output.name}: {len(documents)} skills, {output.stat().st_size} bytes')
