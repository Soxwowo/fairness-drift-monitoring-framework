from src.data_generator import generate

def test():
    assert len(generate(20))==20
