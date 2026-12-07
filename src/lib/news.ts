import { getCollection, type CollectionEntry } from 'astro:content';
import { img } from './images';

export type NewsItem = CollectionEntry<'news'>['data'] & { id: string };

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

/** "2026-02" → "Feb 2026" */
export const monthLabel = (date: string) => `${MONTHS[Number(date.slice(5, 7)) - 1]} ${date.slice(0, 4)}`;

/** All news, newest file (highest number) first. Pictures are checked so a typo stops the build. */
export async function getNews(): Promise<NewsItem[]> {
  const all = (await getCollection('news'))
    .sort((a, b) => b.id.localeCompare(a.id, 'en', { numeric: true }))
    .map((e) => ({ ...e.data, id: e.id }));
  all.forEach((n) => n.image && img(n.image));
  return all;
}
