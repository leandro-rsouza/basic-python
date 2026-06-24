import hashlib

# print(f"Lista de Algoritmos Disponíveis: {hashlib.algorithms_available}")
# print(f"Lista de Algoritmos Disponíveis de Acordo com o SO: {hashlib.algorithms_available}")

message = "Essa mensagem será encripatada!"

algorithm = hashlib.sha256()
algorithm.update(message.encode())
print(f"SHA256: {algorithm.hexdigest()}")

md5 = hashlib.md5()
md5.update(message.encode())
print(f"MD5: {md5.hexdigest()}")