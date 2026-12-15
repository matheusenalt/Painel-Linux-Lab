# Painel Linux | laboratório

Serviço HTTP mínimo para praticar implantação Linux, checagem de saúde e configuração de contêineres. A interface mostra o estado do próprio serviço. A sonda `/healthz` confirma que o processo responde. Backups e volumes ficam fora deste exemplo.

```sh
python3 app.py
python3 -m unittest -v
```

Acesse [localhost:8000](http://127.0.0.1:8000). O Compose fornece um exemplo de execução sem privilégios e com porta publicada apenas no loopback.

```sh
docker compose config
docker compose up --build
```

Implementação independente, com configuração de laboratório e sem serviços de terceiros. A validação em contêiner exige um ambiente Docker dedicado.
