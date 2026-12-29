# Lista de efeitos da peca (lida pelo mix.py). (som, tempo do Reel, ancora, dB de pico, passa-altas Hz). B = compasso, DUR = duracao.
# P: o PICO do som cai no tempo (pancada, passagem rente) | I: o som COMECA no tempo (rastro, cama) | F: o som ACABA no tempo (reverso que chega na pancada)
# C_: o CORPO do som cai no tempo (sopro, travessia: o pico engana). Extras: dura = corta apos tantos s | lado=(de,ate), -1 esquerda e +1 direita | entra = subida em s
# Voz e musica mandam: detalhe -20 a -28, gesto -15 a -20, pancada grande -7 a -12. Passa-altas 200+ em tudo que nao e pancada: o grave e da musica.
P=lambda n,t,d,h=200,dura=None,lado=None,entra=None:(n,t,'pico',d,h,dura,lado,entra)
C_=lambda n,t,d,h=200,dura=None,lado=None,entra=None:(n,t,'corpo',d,h,dura,lado,entra)
I=lambda n,t,d,h=200,dura=None,lado=None,entra=None:(n,t,'inicio',d,h,dura,lado,entra)
F=lambda n,t,d,h=200,dura=None,lado=None,entra=None:(n,t,'fim',d,h,dura,lado,entra)
# Exemplo (motor/src/x_domino.js): uma puxa outra. Troque pelos da peca, um bloco por cena.
import random;_r=random.Random(5)
_fila=lambda a,b,passo,d:[P(f'domino_{1+i%2}',a+i*passo+_r.uniform(-.006,.006),d+_r.uniform(-4,1),500) for i in range(int((b-a)/passo))]   # a fila: tiques desiguais, nunca metralhadora
T1,TE,T2=.235,1.06*B,2.8*B   # a primeira bate na segunda | a onda entra na palavra | a fila encontra a corrente grande
EV=[
# 01 a primeira cai, a camera corre e sobe; a palavra vira em tres puxoes
F('reverso_1',DUR-.01,-13,200),P('pancada_1',.01,-9,60),P('bloco_1',T1,-11,200),*_fila(T1+.05,TE,.052,-17),I('sobe_1',.86*B,-17,200),*[e for k in range(3) for e in _fila(TE+k*.25*B,TE+(k+.8)*.25*B,.030,-22+k)],
# 02 mergulha, as pecas crescem e caem, cada uma mais grave que a anterior
P('mergulho_1',2.62*B,-13,200),*_fila(2.05*B,T2,.050,-21),*[P('bloco_1',b*B,-16+k,220-22*k) for k,b in enumerate((2.875,3,3.125,3.25,3.5))],P('pancada_2',3.5*B,-15,90),P('pancada_2',4*B,-11,80),P('volta_1',3.7*B,-15,180),
# 03 a ultima bate no C, o C no A, o A no I, o I na lente
P('laje_2',4.75*B,-10,70),P('laje_1',5.25*B,-7,50),P('laje_2',5.5*B,-6,50),P('mergulho_2',5.62*B,-15,150),P('laje_1',5.75*B,-6,45),
]
# Realce do grave da propria musica nas pancadas: (tempo, dB). Nunca somar outro sub em cima do 808 (anula por fase).
REALCE=[(.05,2)]
