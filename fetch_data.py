import requests
import json

def fetch_and_save_data(api_url, filename):
    try:
        # Fetch data with a 10-second timeout
        response = requests.get(api_url, timeout=10) #GET Request
        response.raise_for_status() # Raise exception if somethin got fucked up, go to error catching branches

        data = response.json() #JSON file into dictionary to make it actually readable
        
        print("Successfully fetched data:\n")
        print(json.dumps(data, indent=4)) #makes it so indents btwn lines, way more readable
        #could do whatever w the data here, but for this example we just save it back to a JSON

        # Save the dictionary to a JSON file
        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)
            
        print(f"\nSuccess: Data saved to '{filename}' :)")

    except requests.exceptions.RequestException as err: #Network-related errors - connection shit, invalid URLs, etc.
        print(f"Network Error: {err}")
    except IOError as err: #File related errors - No file permissions, misspellings etc.
        print(f"File Error: {err}")

if __name__ == "__main__":
    target_api_url = "https://pokeapi.co/api/v2/pokemon/pikachu"
    output_file = "pikachu_data.json"
    
    fetch_and_save_data(target_api_url, output_file)