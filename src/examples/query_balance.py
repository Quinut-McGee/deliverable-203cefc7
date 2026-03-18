from near_token_py import TokenClient

# Initialize the client with your signer account and secret key
client = TokenClient("alice.testnet", "ed25519:...", "testnet")

# Query the balance of an account
balance = client.read("mytoken.testnet", "bob.testnet")
print("Balance:", balance)