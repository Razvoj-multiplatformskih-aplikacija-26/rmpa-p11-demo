import os, shutil

DEMO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SRC = os.path.join(DEMO, 'build_wasm')
DST = os.path.join(DEMO, 'build_wasm_bez_blink')

shutil.rmtree(DST, ignore_errors=True)
shutil.copytree(SRC, DST)
path = os.path.join(DST, 'flutter_bootstrap.js')
text = open(path, encoding='utf-8').read()
start = '_flutter.loader.load({\n'
assert text.count(start) == 1
text = text.replace(start, start + '  config: {wasmAllowList: {blink: false}, verboseBuildSelection: true},\n')
open(path, 'w', encoding='utf-8').write(text)
print(DST)
