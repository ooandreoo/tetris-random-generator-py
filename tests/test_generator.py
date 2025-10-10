import pytest
from generator.generator import Generator

def test_generator_instantiation_criteria():
    try:
        random = Generator([1,2,3,4,5],1,5)
    except ValueError as e:
        assert "The following condition needs to be respected" in str(e)
