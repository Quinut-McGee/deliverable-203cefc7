from dataclasses import dataclass

@dataclass
class TokenAccount:
    account_id: str
    balance: str
    total_supply: str

@dataclass
class TokenContract:
    contract_id: str
    symbol: str
    decimals: int