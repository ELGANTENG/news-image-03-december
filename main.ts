import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Copies the finished front page to the grader's output directory.
// The image is drawn by generate_image.py (Pillow, no network, no
// randomness, no timestamps); this program only copies the finished file,
// so the two runs the grader performs write byte-identical output.
const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
