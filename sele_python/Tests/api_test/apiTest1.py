import requests
# head={
#     'accept': 'text/plain'
# }
# response = requests.get("https://fakerestapi.azurewebsites.net/api/v1/Activities/3",headers=head)
#
# print(response.status_code)
# print(response.text)
# assert response.status_code == 200




# header={
#     'accept':'text/plain',
#     'content-type':'application/json'
# }
# payload= {
#
#   "id": 1001,
#   "idBook": 1900,
#   "firstName": "napolean",
#   "lastName": "bonaparte"
# }
#
#
# resp_post=requests.post("https://fakerestapi.azurewebsites.net/api/v1/Authors",
#                         headers=header,
#                         json=payload)
#
# print(resp_post.json())
# data=resp_post.json()
#
# assert resp_post.status_code == 200
# assert data['firstName'] == 'napolean'
# assert data['id'] == 1001

# headers_put={
#     'accept':'text/plain',
#     'content-type':'application/json'
# }
# payload_put={
#
#   "id": 22,
#   "idBook": 234,
#   "firstName": "string1",
#   "lastName": "string2"
#
# }
#
#
# response_put=requests.put("https://fakerestapi.azurewebsites.net/api/v1/Authors/21",
#                           headers=headers_put,json=payload_put
#                           )
# dataa=response_put.json()
# print(response_put.json())
# print(payload_put['id'])
# assert payload_put['id'] == dataa['id']


url="https://gorest.co.in/public/v2/users"
head={
    'authorization': 'Bearer  b1739d667f4fd4da1d8c88b2d2f784a41d49e4fb0662aa46509c036000d6bed0',
    'content-type': 'application/json'
    # 'accept':'text/plain'
}

body={
    'name': 'ggwp', 'email': 'gahds.123@gmail.xnm', 'gender': 'male', 'status': 'active'
}
response_auth=requests.get(url,headers=head,json=body)
print(response_auth.text)