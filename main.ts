// Takes the finished meme image from meme.png (drawn by render-meme.py)
// and copies it byte-for-byte into entry.png for the scorer.
import { copyFileSync as copyFile, mkdirSync as makeDir } from "node:fs";
import { join as joinPath } from "node:path";

// Folder this script lives in, pulled straight from its module URL.
const here = new URL(".", import.meta.url).pathname;

const target = process.env.MAKEFUN_OUTPUT_DIR || "/output";
makeDir(target, { recursive: true });
copyFile(joinPath(here, "meme.png"), joinPath(target, "entry.png"));
