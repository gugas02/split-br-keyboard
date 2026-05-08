# Teclado split 44 teclas
![foto do teclado](/img/keyboard.jpeg)

Este projeto é um hand-wired teclado split desenvolvido utilizando um modulo rp2040, switches redragon low profile e o firmware kmk em micropython.

## Funcionalidades

- Split layout
- 44 teclas
- Diodeless 
- Suporte a múltiplas layers
- Personalização de teclas
- Criação de macros

## Ferramentas necessarias

1. ferro de solda.
2. impressora 3d.
3. multimetro (não é obrigatório mas ajuda a detectar problemas, pode ser substituido por um medidor de continuidade)
4. computador para gravar o firmware da placa

## Lista de materiais 

1. 2 modulos RP2040 YD Type-C 16MB. [(link de compra)](https://pt.aliexpress.com/item/1005005630743750.html)
2. 50 REDRAGON SMD RGB MX Low Profile 5.5 interruptor. [(link de compra)](https://pt.aliexpress.com/item/1005005818694764.html)
3. Fio de silicone 24AWG resistente a calor. [(link de compra)](https://pt.aliexpress.com/item/1005005888991575.html)
4. conector p2 femea PJ-320A. [(link de compra)](https://pt.aliexpress.com/item/1005007334594658.html)
5. Espaguete Termo Retratil 2mm. [(link de compra)](https://pt.aliexpress.com/item/1005005548149961.html)
6. Cabo P2 4 vias.
7. Cabo usb tipo C. (famoso cabo de carregador de android rs)

Os cabos podem ser comprados prontos, ou feitos a mão. O cabo p2 eu fiz com o fio do item 3 e conectores p2 macho [(link de compra)](https://pt.aliexpress.com/item/1005004064429956.html), se for comprar o cabo pronto certifique-se de que o cabo comprado possui 4 vias. Já o cabo usb eu reutilizei um de celular android.

## Esquema eletrico

Cada lado do teclado possui um modulo rp2040 proprio e ambos se comunicam entre si usando algum conjunto de pinos tx/rx conetados a uma entrada p2. Todos os botões tem um dos pinos conectados diretamente ao pino gnd do modulo rp2040, e o outro pino conectado diretamente a uma porta gpio do modulo rp2040, qualquer pino gpio serve desde que vc não repita o pino em dois botões no mesmo lado, porem se utilizar uma pinagem diferente da descrita abaixo será necessario ajustar o firmware no arquivo code.py do lado que ouve a alteração.

```
------ ------ ------ ------ ------                                             ------ ------ ------ ------ ------
|GP15| |GP09| |GP27| |GP22| |GP16|                                             |GP15| |GP09| |GP27| |GP22| |GP16|
------ ------ ------ ------ ------                                             ------ ------ ------ ------ ------
------ ------ ------ ------ ------                                             ------ ------ ------ ------ ------
|GP14| |GP08| |GP28| |GP26| |GP17|                                             |GP14| |GP08| |GP28| |GP26| |GP17|
------ ------ ------ ------ ------                                             ------ ------ ------ ------ ------
------ ------ ------ ------ ------        ------               ------          ------ ------ ------ ------ ------
|GP13| |GP10| |GP29| |GP21| |GP19|        |GP18|               |GP13|          |GP12| |GP10| |GP29| |GP21| |GP18|
------ ------ ------ ------ ------        ------               ------          ------ ------ ------ ------ ------
------ ------ ------ ------           ------ ------        ------ ------              ------ ------ ------ ------
|GP12| |GP11| |GP23| |GP20|           |GP04| |GP05|        |GP07| |GP06|              |GP11| |GP23| |GP20| |GP19|
------ ------ ------ ------           ------ ------        ------ ------              ------ ------ ------ ------
                                      ------ ------        ------ ------
                                      |GP06| |GP07|        |GP05| |GP04|
                                      ------ ------        ------ ------
```

No terminal p2 conectamos o pino 3v3, GP0, GP1 e GND. O pino utilizado do conector para cada pino do rp2040 não importa muito, desde que vc conecte ambos os lados do teclado da mesma forma. mas abaixo segue um rascunho de como eu fix.

```
----------          ----------          
|   p2   |_ 3v3     |   p2   |_ 3v3     
|  femea |_ GP0     |  femea |_ GP0     
|  jack  |_ GP1     |  jack  |_ GP1     
|esquerdo|_ GND     | direito|_ GND     
----------          ----------          
```

## Como montar

1. Clone o repositório.
2. Imprima os arquivos 3d com uma impressora 3d (lembre de imprimir 44 keycaps).
3. encaixe os botões no keyboard plate e solde os botões e conectores p2 no modulo rp2040 de acordo com o esquema acima.
4. Copie o ./code/upython_rp2040_yd.uf2 que é o firmware do micropython no modulo rp2040.
5. Após a reconexão do modulo copie os outros arquivos da pasta code para dentro do modulo rp2040.
6. Reconect seu rp2040 no computador e teste se as teclas funcionam
