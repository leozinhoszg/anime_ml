# AnimeJS-Gen VSCode Extension

Placeholder para extensão VS Code que integra o gerador.

## Funcionalidades planejadas
- Command palette: "Generate AnimeJS from intent"
- Snippets para DSL JSON
- Preview de animações inline
- Validação de schema

## Estrutura
```
extensions/vscode/
  package.json      # manifest da extensão
  src/
    extension.ts    # entry point
    commands/
      generate.ts   # comando de geração
  schemas/          # symlink para data/schemas/
```

## Desenvolvimento
```bash
npm install -g @vscode/vsce
cd extensions/vscode
npm install
vsce package
```
