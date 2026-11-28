import { defineConfig, type Plugin } from 'vite';
import tailwindcss from '@tailwindcss/vite';
import path from 'path';

/**
 * Full page reload when any Django template HTML changes.
 * Templates are not in Vite's module graph, so we watch them explicitly
 * and push a full-reload over the HMR websocket.
 */
function djangoTemplatesFullReload(): Plugin {
  const templatesDir = path.resolve(__dirname, 'templates');
  return {
    name: 'django-templates-full-reload',
    configureServer(server) {
      server.watcher.add(templatesDir);

      const reload = (file: string) => {
        if (!file.startsWith(templatesDir) || !file.endsWith('.html')) {
          return;
        }
        server.config.logger.info(
          `django template change → full reload (${path.relative(templatesDir, file)})`,
        );
        // Do NOT pass a .html path. Vite's client only reloads those when
        // location.pathname matches (MPA static HTML). Django URLs never match
        // template filesystem paths, so the browser would ignore the event.
        server.ws.send({ type: 'full-reload' });
      };

      server.watcher.on('add', reload);
      server.watcher.on('change', reload);
      server.watcher.on('unlink', reload);
    },
  };
}

export default defineConfig({
  plugins: [
    tailwindcss(),
    djangoTemplatesFullReload(),
  ],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './assets/javascript'),
      // this may not be needed anymore, but leaving it shouldn't hurt
      'use-sync-external-store/shim': path.resolve(__dirname, './node_modules/use-sync-external-store/shim'),
    },
  },
  base: '/static/', // Should match Django's STATIC_URL
  build: {
    manifest: true, // The manifest.json file is needed for django-vite
    outDir: path.resolve(__dirname, './static'), // Output directory for production build
    emptyOutDir: false, // Preserve the outDir to not clobber Django's other files.
    rolldownOptions: {
      input: {
        'site-base-css': path.resolve(__dirname, './assets/styles/site-base.css'),
        'site-tailwind-css': path.resolve(__dirname, './assets/styles/site-tailwind.css'),
        'wa-critical-css': path.resolve(__dirname, './assets/styles/wa/critical.css'),
        'site': path.resolve(__dirname, './assets/javascript/site.js'),
        'app': path.resolve(__dirname, './assets/javascript/app.js'),
        'wa-base': path.resolve(__dirname, './assets/javascript/wa-base.js'),
        'wa-app': path.resolve(__dirname, './assets/javascript/wa-app.js'),
        'wa-auth': path.resolve(__dirname, './assets/javascript/wa-auth.js'),
        'trip-map': path.resolve(__dirname, './assets/javascript/trip-map.js'),
        'trip-reserve': path.resolve(__dirname, './assets/javascript/trip-reserve.js'),

      },

      output: {
        // Output JS bundles to js/ directory with -bundle suffix
        entryFileNames: `js/[name]-bundle.js`,
        // For shared chunks, keep hash for cache busting
        chunkFileNames: `js/[name]-[hash].js`,
        // For CSS and other assets
        assetFileNames: (assetInfo) => {
          if (assetInfo.name && assetInfo.name.endsWith('.css')) {
            // Try to name CSS files like css/[entry_name].css, removing potential hash
            let baseName = path.basename(assetInfo.name, '.css');
            const hashPattern = /\.[0-9a-fA-F]{8}$/;
            baseName = baseName.replace(hashPattern, '');
            return `css/${baseName}.css`;
          }
          // Default for other assets (fonts, images, etc.)
          return `assets/[name]-[hash][extname]`;
        },
      },
    },
  },
  server: {
    host: '0.0.0.0', // Listen on all interfaces for Docker
    port: parseInt(process.env.DJANGO_VITE_PORT || '5173'), // Default Vite dev server port, must match DJANGO_VITE settings
    strictPort: true, // Vite will exit if the port is already in use
    allowedHosts: ['vite', 'localhost', '127.0.0.1'],
    hmr: {
      protocol: 'ws',
      host: 'localhost',
      port: 5173,
      clientPort: 5173,
      path: '/hmr',
    },
    // Ignore large directories to avoid exhausting system-wide inotify watchers limit
    // when running multiple Vite instances in parallel (e.g., in multiple git worktrees)
    watch: {
      // Docker bind-mounts can miss inotify events; polling keeps templates reliable.
      usePolling: true,
      interval: 300,
      ignored: ['**/.venv/**', '**/node_modules/**', '**/.git/**'],
    },
  },
});
