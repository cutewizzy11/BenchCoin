import random
import sympy
import hashlib

def generate_large_prime(start=10**12, end=10**13):
    while True:
        num = random.randint(start, end)
        if sympy.isprime(num):
            return num

def get_hash(prime):
    return hashlib.sha256(str(prime).encode()).hexdigest()

if __name__ == "__main__":
    found_prime = generate_large_prime()
    prime_hash = get_hash(found_prime)
    print(f"💎 Prime found: {found_prime}")
    print(f"🔐 Prime hash: {prime_hash}")