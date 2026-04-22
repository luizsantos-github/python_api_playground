import requests
import json

# GET data from the API
response = requests.get("https://jsonplaceholder.typicode.com/users").json()

# Pretty print the JSON data
#print(json.dumps(data, indent=4))  

# Iteration through data
#for user in response:
#    print(user['name'], "-", user['email'])

# GET with query parameters
params = {"id" : {10,2,3}}
response =  requests.get("https://jsonplaceholder.typicode.com/users", params=params)

#print(response.url)
#print(json.dumps(response.json(), indent=4))

# POST requests
payload = {
    "title" : "AI Transition",
    "body" : "Learning APIs today",
    "userId" : 1
}

postResponse = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload)

#print(postResponse.status_code)
#print(postResponse.json())

# Timeouts + Errors

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        timeout=5
    )

    response.raise_for_status()

    #print(response.json())
except requests.exceptions.RequestException as e:
    print('Error: ', e)


# Exercise 1
params = {'name' : {'Leanne Graham', 'Ervin Howell'}}
response = requests.get("https://jsonplaceholder.typicode.com/users", params = params)

# Iteration through data
for user in response.json():
   print(user['name'], "-", user['email'])


# Exercise 2
params = {'completed' : 'true'}
url = 'https://jsonplaceholder.typicode.com/todos'

response = requests.get(url, params=params)
print(json.dumps(response.json(), indent=4))

