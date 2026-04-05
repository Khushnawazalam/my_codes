
data = {"devices": ["R1", "R2", "R3"]}

# print(type(data["devices"][1][1]))

# print(data["devices"][1][1])


# data = {"devices": [('intf', 'Gig0/1'), ('bandwidth', 1000), ('speed', 1000), ('duplex', 'full')]}

# print(data["devices"][3][1])

# data = {"devices": { "intf": "Gig0/1", "bandwidth": 1000, "speed": 1000, "duplex": "full"}}

# print(data["devices"]["duplex"])

# data = {"devices": { "intf": "Gig0/1", "bandwidth": [('intf', 'Gig0/1'), ('bandwidth', 500), ('speed', 1000), ('duplex', 'full')], "speed": 1000, "duplex": "full"}}

# print (data["devices"]["bandwidth"][1][1])

dict_data = {
    "data1": "This is the second class for dictionary",
    "data2": ["k", "v", 10, [ {"a": "a1"}, {"b": "b22"}, {"c": "c1"}], 200, 20.3],
    "data3": {"key1": "Hello world 1",
              "key2": ["Ravi", "Prince", 10, [ {"a": "a1"}, [{"b": "b22"}, {"c": [1,2,3,4]}]], 200, 20.3],
              "key3": "Hello world 3",
              },
    "data4": [ {"a": "a1"}, {"b": {"key1": "Hello world 1",
              "key2": ["Ravi", "Prince", 10, [ {"a": "a1"}, [{"b": [ {"a": "a111"}, {"b": "b22"}, {"c": "c1"}]}, {"c": [1,2,3,4]}]], 2000, 20.3],
              "key3": "Hello world 4",
              }}, {"c": "c1"}],
}

print(dict_data["data4"][1]["b"]["key2"][3][1][0]["b"][0]["a"])
