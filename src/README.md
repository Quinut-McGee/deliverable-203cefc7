# near-token-py

A Python package for managing NEAR FT (Fungible Token) assets via CRUD operations using the official `near-api-py` SDK.

## Installation

```bash
pip install near-token-py
```

## Usage

### Read Balance
```python
from near_token_py import TokenClient

client = TokenClient("alice.testnet", "ed25519:...", "testnet")
balance = client.read("mytoken.testnet", "alice.testnet")
print(balance)
```

### Create (Transfer)
```python
result = client.create("mytoken.testnet", "bob.testnet", "1000000000000000000000000", "Minted via near-token-py")
print("Transfer successful:", result)
```

### Update (Transfer)
```python
result = client.update("mytoken.testnet", "charlie.testnet", "500000000000000000000000", "Updated via near-token-py")
print("Transfer successful:", result)
```

### Delete (Burn)
```python
result = client.delete("mytoken.testnet", "1000000000000000000000000", "Burned via near-token-py")
print("Burn successful:", result)
```

## Examples

See the `examples/` directory for working scripts:
- `mint_token.py` - Mint tokens via transfer to new account
- `transfer_token.py` - Transfer tokens between accounts
- `query_balance.py` - Query token balance

## License

MIT