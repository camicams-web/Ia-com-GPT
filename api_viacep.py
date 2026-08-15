import requests

url = "https://viacep.com.br/ws/13467283/json/"

dados = requests.get(url)
endereço = dados.json()

logradouro =(endereço ["logradouro"])
bairro =(endereço ["bairro"])
localidade =(endereço ["localidade"])
estado =(endereço ["estado"])

print(f"Voce mora na rua {logradouro}, no {bairro}, na cidade {localidade}, e no estado {estado}")