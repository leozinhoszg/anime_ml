import json, os
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig

MODEL_DIR = os.getenv('MODEL_DIR', 'out/sft/model')
SYSTEM = open('generator/prompt_runtime.txt','r',encoding='utf-8').read().strip()

# Cache do modelo para evitar recarregar
_cached_model = None
_cached_tokenizer = None

def build_prompt(intent_json, target):
    return f"""{SYSTEM}

[INTENT_JSON]
{json.dumps(intent_json, ensure_ascii=False)}

[TARGET]
{target}

[RESPOSTA]
"""

def load_model_cached():
    """Carrega modelo uma vez e mantém em cache"""
    global _cached_model, _cached_tokenizer
    
    if _cached_model is None:
        print("Carregando modelo...")
        
        # Mesma config usada no treino
        bnb_config = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_use_double_quant=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.bfloat16,
        )
        
        _cached_tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR, use_fast=True)
        _cached_model = AutoModelForCausalLM.from_pretrained(
            MODEL_DIR,
            quantization_config=bnb_config,
            device_map="auto",
            trust_remote_code=True,
        )
        print("Modelo carregado e em cache!")
    
    return _cached_model, _cached_tokenizer

def generate_code(intent, target):
    # Usa modelo em cache
    model, tok = load_model_cached()
    
    print("Gerando codigo...")
    prompt = build_prompt(intent, target)
    input_ids = tok(prompt, return_tensors='pt', return_attention_mask=True)
    input_ids = {k: v.to(model.device) for k, v in input_ids.items()}
    
    with torch.no_grad():
        out = model.generate(
            **input_ids,
            max_new_tokens=1200,
            do_sample=True,
            top_p=0.92,
            temperature=0.6,
            eos_token_id=tok.eos_token_id,
            pad_token_id=tok.pad_token_id if tok.pad_token_id else tok.eos_token_id,
        )
    
    text = tok.decode(out[0], skip_special_tokens=True)
    return text.split('[RESPOSTA]')[-1].strip()
