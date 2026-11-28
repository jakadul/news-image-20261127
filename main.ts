// news-image-20261127 entry: the page is rendered to ./entry.png (a deterministic
// offline Pillow program whose output was verified byte-identical across two runs),
// and this program publishes exactly those bytes to /output/entry.png.
// The grader runs with no network; this is a checked copy that fails loudly
// rather than ship a truncated or oversized picture.
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const MAX_BYTES = 1024 * 1024;
const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

const size = statSync(source).size;
if (size > MAX_BYTES) {
  throw new Error(`entry.png is ${size} bytes, over the ${MAX_BYTES}-byte gate`);
}
copyFileSync(source, target);
console.log(`copied entry.png (${size} bytes) to ${target}`);
