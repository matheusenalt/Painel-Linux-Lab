# Painel Linux

Case de implantação Linux acompanhado de uma demonstração HTTP independente, com sonda de disponibilidade. O diagrama representa a evolução conceitual do laboratório.

<p><img src="assets/linux.svg" width="23" height="23" alt="linux"> <img src="assets/docker.svg" width="23" height="23" alt="docker"> <img src="assets/python.svg" width="23" height="23" alt="python"></p>

## Contexto e problema

A centralização de serviços internos exige manter acesso, persistência e manutenção previsíveis. Reiniciar um contêiner e recuperar seus dados são operações diferentes.

## Objetivos

Demonstrar uma entrada HTTP única, dependências privadas, diagnóstico de degradação e persistência independente do ciclo de vida da aplicação.

## Participação profissional

Planejei e implantei infraestrutura Linux para serviços internos, documentei as rotinas e treinei a equipe para utilizá-los. Presto suporte pontual.

## Tecnologias na experiência profissional

Linux, virtualização, Docker Compose, Caddy, MariaDB, Redis e Nextcloud.

## Tecnologias na demonstração

Linux, Docker Compose e Python na edição pública atual.

## Arquitetura conceitual

```mermaid
flowchart LR
    Cliente --> Caddy
    Caddy --> Painel[Aplicação HTTP]
    Painel --> MariaDB
    Painel --> Redis
    MariaDB --> Volume[(Volume)]
```

## Decisões técnicas

Na arquitetura conceitual, o proxy é o ponto HTTP de entrada. A aplicação fica entre duas redes, permitindo que o banco e o cache permaneçam em rede interna. O banco usa volume porque os dados precisam sobreviver ao contêiner. Para praticar virtualização, a mesma pilha pode ficar em uma VM Linux dedicada, isolando seu ciclo de manutenção do host.

## Funcionamento

A edição pública responde em HTTP e expõe a sonda /healthz. O desenho conceitual acrescenta um proxy de entrada e dependências internas, com diagnóstico separado por serviço.

## Desafios técnicos

Separar falha da aplicação de falha de dependência, controlar a prontidão na subida e manter interfaces internas inacessíveis pela porta do host.

## Competências aplicadas

Containerização, planejamento de redes, proxy reverso, gestão de configuração, persistência e diagnóstico.

## Funcionalidades

Serviço HTTP, sonda de disponibilidade, contêiner sem privilégios e publicação local em loopback.

## Instalação e execução

Use Docker Engine com o plugin Compose.

```sh
docker compose up --build -d
curl --fail-with-body http://127.0.0.1:8000/healthz
docker compose down
```

## Testes

Teste HTTP local com `python3 -m unittest -v`, configuração com `docker compose config --quiet` na versão pública. A homologação da pilha com Caddy, MariaDB e Redis depende da revisão das imagens.

## Limitações

A edição pública oferece a sonda HTTP do processo. A arquitetura com Caddy, MariaDB, Redis e rede de dados isolada é a evolução da demonstração. VM, TLS, monitoramento histórico e migração de dados ficam fora do escopo público.

## Possíveis evoluções

Adicionar métricas de latência, alertas e um exercício de migração em VM descartável.

Ícones de tecnologias do Devicon 2.18.0. [Licença dos ícones](assets/LICENSE-DEVICON.txt)
