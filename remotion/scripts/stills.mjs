// 抽检查图：node scripts/stills.mjs '[["compId","名字",秒], ...]'  → out/stills/<名字>.jpg
import path from 'node:path';
import { rmSync, mkdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { linkOut } from './outdir.mjs';
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition } from '@remotion/renderer';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
linkOut(root);
const shots = JSON.parse(process.argv[2]);
const STILLS = process.env.STILLS_DIR || path.join(root, 'out/stills'); mkdirSync(STILLS, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.join(root, process.env.ENTRY || 'src/index.ts'), publicDir: process.env.PUBLIC_DIR || path.join(root, 'public') });
const comps = {};
try {
  for (const [id, name, t] of shots) {
    comps[id] ??= await selectComposition({ serveUrl, id, chromiumOptions: { gl: 'angle' } });
    await renderStill({ composition: comps[id], serveUrl, output: path.join(STILLS, name + '.jpg'), frame: Math.round(t * 30), imageFormat: 'jpeg', jpegQuality: 88, chromiumOptions: { gl: 'angle' } });
    console.log(name);
  }
} finally { rmSync(serveUrl, { recursive: true, force: true }); }
