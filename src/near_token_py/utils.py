from near_api_py import Account, Contract, KeyPair, JsonRpcProvider
from typing import Optional


def get_account(signer_account_id: str, signer_secret_key: str, network: str) -> Account:
    """Create and return a NEAR account instance for the given signer."""
    try:
        key_pair = KeyPair.from_string(signer_secret_key)
        if not key_pair:
            raise ValueError("Invalid signer secret key: could not parse key pair")
        
        provider = JsonRpcProvider(f"https://{network}.jsonrpc.mainnet.near.org")
        if not provider:
            raise ValueError(f"Failed to connect to {network} network: could not create provider")
        
        account = Account(
            signer=signer_account_id,
            signer_key=key_pair,
            network_id=network,
            provider=provider
        )
        if not account:
            raise ValueError(f"Failed to create account for {signer_account_id}: could not initialize account")
        
        return account
    except ValueError as e:
        raise ValueError(f"Invalid signer secret key: {str(e)}")
    except ConnectionError as e:
        raise ConnectionError(f"Network unreachable: {str(e)}")
    except Exception as e:
        raise ValueError(f"Failed to create account for {signer_account_id}: {str(e)}")

def get_contract(account: Account, contract_id: str) -> Contract:
    """Create and return a contract instance for the given account and contract ID."""
    try:
        contract = Contract(account=account, contract_id=contract_id)
        if not contract:
            raise ValueError(f"Failed to create contract for {contract_id}: could not initialize contract")
        
        return contract
    except ValueError as e:
        raise ValueError(f"Invalid contract ID: {str(e)}")
    except Exception as e:
        raise ValueError(f"Failed to create contract for {contract_id}: {str(e)}")