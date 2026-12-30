# Linha cruzada

Jogo de palavras online para seis pessoas em dois trios, na pegada do Codenames, com um papel a mais: a **Telefonista**, que faz a ponte entre quem dá a dica e quem adivinha.

**Jogar:** https://douglas2903.github.io/linha-cruzada/

- **Chefe:** vê as palavras de cada time e manda um bilhete secreto.
- **Telefonista:** vê só os trotes (as armadilhas) e transmite outra palavra, desviando deles.
- **Agente:** não vê segredo nenhum e escolhe as palavras.

Uma pessoa cria a sala, copia o convite e manda para o grupo. As regras completas estão no jogo, em "Como se joga".

## Como funciona

É uma página única, sem servidor próprio. O navegador de quem cria a sala valida as jogadas. As abas trocam mensagens por servidores MQTT públicos, cifradas com uma chave derivada do código da sala. O código da sala é curto e os servidores são de teste, então use apelidos e nada sensível.

## Alterar o jogo

`index.html` é gerado. Edite os arquivos em `src/` e rode:

```bash
python3 src/montar.py
```

- `src/fonte.html`: telas, regras da partida online e conexão.
- `src/mesa.html`: versão com uma tela só, de onde vêm o visual, a lista de palavras e o sorteio do tabuleiro.
- `src/mqtt-5.18.1.min.js`: [MQTT.js](https://github.com/mqttjs/MQTT.js), licença MIT.
