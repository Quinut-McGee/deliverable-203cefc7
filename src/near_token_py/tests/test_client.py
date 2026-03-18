import pytest
from unittest.mock import Mock, patch
from near_token_py.client import TokenClient, TokenOperationError
from near_token_py.models import TokenAccount

def test_read_balance():
    """Test that read() method correctly calls ft_balance_of with the right parameters."""
    # Mock the contract call
    with patch.object(TokenClient, "_get_contract") as mock_get_contract:
        mock_contract = Mock()
        mock_contract.call.return_value = {"result": "1000000000000000000000000"}
        mock_get_contract.return_value = mock_contract

        client = TokenClient("alice.testnet", "ed25519:...", "testnet")
        balance = client.read("usdn.testnet", "alice.testnet")

        assert balance == {"result": "1000000000000000000000000"}
        mock_contract.call.assert_called_once_with("ft_balance_of", {"account_id": "alice.testnet"})

def test_read_balance_error():
    """Test that read() method raises TokenOperationError on failure."""
    with patch.object(TokenClient, "_get_contract") as mock_get_contract:
        mock_contract = Mock()
        mock_contract.call.side_effect = Exception("RPC error")
        mock_get_contract.return_value = mock_contract

        client = TokenClient("alice.testnet", "ed25519:...", "testnet")
        
        with pytest.raises(TokenOperationError) as exc_info:
            client.read("usdn.testnet", "alice.testnet")
        
        assert "Failed to read balance" in str(exc_info.value)

def test_create_transfer():
    """Test that create() method correctly calls ft_transfer with the right parameters."""
    with patch.object(TokenClient, "_get_contract") as mock_get_contract:
        mock_contract = Mock()
        mock_contract.call.return_value = {"status": "Success"}
        mock_get_contract.return_value = mock_contract

        client = TokenClient("alice.testnet", "ed25519:...", "testnet")
        result = client.create("usdn.testnet", "bob.testnet", "1000000000000000000000000", "Minted via near-token-py")

        assert result == {"status": "Success"}
        mock_contract.call.assert_called_once_with(
            "ft_transfer",
            {
                "receiver_id": "bob.testnet",
                "amount": "1000000000000000000000000",
                "memo": "Minted via near-token-py"
            }
        )

def test_create_transfer_error():
    """Test that create() method raises TokenOperationError on failure."""
    with patch.object(TokenClient, "_get_contract") as mock_get_contract:
        mock_contract = Mock()
        mock_contract.call.side_effect = Exception("RPC error")
        mock_get_contract.return_value = mock_contract

        client = TokenClient("alice.testnet", "ed25519:...", "testnet")
        
        with pytest.raises(TokenOperationError) as exc_info:
            client.create("usdn.testnet", "bob.testnet", "1000000000000000000000000", "Minted via near-token-py")
        
        assert "Failed to create transfer" in str(exc_info.value)

def test_update_transfer():
    """Test that update() method is an alias for create() and works correctly."""
    with patch.object(TokenClient, "create") as mock_create:
        mock_create.return_value = {"status": "Success"}

        client = TokenClient("alice.testnet", "ed25519:...", "testnet")
        result = client.update("usdn.testnet", "charlie.testnet", "500000000000000000000000", "Updated via near-token-py")

        assert result == {"status": "Success"}
        mock_create.assert_called_once_with(
            "usdn.testnet",
            "charlie.testnet",
            "500000000000000000000000",
            "Updated via near-token-py"
        )

def test_delete_burn():
    """Test that delete() method correctly calls ft_transfer to zero with the right parameters."""
    with patch.object(TokenClient, "_get_contract") as mock_get_contract:
        mock_contract = Mock()
        mock_contract.call.return_value = {"status": "Success"}
        mock_get_contract.return_value = mock_contract

        client = TokenClient("alice.testnet", "ed25519:...", "testnet")
        result = client.delete("usdn.testnet", "1000000000000000000000000", "Burned via near-token-py")

        assert result == {"status": "Success"}
        mock_contract.call.assert_called_once_with(
            "ft_transfer",
            {
                "receiver_id": "0",
                "amount": "1000000000000000000000000",
                "memo": "Burned via near-token-py"
            }
        )

def test_delete_burn_error():
    """Test that delete() method raises TokenOperationError on failure."""
    with patch.object(TokenClient, "_get_contract") as mock_get_contract:
        mock_contract = Mock()
        mock_contract.call.side_effect = Exception("RPC error")
        mock_get_contract.return_value = mock_contract

        client = TokenClient("alice.testnet", "ed25519:...", "testnet")
        
        with pytest.raises(TokenOperationError) as exc_info:
            client.delete("usdn.testnet", "1000000000000000000000000", "Burned via near-token-py")
        
        assert "Failed to burn" in str(exc_info.value)