nome = input('oi, me diga seu nome: ')
print('e ai', nome , 'td bem?')
print('gostaria de receber indicação de artistas e musicas, com base no seus gêneros favoritos?')

#introducao ao usuario com comando input
sugestoes = {
    "hard rock": ['Holywater - Nailpolish'],
    "pop": ['Frank ocean - Nights'],
    "k-indie": ['Wave to earth - Homesick'],
    "bonus": ['Venere Vai Venus - Máscara'],
}
#comando para puxar a tabela

while True:
    resposta = input('sim/não: ').lower()

    if resposta == 'sim':
        print('\ngeneros disponiveis:')
        for genero in sugestoes.keys():
            print("-", genero.capitalize())

        genero_escolhido = input('\ndigite um genero: ').lower()

        if genero_escolhido in sugestoes:
            print('\nsugestões para', genero_escolhido.capitalize() + ':')
            for musica in sugestoes[genero_escolhido]:
                print('🎵', musica)
        else:
            print('\nFoi mal, esse genero nao esta disponivel :(')

    elif resposta == 'não':
        print('\nbele', nome ,'ate mais!')
        break

    else:
      print('\npor favor, responda apenas com "sim" ou "não".')
#comando while true/IfElse
      #finalizadoooo!!!!