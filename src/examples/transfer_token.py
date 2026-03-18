from near_token_py import TokenClient

# Initialize the client with your signer account and secret key
client = TokenClient("alice.testnet", "ed25519:...", "testnet")

# Transfer tokens between accounts
result = client.update("mytoken.testnet", "charlie.testnet", "500000000000000000000000", "Transferred via near-token-py")
print("Transfer successful:", result)