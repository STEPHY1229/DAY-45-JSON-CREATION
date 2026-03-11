# JSON :    JavaScript Object Notation

'''java/python 
it will STINGIFY on object into String
JSON is a language-independent environment

JSON STUCTURE:
    this is a stucture composed of 2 things    
    key, value
    
    objects: collection o fkey and value wrapped in {}
    arrays: ordered lists of values wrapped in []
    
JSON MODULES:
    json.loads(): parse a string 
    json.dump(): create a string'''
    
# PYTHON code to JSON convertion

'''import json # lower case json
data={"Name":"Manju","Age":45,"Skills":["C","C++","Python","Matlab"]}
json_data=json.dumps(data) # dumps is used to convert the data to string 
print("JSON Converted/Stringified data:",json_data)'''


# CONVERTED JSON ==> PYTHON

'''import json
json_data='{"Name":"Manju","Age":45,"Skills":["C","C++","Python","Matlab"]}' # it is not accepting in " "
data=json.loads(json_data) # extracts data from the sting and prints the output 
print("Name:",data["Name"])
print("Skills:",data["Skills"])''' 


# Read and Write a JSON File using PYTHON Code of a Person's Details 

import json
person={"Name":"Manju",
        "Age":45,
        "Is_Student":False,
        "City":"Bhimavaram",
        "Hobbies":["Cooking","Art","Craft","Designing"],
        "Address":{"Door_No":123-1-13,
                   "Street":"Rest House Road",
                   "Pincode":534235,
                   "State":"Andhra Pradesh"},
        "Marks":[99,98,100,99,98,None]
        }
with open("MANJU_data.json","w",encoding="utf-8") as file: # utf ==> united to the file
    json.dump(person,file,indent=2)
print("Person Details saved to MANJU_data.json, goto TASKBAR and see the Data")
print()