from fastapi import FastAPI
from pydantic import BaseModel
import sys
from pathlib import Path

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))

from generator.infer import generate_code

app = FastAPI()

class GenReq(BaseModel):
    intent_json: dict
    target: str = 'react_component'

@app.post('/generate')
def generate(req: GenReq):
    return { 'code': generate_code(req.intent_json, req.target) }
