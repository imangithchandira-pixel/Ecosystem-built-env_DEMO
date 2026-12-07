// @ts-check
import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://ecosystem-built-env-demo.vercel.app',
  // Pages are built as framework.html etc.; Vercel serves them at clean URLs (/framework)
  // and redirects old .html links there (cleanUrls in vercel.json).
  // CSS goes inline in each page so the first paint never waits on a stylesheet request.
  build: { format: 'file', inlineStylesheets: 'always' },
  trailingSlash: 'never',
  // Fetch the next page when a link is hovered or tapped, so navigation feels instant.
  prefetch: { prefetchAll: true, defaultStrategy: 'hover' },
  devToolbar: { enabled: false },
  // Never inline scripts or assets: the Content-Security-Policy (vercel.json) only allows files from this site.
  vite: { build: { assetsInlineLimit: 0 } },
});
