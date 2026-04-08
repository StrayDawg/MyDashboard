import fs from "node:fs";
import path from "node:path";

const projectRoot = process.cwd();
const nodeModules = path.join(projectRoot, "node_modules");
const outDir = path.join(projectRoot, "static", "vendor", "syncfusion");

const candidateFiles = [
  {
    source: path.join(nodeModules, "@syncfusion", "ej2", "dist", "ej2.min.js"),
    target: path.join(outDir, "ej2.min.js"),
  },
  {
    source: path.join(nodeModules, "@syncfusion", "ej2", "material3.css"),
    target: path.join(outDir, "material3.css"),
  },
  {
    source: path.join(nodeModules, "@syncfusion", "ej2", "dist", "material3.css"),
    target: path.join(outDir, "material3.css"),
  },
];

function ensureDirectory(dirPath) {
  fs.mkdirSync(dirPath, { recursive: true });
}

function copyIfExists(source, target) {
  if (!fs.existsSync(source)) {
    return false;
  }

  ensureDirectory(path.dirname(target));
  fs.copyFileSync(source, target);
  return true;
}

function bundle() {
  ensureDirectory(outDir);

  const jsCopied = copyIfExists(candidateFiles[0].source, candidateFiles[0].target);
  if (!jsCopied) {
    throw new Error(`Syncfusion bundle not found at ${candidateFiles[0].source}`);
  }

  const cssCopied = copyIfExists(candidateFiles[1].source, candidateFiles[1].target)
    || copyIfExists(candidateFiles[2].source, candidateFiles[2].target);

  if (!cssCopied) {
    throw new Error("Syncfusion Material3 CSS file not found in expected paths.");
  }

  console.log("Syncfusion assets bundled to static/vendor/syncfusion");
}

bundle();
