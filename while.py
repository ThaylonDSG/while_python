condicao = True

while condicao:
    nome = input ('Qual o seu nome:')
    print(f'Seu nome é {nome}')

    if nome == 'sair':
     break 

print('acabou')

# //////////////////////////////////////////

contador = 0 

while contador <10:
   contador = contador + 1
   print(contador)

print("acabou")

# //////////////////////////////////////////

contador = 0 

while contador <=40:
   contador += 1

   if contador == 6:
    print('não vou mostrar o 6')
    continue

   print(contador)

# //////////////////////////////////////////

quantidade_linhas = 5
quantidade_colunas = 5

linha = 1
while linha <= quantidade_linhas:
   coluna = 1
   while coluna <= quantidade_colunas:
      print(f'{linha=} {coluna=}')
      coluna += 1
   linha += 1

print('acabou')













