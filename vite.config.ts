import { defineConfig } from 'vite-plus';

export default defineConfig({
	// Run `vp config` once per clone to enable the pre-commit hook.
	// Don't add it as a `prepare` script: it breaks installs from GitHub.
	staged: {
		'*': 'vp check --fix',
	},
	lint: {
		rules: {
			'vite-plus/prefer-vite-plus-imports': 'error',
			'vite-plus/vitest-matcher-types': 'error',
		},
		jsPlugins: [{ name: 'vite-plus', specifier: 'vite-plus/oxlint-plugin' }],
		options: { typeAware: true, typeCheck: true },
	},
	fmt: {
		printWidth: 100,
		quoteProps: 'consistent',
		singleQuote: true,
		sortImports: { newlinesBetween: false },
		sortPackageJson: { sortScripts: true },
		trailingComma: 'all',
		useTabs: true,
	},
});
