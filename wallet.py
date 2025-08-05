import uuid

def generate_wallet():
    wallet_address = str(uuid.uuid4())
    print(f"🔐 Your BenchCoin Wallet Address: {wallet_address}")
    return wallet_address

if __name__ == "__main__":
    generate_wallet()