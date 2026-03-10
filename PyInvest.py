import math
import random
import datetime
import statistics
import locale

locale.setlcole(locale.LC_ALL, 'pt_BR.UTF-8')

#entrada
capital = float(input('Capital Inicial: '))
aporte = float(input('Aporte mensal: '))
meses = int(input('Prazo em meses: '))
cdi_anual = float(input('CDI anual (%): '))
perc_cdb = float(input('Percentual do CDI (%) '))
perc_lci = float(input('Percentual de LCI (%) '))
taxa_fii = float(input('Rentabilidade mensal do FII (%) '))
meta = float(input('Meta financeira (R$) '))

#conversao CDI
cdi_mensal = math.pow((1 + cdi_anual), 1/12 ) -1 

#Total Investido
total_investido = capital + (aporte * meses)
 
 #CDB
taxa_cdb = cdi_mensal * perc_cdb
montante_cdb = (capital * math.pow((1 + taxa_cdb), meses) + (aporte * meses))
lucro_cdb = montante_cdb - total_investido
montante_cdb_liquido = total_investido + (lucro_cdb * 0.85)

#LCI
taxa_lci = cdi_mensal * perc_lci
montante_lci = (capital * math.pow((1 + taxa_lci),meses)+ (aporte * meses))

#Poupanca
taxa_poupanca = 0.005
montante_poupanca = (capital * math.pow((1+taxa_poupanca),meses) +(aporte * meses))

#FII - Simulacao