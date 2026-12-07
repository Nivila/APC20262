# Trabalho final de APC; Dados PDAD2024

import os
import datetime
import pandas as pd
import matplotlib.pyplot as plt

print ('Carregando os dados, aguarde...')
moradores = pd.read_csv('moradores.csv', sep=';', decimal=',')
domicilios = pd.read_csv('domicilios.csv', sep=';', decimal=',')

# mesma ordem do menu de regioes
# os codigos estao no dicionario de variaveis, aba anexo_1
nomesRegioes = ['Ceilândia', 'Gama', 'Sobradinho', 'Taguatinga', 'Águas Claras', 'Arniqueiras', 'Samambaia', 'Vicente Pires', 'Recanto das Emas', 'Riacho Fundo I', 'Riacho Fundo II']
codigosRegioes = [5309, 5302, 5305, 5303, 5320, 5333, 5312, 5330, 5315, 5317, 5321]

# mesma ordem do menu de temas
nomesTemas = ['Renda domiciliar per capita (R$)', 'Pessoas de 25+ anos com ensino superior completo (%)', 'Trabalhadores que usam transporte público (%)', 'Domicílios próprios já quitados (%)', 'Moradores com plano de saúde (%)']
temasArquivo = ['renda_per_capita', 'ensino_superior', 'transporte_publico', 'domicilios_quitados', 'plano_de_saude']

print ('\t========== Sistema Comparativo da PDAD 2024 ==========\n')

