import asyncio

import aiohttp

class CurrencyConverter:
    async def convert(self, currency):
        api_url = f"https://api.exchangerate-api.com/v4/latest/{currency.upper()}"

        async with aiohttp.ClientSession() as http:
            response = await http.get(api_url)
            if response.status != 200:
                raise Exception("Cannot get exchange rate")
            data = await response.json()
            self.rates = data["rates"]

    async def to_currency(self, currency, amount=1):
        __currency = currency.upper()
        result = (self.rates[__currency] * amount)
        return result

async def main():
    converter = CurrencyConverter()
    await converter.convert("USD")
    result = await converter.to_currency("bdt", 100)
    print(result)

    result = await converter.to_currency("aud", 100)
    print(result)

asyncio.run(main())