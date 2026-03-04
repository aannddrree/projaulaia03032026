#Exemplo 1 - Sistema especialista mini

#Representar o conhecimento utilizando IF -> THEN
#Fatos - Coisas que sabemos

fatos = {
    "tem_febre": True,
    "tem_tosse": False,
    "tem_dor_garganta": False,
    "saturacao_baixa": False
}
#Exemplo com função:
#def condicao_amigdalite(f):
#    return f["tem_febre"] and f["tem_dor_garganta"]


# Regras - Condições -> Conclusão
regras = [
    (lambda f:f["tem_febre"] and f["tem_tosse"], "suspeita_gripe"),
    (lambda f:f["tem_febre"] and f["tem_dor_garganta"], "suspeita_amigdalite"),
    (lambda f:f["saturacao_baixa"], "procurar_urgencia"),
    (lambda f: f["tem_febre"] and not f["tem_tosse"], "suspeita_infeccao"),
]

# Se tem febre e não tem tosse -> Suspeita_infecção

def inferir(fatos, regras):
    conclusoes = []
    for condicao, conclusao in regras:
        if condicao(fatos):
            conclusoes.append(conclusao)
    return  conclusoes

print("Fatos: ", fatos)
print("Conclusões: ", inferir(fatos, regras))


#Atividade/Oportunidade!!
'''
Criar um script em python para validar algumas informações referentes 
A Viagem:

fatos = {
    "tenho_dinheiro": True,
    "vou_para_o_brasil": False,
    "vou_sozinho": False,
    "estou_de_ferias": False
}
Se tenho dinheiro vou sozinho -> 
   Tomar_Cuidado_Preciso_voltar_para_Aula_De_IA
se nao tenho dinheiro e estou de ferias -> 
   Estou_Python_E_A_Melhor_opcao 
se não estou de férias e tenho dinheiro -> 
   Comprar_um_livro_de_python 
'''