var = None
varTema = []
varReg = []
while True:
	os.system('cls')
	print ('\nRegião administrativas selecionada: %s' % str(varReg))
	print ('Tema selecionado: %s' % str(varTema))
	print ('Digite um número')
	print ('1. Selecione o tema')
	print ('2. Selecione as regiões administrativas')
	print ('3. Imprimir relatório em PDF\n')
	print ('0.Encerrar programa\n')
	var = input ()
	if var == '0':
		print('Programa encerrado pelo usuário!')
		break
	elif var == '1':
		os.system('cls')
		print ('\t========== Temas diponíveis ==========\n')
		print('1.Renda domicilar per capita (R$)')
		print('2.Pessoas de 25+ anos com ensino superior completo (%)')
		print('3.Trabalhadores que usam transporte público (%)')
		print('4.Domicílios próprios já quitados (%)')
		print('5.Moradores com plano de saúde (%)\n')
		print('0. Retornar ao menu principal\n')
		while True:
			varTemp = input ()	#Variável Temporária
			if varTemp in varTema:
				print ('\nTema já selecionado, escolha um tema diferente:\n') #Usuário repetiu valor
			elif varTemp in ['1', '2', '3', '4', '5']:
				varTema.append (varTemp)	#Coloca no fim da lista
				break
			elif varTemp == '0':
				break
			else:
				print ('Digite um número entre 1 e 5\n')
	elif var == '2':
		os.system('cls')
		print ('\t========== Regiões administrativas ==========\n')
		print('1.Ceilândia')
		print('2.Gama')
		print('3.Sobradinho')
		print('4.Taguatinga')
		print('5.Águas Claras')
		print('6.Arniqueiras')
		print('7.Samambaia')
		print('8.Vicente Pires')
		print('9.Recanto das Emas')
		print('10.Riacho Fundo I')
		print('11.Riacho Fundo II\n')
		print('0. Retornar ao menu principal\n')
		while True:
			varTemp = input ()
			if varTemp in varReg:
				print ('\nRegião já selecionada, escolha uma região diferente:\n') #Usuário repetiu valor
			elif varTemp in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']:
				varReg.append (varTemp)
				break
			elif varTemp == '0':
				break
			else:
				print ('Digite um número entre 1 e 11\n')
	elif var == '3':
		if len(varTema) == 0:
			print ('\nSelecione ao menos um tema (opção 1)')
		elif len(varReg) < 2:
			print ('\nSelecione ao menos duas regiões administrativas (opção 2)')
		else:
			for tema in varTema:	#Um PDF para cada tema
				nomes = []
				valores = []
				for reg in varReg:
					codigo = codigosRegioes[int(reg) - 1]
					mor = moradores[moradores['localidade'] == codigo]	#so os moradores dessa regiao
					dom = domicilios[domicilios['localidade'] == codigo]	#so os domicilios dessa regiao

					# Tema 1: renda
					if tema == '1':
						comRenda = dom[dom['renda_domiciliar_pc'] != 99999]
						# .mean() calcula a media da coluna
						valor = comRenda['renda_domiciliar_pc'].mean()

					# Tema 2: ensino superior
					elif tema == '2':
						# passo 1: so quem tem 25 anos ou mais
						adultos = mor[mor['idade_calculada'] >= 25]
						fezFaculdade = adultos[adultos['H11'] >= 14]
						fezFaculdade = fezFaculdade[fezFaculdade['H11'] <= 17]
						formados = fezFaculdade[fezFaculdade['H12'] == 1]
						valor = len(formados) / len(adultos) * 100

					# Tema 3: transporte publico
					elif tema == '3':
						# 99999 = nao trabalha, entao tiro essas pessoas
						trabalhadores = mor[mor['I09_9'] != 99999]
						# 1 = onibus e 4 = metro
						vaiDeOnibus = trabalhadores[trabalhadores['I09_9'] == 1]
						vaiDeMetro = trabalhadores[trabalhadores['I09_9'] == 4]
						usaPublico = len(vaiDeOnibus) + len(vaiDeMetro)
						valor = usaPublico / len(trabalhadores) * 100

					# Tema 4: casa propria quitada
					elif tema == '4':
						# coluna B03 = situacao da casa, 1 = propria e ja paga
						quitados = dom[dom['B03'] == 1]
						valor = len(quitados) / len(dom) * 100

					# Tema 5: plano de saude
					else:
						# coluna G05 = tem plano de saude, 1 = sim
						temPlano = mor[mor['G05'] == 1]
						valor = len(temPlano) / len(mor) * 100

					# guardo o nome da regiao e o valor nas listas do grafico
					nomes.append (nomesRegioes[int(reg) - 1])
					valores.append (round(valor, 1))	#round arredonda para 1 casa decimal

				# Montando o grafico
				hoje = str(datetime.date.today())
				tituloTema = nomesTemas[int(tema) - 1]

			
				cabecalho = 'Sistema Comparativo da PDAD 2024\n'
				cabecalho = cabecalho + 'Autor: Nívila Horrana\n'
				cabecalho = cabecalho + 'Desenvolvido em dezembro de 2026\n'
				cabecalho = cabecalho + 'Data: ' + hoje

				plt.figure(figsize=(8, 10))	#tamanho da folha (largura, altura)
				plt.title(cabecalho)
				barras = plt.bar(nomes, valores)	#grafico de barras
				plt.bar_label(barras)	
				plt.ylabel(tituloTema)
				plt.xlabel('\nGráfico 1. ' + tituloTema + ' entre regiões do DF')	
				plt.xticks(rotation=30)	
				plt.tight_layout()	#ajusta para nada ficar cortado

				nomeArquivo = 'relatorio_comparativo_' + temasArquivo[int(tema) - 1]
				for n in nomes:
					nomeArquivo = nomeArquivo + '_' + n
				nomeArquivo = nomeArquivo + '_' + hoje + '.pdf'

				plt.savefig(nomeArquivo)	#salva o grafico no arquivo PDF
				plt.close()	#fecha o grafico para comecar o proximo do zero
				print ('Arquivo gerado: ' + nomeArquivo)
			print('Relatório gerado com sucesso :D')
		input ('\nPressione Enter para continuar...')
	else:
		print ('Digite um número entre 0 e 3')
		input ('\nPressione Enter para continuar...')