# ARA 158 · Libras Essencial

![Demonstração do ARA 158 soletrando LIBRAS no alfabeto manual](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="Logo do ARA 158 — mão estilizada em azul-céu">

**Sinais básicos e cultura surda, para dar os primeiros passos com respeito.**

Agente local e privado da família ARA (Fundamentos & Aprendizado): alfabeto
manual completo (26 letras) e 30 sinais do dia a dia descritos em texto com
cuidado, busca sem acento, soletração de nomes e quiz de estudo — tudo na sua
máquina, sem nuvem, sem telemetria, só biblioteca padrão do Python.

> ⚠️ **Ressalva importante:** material introdutório simplificado. Libras é uma
> língua viva, com variação regional, e expressão facial/corporal faz parte do
> sinal. Descrição textual não substitui aprender com pessoas surdas,
> instrutores surdos e vídeos de referência. Confira cada sinal com a
> comunidade surda antes de usá-lo como referência — e lembre que cultura
> surda se aprende em convivência, não só em cartões.

## O que ele faz

- **Alfabeto manual** — as 26 letras com configuração de mão descrita de forma
  simplificada e uma pista de memória para cada uma.
- **Sinais do dia a dia** — 30 sinais em 6 categorias (Cumprimentos, Conversa,
  Dia a dia, Pessoas, Tempo, Estudo), com descrição cautelosa e contexto de uso.
- **Buscar** — encontre sinais e letras sem se preocupar com acento
  (`agua` encontra *Água*).
- **Soletrar** — decomponha qualquer nome ou palavra letra a letra.
- **Quiz determinístico** — 5 perguntas de reconhecimento para revisar.
- **Página web própria** — dashboard escuro azul, vidro e neon azul-céu, com
  mãos estilizadas como herói e cartões tocáveis de alfabeto e sinais.

## Demonstração (saída real, determinística e offline)

```console
$ ./bin/ara158 demo
{
  "agente": "ara158",
  "data_referencia": "2026-12-16",
  "letras_alfabeto": 26,
  "sinais_dia_a_dia": 30,
  "categorias": {
    "Conversa": 7,
    "Cumprimentos": 9,
    "Dia a dia": 5,
    "Estudo": 2,
    "Pessoas": 4,
    "Tempo": 3
  },
  "soletrando_libras": ["L", "I", "B", "R", "A", "S"],
  "busca_obrigado": ["Obrigado(a)", "Obrigado pela ajuda"],
  "quiz_perguntas": 5,
  ...
}

$ ./bin/ara158 estudar exemplo/estudo.json
obrigado: Obrigado(a), Obrigado pela ajuda
ajuda: Ajuda, Obrigado pela ajuda
casa: Casa
Soletrando Thiago: T-H-I-A-G-O
```

![Print da interface do ARA 158](assets/print.png)

![Gráfico de sinais por categoria, gerado pelo próprio código](assets/grafico.svg)

## Como rodar

Requer Python 3.10+. Sem dependências.

```bash
./bin/ara158 demo                      # demonstração offline
./bin/ara158 buscar obrigado           # busca um sinal
./bin/ara158 soletrar "Seu Nome"       # soletra no alfabeto manual
./bin/ara158 estudar exemplo/estudo.json
./bin/ara158 grafico assets/grafico.svg
./bin/ara158 serve                     # http://127.0.0.1:1580
make test                              # testes (unittest)
make check                             # testes + gráfico byte a byte + demo + exemplo
```

## API local (só 127.0.0.1:1580)

| Rota | Descrição |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara158", "porta": 1580}` |
| `GET /api/demo` | a mesma demo determinística da CLI |
| `POST /api/buscar` | `{"termo": "ajuda"}` → sinais e letras encontrados |
| `POST /api/soletrar` | `{"palavra": "Oi"}` → letras com descrição e pista |

## Privacidade

Tudo roda localmente: o servidor escuta só em `127.0.0.1`, não há chamadas de
rede, CDN, fontes externas nem telemetria. Seus estudos não saem da máquina.

## Testes

12 testes cobrindo alfabeto completo, busca sem acento, soletração, quiz e
demo determinísticos, gráfico byte a byte e o servidor (health, demo, página
e POSTs). Rode `make check` numa cópia limpa para conferir.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
