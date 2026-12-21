"""Check the distribution without importing anything into the user's Operit installation."""
from pathlib import Path
import json, subprocess, tempfile, zipfile

root = Path(__file__).resolve().parent
artifact = root / 'artifacts/Superpowers.toolpkg'
assert artifact.is_file(), 'missing Superpowers.toolpkg'
with zipfile.ZipFile(artifact) as pkg, zipfile.ZipFile(root/'superpowers-v7.1.0.zip') as upstream, tempfile.TemporaryDirectory() as tmp:
    m = json.loads(pkg.read('manifest.json'))
    assert (m['schema_version'],m['api_version'],m['toolpkg_id']) == (1,'2.0.1','com.local.superpowers')
    assert m['subpackages'][0]['id'] == 'superpowers'
    for path in ('src/tools.ts','src/main.ts','tsconfig.json','build.py','README.md'):
        assert pkg.read(path)
    files = [p for p in upstream.namelist() if '/skills/' in p and not p.endswith('/')]
    for path in files + ['superpowers-7.1.0/LICENSE']:
        assert pkg.read(path.split('/',1)[1]) == upstream.read(path), path
    pkg.extractall(tmp)
    subprocess.run(['node','-e',r'''
const fs = require('node:fs'), assert = require('node:assert/strict');
const m = require('./manifest.json'), entry = './'+m.subpackages[0].entry;
assert.equal(require('./'+m.main).registerToolPkg(), true);
const meta = JSON.parse(fs.readFileSync(entry,'utf8').match(/\/\*\s*METADATA\s*([\s\S]+?)\*\//)[1]);
assert.equal(meta.name,'superpowers');
assert.deepEqual(meta.tools.map(t=>t.name).sort(), ['list_skills','load_skill']);
const {list_skills,load_skill} = require(entry);
const skills = list_skills();
assert.equal(skills.length,15);
assert.deepEqual(skills.map(s=>s.name).sort(),fs.readdirSync('skills').sort());
for(const {name,description} of skills){
  const skill = load_skill({name});
  assert.ok(description && skill.operit2.includes('superpowers:load_skill') && skill.operit2.includes('super_admin:terminal'));
  assert.equal(skill.content,fs.readFileSync(`skills/${name}/SKILL.md`,'utf8'));
  const files = fs.readdirSync('skills/'+name,{recursive:true}).filter(p=>p!=='SKILL.md'&&fs.statSync(`skills/${name}/${p}`).isFile());
  assert.deepEqual(skill.files.slice().sort(),files.sort());
  for(const file of files) assert.equal(load_skill({name,file}).content,fs.readFileSync(`skills/${name}/${file}`,'utf8'));
}
assert.equal(load_skill({name:'superpowers:systematic-debugging'}).name,'systematic-debugging');
assert.throws(()=>load_skill({name:'absent'}),/list_skills/);
assert.throws(()=>load_skill({name:'brainstorming', file:'../../LICENSE'}),/file/);
console.log('PASS: plugin entry, metadata, list/load for 15 skills and all attachments, Operit2 mapping, invalid inputs');
'''], cwd=tmp,timeout=12,check=True)
    print(f'PASS: {len(files)} upstream skill files + MIT license preserved; {artifact.name} ({artifact.stat().st_size} bytes)')
