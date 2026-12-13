// One-off: turns extracted slideshow frames (PNG) into optimized WebP files,
// plus small thumbnails for the photo ribbons and the /photos wall.
// usage: node scripts/import-photos.mjs <framesDir> <outDir> <prefix>
import sharp from 'sharp';
import { readdir, mkdir } from 'node:fs/promises';
import path from 'node:path';

const [src, out, prefix] = process.argv.slice(2);
await mkdir(path.join(out, 'thumb'), { recursive: true });
const files = (await readdir(src)).filter((f) => f.endsWith('.png')).sort();
let i = 0;
for (const f of files) {
  i += 1;
  const name = `${prefix}-${String(i).padStart(3, '0')}.webp`;
  // the source GIF is dithered to 256 colours; a whisper of blur melts the speckle
  const base = sharp(path.join(src, f)).blur(0.35);
  await base.clone().webp({ quality: 80 }).toFile(path.join(out, name));
  await base.clone().resize({ width: 420 }).webp({ quality: 72 }).toFile(path.join(out, 'thumb', name));
}
console.log(`${files.length} photos -> ${out}`);
