"""Write site/data/<bank>/method.json for each Paper 6 bank: the ids of its method questions (see alternatives/methods.py).

Run it after the question texts change (workflow 2c, or editing enriched.json), then regenerate the alternatives index too:
    python scripts/method_questions.py && python scripts/alternatives_index.py
tests/test_alternatives_methods.py fails if the checked-in files are out of date."""
from alternatives.methods import write_all

write_all()
