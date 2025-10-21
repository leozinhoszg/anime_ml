import { parse } from '@babel/parser'
import traverse from '@babel/traverse'
export function checkCode(code) {
  const ast = parse(code, { sourceType: 'module', plugins: ['typescript','jsx'] })
  const errors = []
  traverse(ast, { ObjectProperty(path){
    const k = path.node.key.type === 'Identifier' ? path.node.key.name : path.node.key.value
    if (k === 'left' || k === 'top') errors.push('Evitar animar left/top. Use transforms.')
  } })
  if (!code.includes('anime.remove(')) errors.push('Cleanup ausente: chame anime.remove() no unmount/cleanup.')
  return errors
}
