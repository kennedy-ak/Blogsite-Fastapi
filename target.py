# import requests
# from pprint import pprint
# import json

# def get_target_data(search_term="desk"):
#     base_url = "https://data.unwrangle.com/api/getter/"
#     params = {
#         "platform": "target_search",
#         "search": search_term,
#         "api_key": "ef6336b855e649c0eaaa63d9856c46c927171320"
#     }

#     try:
#         response = requests.get(base_url, params=params)
#         response.raise_for_status()  # Raises an HTTPError for bad responses
    
#         # Get the JSON data
#         data = response.json()
        
#         # Format and display the data
#         print("\n=== Target Search Results ===")
#         print(f"Search term: {search_term}")
#         print(f"Total results: {len(data)}\n")
        
#         # Print each item in a clean format
#         for item in data:
#             try:
#                 # Parse the string as JSON if it's a string
#                 if isinstance(item, str):
#                     item_data = json.loads(item)
#                 else:
#                     item_data = item
            
#                 print(f"Title: {item_data.get('title', 'N/A')}")
#                 print(f"Price: ${item_data.get('price', 'N/A')}")
#                 print(f"Rating: {item_data.get('rating', 'N/A')}")
#                 print(f"URL: {item_data.get('url', 'N/A')}")
#                 print("-" * 50)
#             except json.JSONDecodeError:
#                 print(f"Raw item data: {item}")
#                 print("-" * 50)

#     except requests.exceptions.RequestException as e:
#         print(f"Error fetching data: {e}")
#     except json.JSONDecodeError:
#         print("Error parsing JSON response")

# def get_wayfair_product(product_url):
#     base_url = "https://data.unwrangle.com/api/getter/"
#     params = {
#         "platform": "wayfair_detail",
#         "url": product_url,
#         "api_key": "ef6336b855e649c0eaaa63d9856c46c927171320"
#     }

#     try:
#         response = requests.get(base_url, params=params)
#         response.raise_for_status()
#         data = response.json()

#         print("\n=== Wayfair Product Details ===")
#         print(f"Title: {data.get('title', 'N/A')}")
#         print(f"Price: ${data.get('price', 'N/A')}")
#         print(f"Rating: {data.get('rating', 'N/A')} ⭐")
#         print(f"Review Count: {data.get('review_count', 'N/A')}")
        
#         # Print specifications if available
#         if 'specifications' in data:
#             print("\nSpecifications:")
#             for spec in data['specifications']:
#                 print(f"• {spec.get('name', '')}: {spec.get('value', 'N/A')}")
        
#         print(f"\nProduct URL: {product_url}")
#         print("-" * 50)

#     except requests.exceptions.RequestException as e:
#         print(f"Error fetching data: {e}")
#     except json.JSONDecodeError:
#         print("Error parsing JSON response")

# if __name__ == "__main__":
#     # get_target_data()
#     product_url = "https://www.wayfair.com/furniture/pdp/latitude-run-bardella-platform-bed-w002559346.html?piid=1912506596%2C1912506600"
#     get_wayfair_product(product_url)




# import requests

# url = 'https://data.unwrangle.com/api/getter/?platform=wayfair_detail&url=https://www.wayfair.com/furniture/pdp/latitude-run-bardella-platform-bed-w002559346.html?piid=1912506596%2C1912506600&api_key=ef6336b855e649c0eaaa63d9856c46c927171320'
# response = requests.get(url)
# print(response.json())

# import requests

# url = 'https://data.unwrangle.com/api/getter/?platform=wayfair_search&search=tablepage=1&api_key=ef6336b855e649c0eaaa63d9856c46c927171320'
# response = requests.get(url)
# print(response.json())


import requests
url = "https://data.unwrangle.com/api/getter/"

params = {
    "platform": "wayfair_search",
    "search": "sofa",
    "api_key": "ef6336b855e649c0eaaa63d9856c46c927171320"
}

response = requests.get(url, params=params)
print(response.json())