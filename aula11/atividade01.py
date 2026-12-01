print('\nCaixa 24 horas')
print(40 * "=")

saldo = 1000.00

print(f'\nSeu saldo é de R${saldo:.2f}')

try:
    valor_saque = float(input('Qual valor deseja sacar? R$'))

    if valor_saque < 10:
        print('Erro: o valor mínimo para saque é R$10,00.')

    elif valor_saque > saldo:
        print('Erro: saldo insuficiente.')

    else:
        saldo -= valor_saque
        print(f'Saque realizado com sucesso!')
        print(f'Saldo restante: R$ {saldo}')

except ValueError:
    print('Erro: digite um valor numérico válido.')

except Exception as e:
    print(f'Erro inesperado!!! {e}')

finally:
    print('\nOperação Encerrada!')

