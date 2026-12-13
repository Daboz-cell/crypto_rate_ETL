import requests


def get_usd_kes_rate():
    """
    Fetches the current USD/KES exchange rate from the Frankfurter API.
    Frankfurter wraps its response in a list,
    so index into [0] before pulling the 'rate' key.
    """
    frank_url = "https://api.frankfurter.dev/v2/rates?base=USD&quotes=KES"
    frank_res = requests.get(frank_url, timeout=10)
    frank_res.raise_for_status()
    frank_data = frank_res.json()
    rate = frank_data[0]
    usdksh_rate = rate['rate']
    return usdksh_rate


def get_crypto_prices(symbols):
    """
    Fetches live USD spot prices from Binance for each symbol passed in.
    Binance wraps its response in a dictionary,
    so pull out the 'price' key and convert it from string to float.
    """
    usd_prices = {}
    for btc in symbols:
        url = f"https://api.binance.com/api/v3/ticker/price?symbol={btc}"
        res = requests.get(url, timeout=10)

        if res.status_code == 400:
            raise ValueError(f"{btc} is not a valid Binance trading pair.")

        res.raise_for_status()
        data = res.json()

        if "price" not in data:
            raise ValueError(f"Unexpected response from Binance for {btc}.")

        usd_prices[btc] = float(data['price'])

    return usd_prices