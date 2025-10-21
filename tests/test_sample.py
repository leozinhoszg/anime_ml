"""
Placeholder para testes unitários.
Execute com: pytest tests/
"""
import json
import pytest
from pathlib import Path


def test_samples_jsonl_valid():
    """Testa se samples.jsonl tem formato válido."""
    samples_path = Path(__file__).parent.parent / 'data' / 'samples.jsonl'
    
    if not samples_path.exists():
        pytest.skip("samples.jsonl não encontrado")
    
    with open(samples_path, 'r', encoding='utf-8') as f:
        for i, line in enumerate(f, 1):
            try:
                data = json.loads(line)
                assert 'intent_json' in data, f"Linha {i}: falta 'intent_json'"
                assert 'target' in data, f"Linha {i}: falta 'target'"
                assert 'code' in data, f"Linha {i}: falta 'code'"
                assert data['target'] in ['react_component', 'html_script'], \
                    f"Linha {i}: target inválido"
            except json.JSONDecodeError as e:
                pytest.fail(f"Linha {i}: JSON inválido - {e}")


def test_schema_exists():
    """Testa se schema JSON existe."""
    schema_path = Path(__file__).parent.parent / 'data' / 'schemas' / 'intent.schema.json'
    assert schema_path.exists(), "intent.schema.json não encontrado"
    
    with open(schema_path, 'r', encoding='utf-8') as f:
        schema = json.load(f)
        assert schema['title'] == 'AnimeIntent'
        assert 'properties' in schema


def test_example_intent_valid():
    """Testa se example_intent.json é válido."""
    example_path = Path(__file__).parent.parent / 'example_intent.json'
    
    if not example_path.exists():
        pytest.skip("example_intent.json não encontrado")
    
    with open(example_path, 'r', encoding='utf-8') as f:
        intent = json.load(f)
        assert 'targets' in intent
        assert 'sequence' in intent
        assert isinstance(intent['sequence'], list)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
