module.exports = {
  env: { browser: true, es2023: true },
  extends: ['eslint:recommended','plugin:react/recommended','plugin:@typescript-eslint/recommended','prettier'],
  plugins: ['@typescript-eslint','react'],
  rules: { 'no-console': 'warn' }
}
