import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

// Image fields hold a file name from src/assets/img (checked at build time by lib/images.ts).
const picture = z.object({ image: z.string(), caption: z.string() });

const fundamentals = defineCollection({
  loader: glob({ pattern: '*.json', base: './src/content/fundamentals' }),
  schema: z.object({
    number: z.number().int().min(1).max(9),
    title: z.string(),
    short: z.string(),
    description: z.string(),
    principles: z.array(z.string()).min(1),
    cover: z.string(),
    lead: z.array(picture).min(1),
    blocks: z.array(
      z.object({
        heading: z.string(),
        text: z.string(),
        aside: picture.optional(),
        rows: z.array(z.array(picture).min(1)),
      }),
    ),
    // `text` may contain <mark> for highlighted words.
    cascade: z.array(z.object({ stage: z.string(), text: z.string() })).optional(),
    practice: z.string().optional(),
    // Each source is a line of HTML (links allowed).
    sources: z.array(z.string()).optional(),
  }),
});

// News: one file per item. Files are shown highest number first (05-… above 04-…).
const news = defineCollection({
  loader: glob({ pattern: '*.json', base: './src/content/news' }),
  schema: z.object({
    // Month the news is about, as YYYY-MM (shown as "Feb 2026"). Leave out if unknown.
    date: z.string().regex(/^\d{4}-(0[1-9]|1[0-2])$/, 'date must look like 2026-02').optional(),
    kicker: z.string(),
    title: z.string(),
    text: z.string(),
    image: z.string().optional(),
    link: z.object({ href: z.string(), label: z.string() }).optional(),
  }),
});

export const collections = { fundamentals, news };
