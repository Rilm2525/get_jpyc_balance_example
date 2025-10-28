from app.config import load_config, get_network_by_chain_id, Network
from web3 import Web3

def show_jpyc_balance(network: Network, address: str) -> None:
    w3 = Web3(Web3.HTTPProvider(network.rpc))

    contract_address = Web3.to_checksum_address(network.contract_address)
    target_address = Web3.to_checksum_address(address)

    MINIMAL_ABI = [{"constant": True, "inputs": [{"name": "_owner", "type": "address"}], "name": "balanceOf", "outputs": [{"name": "balance", "type": "uint256"}], "type": "function"}, {"constant": True, "inputs": [], "name": "decimals", "outputs": [{"name": "", "type": "uint8"}], "type": "function"}, {"constant": True, "inputs": [], "name": "symbol", "outputs": [{"name": "", "type": "string"}], "type": "function"}]
    jpyc_token = w3.eth.contract(address=contract_address, abi=MINIMAL_ABI)

    balance = jpyc_token.functions.balanceOf(target_address).call()
    decimals = jpyc_token.functions.decimals().call()
    symbol = jpyc_token.functions.symbol().call()

    human_readable_balance = balance / (10 ** decimals)

    print(f"{target_address} の {symbol} 残高: {human_readable_balance}")

def main():
    config = load_config()
    network_text = "\n".join([f"{network.chain_id}: {network.name}" for network in config.networks])
    while True:
        while True:
            try:
                chain_id = int(input(f"[ネットワーク選択]\n{network_text}\n>> "))
                network = get_network_by_chain_id(config, chain_id)
                break
            except:
                print(f"無効なChain IDです")
        target_address = input("[ウォレットアドレス入力]\n>> ")
        try:
            show_jpyc_balance(network, target_address)
        except Exception as e:
            print(f"取得に失敗しました: {e}")

if __name__ == "__main__":
    main()
