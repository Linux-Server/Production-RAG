import json


## json file ---> python dict
# with open("./student.json", "r") as f:
#     file_data = json.load(f)
#     print(file_data)

### python dict --> json string
# print(json.load(json.dumps(file_data)))



# with open("new_student.json", "w") as f:
#     json.dump(file_data, fp=f)


#### JSON STRING
json_string = {"name": "Sam", "age": 20}

# print(type(json_string))

# ## convert json string into dict

# print(type(json.dumps(json.loads(json_string)))) 

# with open("./student.json", "r") as f:
#     print(json.load(f))

with open("my-file.json", "w") as f:
    json.dump(json_string, fp=f)



