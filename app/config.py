from pydantic import BaseModel
from typing import List
import json
from pathlib import Path

class NetworkNotFoundException(Exception):
    pass

class Network(BaseModel):
    chain_id: int
    name: str
    rpc: str
    contract_address: str

class Config(BaseModel):
    version: int
    networks: List[Network]

def load_config(path: str | Path = "config.json") -> Config:
    with open(path, mode="r", encoding="utf-8") as f:
        raw_config = json.load(f)
    return Config(**raw_config)

def get_network_by_chain_id(config: Config, chain_id: int) -> Network:
    network = next((n for n in config.networks if n.chain_id == chain_id), None)
    if not network:
        raise NetworkNotFoundException
    return network
