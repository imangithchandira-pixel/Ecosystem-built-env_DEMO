import { getCollection, type CollectionEntry } from 'astro:content';
import { pad2 } from './images';

export type Fundamental = CollectionEntry<'fundamentals'>['data'];

/** All nine fundamentals, in order. */
export async function getFundamentals(): Promise<Fundamental[]> {
  const all = (await getCollection('fundamentals')).map((e) => e.data).sort((a, b) => a.number - b.number);
  if (all.length !== 9 || all.some((f, i) => f.number !== i + 1)) {
    throw new Error('Expected fundamentals numbered 1–9 in src/content/fundamentals');
  }
  return all;
}

export const fundamentalUrl = (n: number) => `/fundamental-${pad2(n)}.html`;
