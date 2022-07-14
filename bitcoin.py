import requests
import json
import sys

try:
    if len(sys.argv) == 2:
        inp = float(sys.argv[1])

        response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json").json()
        price = float(response['bpi']['USD']['rate_float'])
        price = price*inp
        print(f"${price:,.4f}")
    else:
        sys.exit("Missing command-line argument")

except ValueError:
    sys.exit("Command-line argument is not a number")




except requests.RequestException:
    pass