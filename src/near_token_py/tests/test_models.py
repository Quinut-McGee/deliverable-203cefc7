import pytest
from near_token_py.models import TokenAccount, TokenContract

def test_token_account_init():
    """Test that TokenAccount can be initialized with valid parameters."""
    token_acc = TokenAccount(
        account_id="alice.testnet",
        balance="1000000000000000000000000",
        total_supply="10000000000000000000000000"
    )
    assert token_acc.account_id == "alice.testnet"
    assert token_acc.balance == "1000000000000000000000000"
    assert token_acc.total_supply == "10000000000000000000000000"

def test_token_contract_init():
    """Test that TokenContract can be initialized with valid parameters."""
    token_contract = TokenContract(
        contract_id="mytoken.testnet",
        symbol="MYT",
        decimals=24
    )
    assert token_contract.contract_id == "mytoken.testnet"
    assert token_contract.symbol == "MYT"
    assert token_contract.decimals == 24