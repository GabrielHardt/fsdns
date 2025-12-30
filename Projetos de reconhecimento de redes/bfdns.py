import dns.resolver #toda parte que faz a resolução dns
import  sys

resolver = dns.resolver.Resolver() # retorna o objeto que permite fazer as requisições

try:
    alvo = sys.argv[1]
    wordlist = sys.argv[2]
except:
    print("Argumentos invalidos")
    sys.exit()


try:
    with open(wordlist, "r") as arq:
        subdominios = arq.read().splitlines()
except:
    print("Lista não encontrada!")
    sys.exit()

for subdominio in subdominios:
    try:
        sub_alvo = "{}.{}".format(subdominio, alvo)
        resultados = resolver.resolve(sub_alvo, "A") # dominio e A pra retornar o IP
        for resultado in resultados:
            print("{} -> {}".format(sub_alvo, resultado))
    except:
        pass

# isso nos mostra todos os ips para onde o dominio esta apontando