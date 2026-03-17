

#curl 'https://mdw.insa-rennes.fr/?v-r=uidl&v-uiId=0' \
#-X 'POST' \
#-H 'Content-Type: application/json; charset=UTF-8' \
#-H 'Accept: */*' \
#-H 'Sec-Fetch-Site: same-origin' \
#-H 'Accept-Language: fr-FR,fr;q=0.9' \
#-H 'Accept-Encoding: gzip, deflate, br, zstd' \
#-H 'Sec-Fetch-Mode: cors' \
#-H 'Origin: https://mdw.insa-rennes.fr' \
#-H 'User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.3.1 Safari/605.1.15' \
#-H 'Referer: https://mdw.insa-rennes.fr/inscriptions' \
#-H 'Content-Length: 341' \
#-H 'Connection: keep-alive' \
#-H 'Sec-Fetch-Dest: empty' \
#-H 'Cookie: JSESSIONID=FAFD5B5DEC67C36C145A9A4055C90747; SERVID=mdw-vmp-app01; csrfToken=04e6c38a-e299-4b1c-8c35-16e494daad66' \
#-H 'Priority: u=3, i' \
#--data-raw '{"csrfToken":"cbb66a92-2263-4c0c-887e-9ab35d81a3bc","rpc":[{"type":"event","node":129,"event":"click","data":{"event.shiftKey":false,"event.metaKey":false,"event.detail":1,"event.ctrlKey":false,"event.clientX":632,"event.clientY":266,"event.altKey":false,"event.button":0,"event.screenY":389,"event.screenX":631}}],"syncId":14,"clientId":14}'



import requests

cookies = {
    'JSESSIONID': 'FAFD5B5DEC67C36C145A9A4055C90747',
    'SERVID': 'mdw-vmp-app01',
    'csrfToken': '04e6c38a-e299-4b1c-8c35-16e494daad66',
}

headers = {
    'Content-Type': 'application/json; charset=UTF-8',
    'Accept': '*/*',
    'Sec-Fetch-Site': 'same-origin',
    'Accept-Language': 'fr-FR,fr;q=0.9',
    # 'Accept-Encoding': 'gzip, deflate, br, zstd',
    'Sec-Fetch-Mode': 'cors',
    'Origin': 'https://mdw.insa-rennes.fr',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.3.1 Safari/605.1.15',
    'Referer': 'https://mdw.insa-rennes.fr/inscriptions',
    # 'Content-Length': '341',
    'Connection': 'keep-alive',
    'Sec-Fetch-Dest': 'empty',
    # 'Cookie': 'JSESSIONID=FAFD5B5DEC67C36C145A9A4055C90747; SERVID=mdw-vmp-app01; csrfToken=04e6c38a-e299-4b1c-8c35-16e494daad66',
    'Priority': 'u=3, i',
}

params = {
    'v-r': 'uidl',
    'v-uiId': '0',
}

json_data = {
    'csrfToken': 'cbb66a92-2263-4c0c-887e-9ab35d81a3bc',
    'rpc': [
        {
            'type': 'event',
            'node': 129,
            'event': 'click',
            'data': {
                'event.shiftKey': False,
                'event.metaKey': False,
                'event.detail': 1,
                'event.ctrlKey': False,
                'event.clientX': 632,
                'event.clientY': 266,
                'event.altKey': False,
                'event.button': 0,
                'event.screenY': 389,
                'event.screenX': 631,
            },
        },
    ],
    'syncId': 14,
    'clientId': 14,
}

response = requests.post('https://mdw.insa-rennes.fr/', params=params, cookies=cookies, headers=headers, json=json_data)
print(response.status_code)
print(response.text)
# Note: json_data will not be serialized by requests
# exactly as it was in the original request.
#data = '{"csrfToken":"cbb66a92-2263-4c0c-887e-9ab35d81a3bc","rpc":[{"type":"event","node":129,"event":"click","data":{"event.shiftKey":false,"event.metaKey":false,"event.detail":1,"event.ctrlKey":false,"event.clientX":632,"event.clientY":266,"event.altKey":false,"event.button":0,"event.screenY":389,"event.screenX":631}}],"syncId":14,"clientId":14}'
#response = requests.post('https://mdw.insa-rennes.fr/', params=params, cookies=cookies, headers=headers, data=data)