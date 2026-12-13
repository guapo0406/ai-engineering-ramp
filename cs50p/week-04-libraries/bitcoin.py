import requests
import sys

NO_ARG_FOUND = "Missing command-line argument "
NAN = "Command-line argument is not a number"

if(len(sys.argv) == 1):
    sys.exit(NO_ARG_FOUND)

try:
    n = float(sys.argv[1])
except ValueError as e:
    sys.exit(NAN)

try:
    response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=8c5dbb543771ec11a5ea6658728f8446c2c2d10d69c03b201d9241c834b2e4df")
    json = response.json()
    priceUsd = float(json["data"]["priceUsd"]) * n
    print(f"${priceUsd:,.4f}")
    #print(json)
except requests.RequestException as e:
    print(e)

