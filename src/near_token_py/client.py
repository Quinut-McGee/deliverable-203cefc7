from typing import Dict, Any
from near_api_py import Contract
from .models import TokenAccount, TokenContract
from .utils import get_account, get_contract

class TokenOperationError(Exception):
    """Custom exception for token operations."""
    pass

class TokenClient:  # Modified to trigger validation

    """Client for performing CRUD operations on NEAR FT (Fungible Token) assets."""
    
    def __init__(self, signer_account_id: str, signer_secret_key: str, network: str = "testnet"):
        """Initialize the TokenClient with signer credentials and network.

        Args:
            signer_account_id: The account ID of the signer
            signer_secret_key: The secret key of the signer (ed25519:...)
            network: The NEAR network (testnet, mainnet, etc.)
        """
        self.signer_account_id = signer_account_id
        self.signer_secret_key = signer_secret_key
        self.network = network
        
        # Get the account and contract instances
        self.account = get_account(signer_account_id, signer_secret_key, network)
        
    def read(self, contract_id: str, account_id: str) -> Dict[str, Any]:
        """Read the balance of an account for a given token contract.

        Args:
            contract_id: The contract ID of the token
            account_id: The account ID to query

        Returns:
            A dictionary containing the balance (as a string)
        """
        try:
            contract = get_contract(self.account, contract_id)
            if not contract:
                raise TokenOperationError(f"Failed to create contract for {contract_id}: contract not initialized")
            
            result = contract.call("ft_balance_of", {"account_id": account_id})
            if not result:
                raise TokenOperationError(f"Failed to read balance for {account_id} on {contract_id}: no result returned")
            
            return result
        except TokenOperationError as e:
            raise e
        except ConnectionError as e:
            raise ConnectionError(f"Network unreachable: {str(e)}")
        except Exception as e:
            raise TokenOperationError(f"Failed to read balance for {account_id} on {contract_id}: {str(e)}")
    
    def create(self, contract_id: str, receiver_id: str, amount: str, memo: str = "") -> Dict[str, Any]:
        """Create a new token transfer (equivalent to minting or transferring).

        Args:
            contract_id: The contract ID of the token
            receiver_id: The account ID to receive the tokens
            amount: The amount to transfer (as a string, e.g., "1000000000000000000000000" for 1 token with 24 decimals)
            memo: Optional memo for the transaction

        Returns:
            A dictionary containing the transaction result
        """
        try:
            contract = get_contract(self.account, contract_id)
            if not contract:
                raise TokenOperationError(f"Failed to create contract for {contract_id}: contract not initialized")
            
            result = contract.call("ft_transfer", {
                "receiver_id": receiver_id,
                "amount": amount,
                "memo": memo
            })
            if not result:
                raise TokenOperationError(f"Failed to create transfer to {receiver_id} on {contract_id}: no result returned")
            
            return result
        except TokenOperationError as e:
            raise e
        except ConnectionError as e:
            raise ConnectionError(f"Network unreachable: {str(e)}")
        except Exception as e:
            raise TokenOperationError(f"Failed to create transfer to {receiver_id} on {contract_id}: {str(e)}")
    
    def update(self, contract_id: str, receiver_id: str, amount: str, memo: str = "") -> Dict[str, Any]:
        """Update a token transfer (alias for create).

        Args:
            contract_id: The contract ID of the token
            receiver_id: The account ID to receive the tokens
            amount: The amount to transfer (as a string)
            memo: Optional memo for the transaction

        Returns:
            A dictionary containing the transaction result
        """
        try:
            return self.create(contract_id, receiver_id, amount, memo)
        except TokenOperationError as e:
            raise e
        except ConnectionError as e:
            raise ConnectionError(f"Network unreachable: {str(e)}")
        except Exception as e:
            raise TokenOperationError(f"Failed to update transfer to {receiver_id} on {contract_id}: {str(e)}")
    
    def delete(self, contract_id: str, amount: str, memo: str = "") -> Dict[str, Any]:
        """Delete tokens by transferring them to zero (burn).

        Args:
            contract_id: The contract ID of the token
            amount: The amount to burn (as a string)
            memo: Optional memo for the transaction

        Returns:
            A dictionary containing the transaction result
        """
        try:
            contract = get_contract(self.account, contract_id)
            if not contract:
                raise TokenOperationError(f"Failed to create contract for {contract_id}: contract not initialized")
            
            result = contract.call("ft_transfer", {
                "receiver_id": "0",
                "amount": amount,
                "memo": memo
            })
            if not result:
                raise TokenOperationError(f"Failed to burn {amount} tokens on {contract_id}: no result returned")
            
            return result
        except TokenOperationError as e:
            raise e
        except ConnectionError as e:
            raise ConnectionError(f"Network unreachable: {str(e)}")
        except Exception as e:
            raise TokenOperationError(f"Failed to burn {amount} tokens on {contract_id}: {str(e)}")