import http from 'node:http'
import fs from 'node:fs'
import path from 'node:path'

const PORT = 3000

const server = http.createServer((req, res) => {
  let filePath = '.' + req.url
  if (filePath === './') filePath = './eval/examples/index.html'
  
  const extname = path.extname(filePath)
  const contentType = {
    '.html': 'text/html',
    '.js': 'text/javascript',
    '.css': 'text/css'
  }[extname] || 'text/plain'
  
  fs.readFile(filePath, (err, data) => {
    if (err) {
      res.writeHead(404)
      res.end('404 Not Found')
    } else {
      res.writeHead(200, { 'Content-Type': contentType })
      res.end(data)
    }
  })
})

server.listen(PORT, () => {
  console.log(`Servidor rodando em http://localhost:${PORT}`)
})
