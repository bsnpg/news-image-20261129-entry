// THE SUNDAY GLOBE — news-image-20261129 entrypoint.
//
// The finished front page ships in this repository as entry.png.
// This program copies those exact bytes to the output directory
// and does nothing else: no network, no subprocess, no drawing.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outputDir, { recursive: true });
copyFileSync(join(repoRoot, "entry.png"), join(outputDir, "entry.png"));
