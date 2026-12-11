import { readFileSync } from 'node:fs';

const bajtovi = readFileSync(new URL('./saberi.wasm', import.meta.url));
const { module, instance } = await WebAssembly.instantiate(bajtovi);
console.log('izvozi:', JSON.stringify(WebAssembly.Module.exports(module)));
console.log('uvozi:', JSON.stringify(WebAssembly.Module.imports(module)));
console.log('saberi(2, 3) =', instance.exports.saberi(2, 3));

const los = readFileSync(new URL('./saberi_los.wasm', import.meta.url));
console.log('validate(saberi_los.wasm) =', WebAssembly.validate(los));
try {
  await WebAssembly.compile(los);
} catch (e) {
  console.log(`${e.name}: ${e.message}`);
}

const dart = readFileSync(new URL('../build_wasm/main.dart.wasm', import.meta.url));
const dartModul = await WebAssembly.compile(dart);
const uvozi = WebAssembly.Module.imports(dartModul);
const poModulu = {};
for (const u of uvozi) poModulu[`${u.module}/${u.kind}`] = (poModulu[`${u.module}/${u.kind}`] ?? 0) + 1;
console.log(`main.dart.wasm: ${dart.length} B, uvoza ${uvozi.length}, izvoza ${WebAssembly.Module.exports(dartModul).length}`);
console.log('uvozi po modulu:', JSON.stringify(poModulu));
console.log('primeri uvoza:', uvozi.filter((u) => u.kind === 'function').slice(0, 4).map((u) => `${u.module}.${u.name}`).join(', '));
