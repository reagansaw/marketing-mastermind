// 成品不留在 repo：remotion/out 是一条捷径，真的位置是 ~/Downloads/marketing-mastermind-出片/
// 换电脑第一次出片时自动建好。旧的 out/ 里有东西就不动，只提醒。
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
export function linkOut(root) {
  const out = path.join(root, 'out');
  const real = path.join(os.homedir(), 'Downloads', 'marketing-mastermind-出片');
  const st = fs.lstatSync(out, { throwIfNoEntry: false });
  fs.mkdirSync(real, { recursive: true });
  if (st?.isSymbolicLink()) return;
  if (st) {
    if (fs.readdirSync(out).filter((f) => f !== '.DS_Store').length) { console.warn('remotion/out 里还有旧档，请先移去', real); return; }
    fs.rmSync(out, { recursive: true });
  }
  fs.symlinkSync(real, out);
}
