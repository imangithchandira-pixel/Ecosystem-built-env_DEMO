import type { ImageMetadata } from 'astro';

// Every image in src/assets/img, keyed by its path relative to that folder ("f01-nest.jpg", "badges/badge-01.png").
const files = import.meta.glob<{ default: ImageMetadata }>('../assets/img/**/*.{jpg,png}', { eager: true });
const byName = new Map(Object.entries(files).map(([path, mod]) => [path.replace('../assets/img/', ''), mod.default]));

export function img(name: string): ImageMetadata {
  const meta = byName.get(name);
  if (!meta) throw new Error(`Image "${name}" not found in src/assets/img`);
  return meta;
}

export const YEAR = '2026';
export const pad2 = (n: number) => String(n).padStart(2, '0');

/** The nine fundamental badges, in their original colours. */
export const badgeName = (n: number) => `badges/badge-${pad2(n)}.png`;

/** Drawings on white: multiply-blended so they sit directly on the paper colour. */
export const ON_WHITE = new Set([
  'sustainability-wordcloud.jpg', 'ecosystem-globe.jpg', 'f01-birds-palace-drawing.jpg',
  'f02-wall-openings-drawing.png', 'f08-site-model.jpg', 'f08-site-plan.jpg',
]);

/** Crop focus for 4:3 index cards. */
export const FOCUS: Record<string, string> = {
  'framework-process.jpg': '50% 0%', 'skin-of-building.jpg': '50% 20%', 'f07-stilt-house-1.jpg': '50% 40%',
};

/** Responsive widths: smaller copies for phones/tablets; the source width is always the largest. */
// 320 serves the small side-by-side pictures in phone galleries and the three-up "other fundamentals".
const STEPS = [320, 480, 800, 1200];
export const widthsFor = (meta: ImageMetadata) => [...STEPS.filter((w) => meta.width > w * 1.15), meta.width];

/** Encoder quality. AVIF ~60 matches the old JPEG q84 copies by eye at a fraction of the size. */
export const AVIF_QUALITY = 60;
export const JPEG_QUALITY = 84;
