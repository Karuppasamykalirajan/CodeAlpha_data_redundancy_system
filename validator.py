import hashlib
from difflib import SequenceMatcher

# Step 1: Preprocess data
def preprocess(data):
    return data.strip().lower()

# Step 2: Hash-based validation
def generate_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()

# Step 3: False positive detection (similarity)
def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio() * 100
