
import random
import string

CHARS = string.ascii_lowercase + string.digits

def generate_quads(amount=100):
    results = set()

    while len(results) < amount:
        username = ''.join(random.choices(CHARS, k=4))
        results.add(username)

    return sorted(results)

print("=== QUAD HUNTER ===")

for username in generate_quads(100):
    print(username)
