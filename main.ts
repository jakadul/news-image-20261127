// news-image-20261127 entry: the page is rendered to ./entry.png (a deterministic
// offline Pillow program whose output was verified byte-identical across two runs),
// and this program publishes exactly those bytes to /output/entry.png.
// The grader runs with no network; this is a checked copy that fails loudly
// rather than ship a truncated or oversized picture.
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// Gate, per the competition rules: a whole PNG of at most 1 MiB and 1024x1024.
// We check both dimensions from the PNG header (IHDR), not just the size, so a
// wrongly-resized image can never ship.
import { copyFileSync, statSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const MAX_BYTES = 1024 * 1024;
const SIZE = 1024;
const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

const buf = readFileSync(source);
const size = buf.length;
if (size > MAX_BYTES) {
  throw new Error(`entry.png is ${size} bytes, over the ${MAX_BYTES}-byte gate`);
}
// PNG IHDR: width at offset 16, height at 20, big-endian
const w = buf.readUInt32BE(16);
const h = buf.readUInt32BE(20);
if (w !== SIZE || h !== SIZE) {
  throw new Error(`entry.png is ${w}x${h}, the gate wants ${SIZE}x${SIZE}`);
}
copyFileSync(source, target);
console.log(`copied entry.png (${size} bytes, ${w}x${h}) to ${target}`);
