# print('\nMedia de produção por funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('Vendidos: '))
#     vendedores = int(input('Qtd de vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except ValueError:
#     print('\nErro!!! Informe apenas número...')
#--------------------------------------------------------------------------------------------

# print('\nMedia de produção por funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('Vendidos: '))
#     vendedores = int(input('Qtd de vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except ValueError:
#     print('\nErro!!! Informe apenas número...')

# except ZeroDivisionError:
#     print('\nErro!!! Qtd de vendedores não pode ser Zero')
#------------------------------------------------------------------------------------------------

# print('\nMedia de produção por funcionários')
# print(40*"=")

# try:
#     total_produtos = float(input('Vendidos: '))
#     vendedores = int(input('Qtd de vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except (ValueError,ZeroDivisionError):
#     print('Erro: Não digite letras e nem Zero para vendedores: ')
#-----------------------------------------------------------------------------------------------

print('\nMedia de produção por funcionários')
print(40*"=")

try:
    total_produtos = float(input('Vendidos: '))
    vendedores = int(input('Qtd de vendedores: '))
    media = total_produtos / vendedores
    print(f'Média: {media}')

except (ValueError,ZeroDivisionError):
    print('Erro: Não digite letras e nem Zero para vendedores: ')

except KeyboardInterrupt:
    print('\nPrograma encerrado pelo usuário')