country_code = {"India": 91, "Australia": 61, "U.S.": 1}
print("Country code of India")
print(country_code.get("India", "Not Found"))

print("Country code of U.S.")
print(country_code.get("U.S.", "Not Found"))

print("Country code of Democratic Republic of Congo")
print(country_code.get("DRC", "Not Found"))