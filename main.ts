// news-image-20261206 — "Sum up 6 December's world news in one image".
// Copies the pre-rendered front page (entry.png, drawn by draw_news.py)
// to the output directory. Node 22, stdlib only, no network.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = new URL("./entry.png", import.meta.url).pathname;
const DEST = join(OUTPUT_DIR, "entry.png");

mkdirSync(OUTPUT_DIR, { recursive: true });

// Gate check: source must exist, be a real PNG, and fit the 1 MiB limit.
if (!existsSync(SRC)) {
  throw new Error(`missing source image: ${SRC}`);
}
const buf = readFileSync(SRC);
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!buf.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("source is not a PNG (bad magic bytes)");
}
if (buf.length > 1_048_576) {
  throw new Error(`source PNG too large: ${buf.length} bytes > 1 MiB`);
}

copyFileSync(SRC, DEST);

// Re-check the written copy.
const written = statSync(DEST);
if (written.size !== buf.length) {
  throw new Error(`output size mismatch: ${written.size} != ${buf.length}`);
}
console.log(`wrote ${DEST} (${written.size} bytes, PNG OK)`);
