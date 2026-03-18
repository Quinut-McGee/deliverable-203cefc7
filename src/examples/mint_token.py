from near_token_py import TokenClient

# Initialize the client with your signer account and secret key
client = TokenClient("alice.testnet", "ed25519:...", "testnet")

# Mint tokens by transferring to a new account
result = client.create("mytoken.testnet", "bob.testnet", "1000000000000000000000000", "Minted via near-token-py")
print("Transfer successful:", result)