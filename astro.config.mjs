// @ts-check
import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://ecosystem-built-env-demo.vercel.app',
  // Pages are built as framework.html etc.; Vercel serves them at clean URLs (/framework)
  // and redirects old .html links there (cleanUrls in vercel.json).
  // The stylesheet stays a separate, cached file: inlining it painted text before the web font
  // arrived, so headings jumped when the font swapped in.
  build: { format: 'file', inlineStylesheets: 'never' },
  trailingSlash: 'never',
  // Fetch the next page when a link is hovered or tapped, so navigation feels instant.
  prefetch: { prefetchAll: true, defaultStrategy: 'hover' },
  devToolbar: { enabled: false },
  // Never inline scripts or assets: the Content-Security-Policy (vercel.json) only allows files from this site.
  vite: { build: { assetsInlineLimit: 0 } },
});
