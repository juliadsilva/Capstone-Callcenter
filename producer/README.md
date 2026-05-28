# Producer - Simulador de Eventos de Call Center

Este módulo é responsável por simular eventos de uma operação de call center em tempo real e publicá-los em um tópico Kafka. Ele representa a etapa inicial do pipeline de dados do projeto Capstone, gerando mensagens que serão consumidas pelas próximas camadas de processamento, persistência e visualização.

---

## Objetivo

O objetivo deste componente é gerar eventos fictícios que reproduzam o comportamento operacional de um call center, permitindo alimentar um pipeline de dados em streaming para análise de métricas em tempo real.

Entre os eventos simulados, estão:

- chamada recebida (`call_received`)
- chamada atendida (`call_answered`)
- chamada finalizada (`call_finished`)
- operador em pausa (`agent_pause`)

Esses eventos são enviados em formato JSON para o Kafka, servindo como entrada para as próximas etapas do projeto.

---

## Papel deste módulo no projeto

Dentro da arquitetura do Capstone, este repositório corresponde à parte prática do **Integrante 1**, responsável por:

- simular dados operacionais de call center
- gerar eventos em tempo real
- publicar mensagens em um tópico Kafka
- apoiar a definição inicial do contrato de dados do pipeline

Este módulo é a **origem dos dados** da solução.

---

## Arquitetura do fluxo

O fluxo completo do projeto segue a seguinte lógica:

```text
Simulador de chamadas
        ↓
      Kafka
        ↓
 Consumer / Processamento
        ↓
  Banco de Dados
        ↓
 Dashboard / BI
```

Neste repositório, o foco é exclusivamente a primeira etapa: **simulação e publicação dos eventos**.

---

## Estrutura do projeto

```bash
producer/
├── .env
├── config.py
├── event_generator.py
└── main.py
```

### Descrição dos arquivos

- **`.env`**  
  Arquivo com variáveis de ambiente, como broker Kafka, tópico e intervalo entre eventos.

- **`config.py`**  
  Responsável por carregar as configurações do ambiente.

- **`event_generator.py`**  
  Contém a lógica para geração dos eventos simulados do call center.

- **`main.py`**  
  Script principal que inicializa o producer e envia os eventos para o Kafka.

---

## Tecnologias utilizadas

- **Python**
- **Apache Kafka**
- **Docker**
- **Faker**
- **python-dotenv**
- **kafka-python**

---

## Pré-requisitos

Antes de executar este módulo, você precisa ter instalado/configurado:

- Python 3.10+  
- Docker Desktop  
- Docker Compose  
- Kafka e Zookeeper em execução localmente via Docker  
- Tópico Kafka criado para publicação das mensagens  

---

## Configuração de ambiente

Crie um arquivo `.env` na pasta `producer/` com o seguinte conteúdo:

```env
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
KAFKA_TOPIC=call-center-events
EVENT_INTERVAL_SECONDS=2
```

### Significado das variáveis

- **`KAFKA_BOOTSTRAP_SERVERS`**: endereço do broker Kafka local
- **`KAFKA_TOPIC`**: nome do tópico onde os eventos serão publicados
- **`EVENT_INTERVAL_SECONDS`**: intervalo entre eventos simulados

---

## Subindo a infraestrutura local

A infraestrutura do Kafka pode ser executada via Docker Compose na pasta `docker/`.

### 1. Subir os containers

```powershell
cd ..\docker
docker compose up -d
```

### 2. Verificar se os containers estão rodando

```powershell
docker ps
```

Você deve visualizar containers como:

- `zookeeper`
- `kafka`

### 3. Criar o tópico Kafka

```powershell
docker exec -it kafka kafka-topics --create --topic call-center-events --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
```

### 4. Validar os tópicos disponíveis

```powershell
docker exec -it kafka kafka-topics --list --bootstrap-server localhost:9092
```

---

## Instalação de dependências

Na pasta `producer/`, instale as dependências com:

```powershell
pip install python-dotenv Faker kafka-python==2.3.1
```

> Se desejar maior reprodutibilidade, recomenda-se criar um `requirements.txt`.

### Exemplo de `requirements.txt`

```txt
python-dotenv
Faker
kafka-python==2.3.1
```

---

## Como executar o Producer

Volte para a pasta `producer/` e rode:

```powershell
python .\main.py
```

Se tudo estiver configurado corretamente, o script deverá se conectar ao Kafka e publicar eventos no tópico definido.

---

## Como validar se está funcionando

### Opção 1 — Consumir eventos pelo terminal

Abra outro terminal e execute:

```powershell
docker exec -it kafka kafka-console-consumer --topic call-center-events --from-beginning --bootstrap-server localhost:9092
```

Se o producer estiver funcionando, os eventos enviados aparecerão nesse terminal.

---

## Exemplo de evento publicado

```json
{
  "call_id": "1001",
  "agent_id": "A12",
  "queue": "vendas",
  "event": "call_received",
  "timestamp": "2026-05-28T17:10:00"
}
```

---

## Eventos suportados

Os eventos esperados para este módulo são:

### 1. `call_received`
Representa a entrada de uma chamada na fila.

### 2. `call_answered`
Representa o momento em que um operador atende a chamada.

### 3. `call_finished`
Representa o encerramento do atendimento.

### 4. `agent_pause`
Representa um operador temporariamente indisponível.

---

## Contrato de dados

A recomendação é que todos os componentes do projeto utilizem um JSON padronizado para facilitar a integração entre os módulos.

### Estrutura mínima recomendada

```json
{
  "call_id": "1001",
  "agent_id": "A12",
  "queue": "vendas",
  "event": "call_received",
  "timestamp": "2026-05-28T17:10:00"
}
```

### Campos sugeridos

- **`call_id`**: identificador da chamada
- **`agent_id`**: identificador do operador
- **`queue`**: fila da chamada (vendas, suporte, financeiro etc.)
- **`event`**: tipo do evento
- **`timestamp`**: data/hora do evento em formato ISO

### Campos opcionais para evolução futura

- `customer_id`
- `wait_seconds`
- `service_seconds`
- `status`

Esses campos podem facilitar o cálculo posterior de métricas como:

- SLA
- TMA
- fila
- produtividade
- abandono

---

## Estado atual do módulo

Atualmente, o módulo já consegue:

- conectar no Kafka local
- publicar eventos no tópico `call-center-events`
- validar a publicação por meio de um consumer Kafka

---

## Evoluções recomendadas

As próximas melhorias sugeridas para este módulo são:

- transformar o `main.py` em um simulador contínuo
- utilizar o `event_generator.py` para gerar múltiplos eventos automaticamente
- simular fluxos completos de atendimento
- incluir abandono de chamadas (`call_abandoned`)
- adicionar logs mais detalhados
- criar `requirements.txt`
- containerizar o próprio producer
- adicionar testes automatizados

---

## Exemplo de evolução esperada

Em uma versão mais madura, o producer poderá:

1. gerar uma chamada recebida  
2. gerar o atendimento dessa chamada  
3. gerar o encerramento  
4. repetir o processo continuamente  

Isso permitirá simular o comportamento da operação em tempo real e alimentar melhor as próximas etapas do projeto.

---

## Troubleshooting

### 1. O Kafka não sobe no Docker
Verifique se os containers `zookeeper` e `kafka` estão rodando:

```powershell
docker ps
```

Se necessário, veja os logs:

```powershell
docker logs kafka
docker logs zookeeper
```

### 2. O tópico não existe
Crie o tópico manualmente:

```powershell
docker exec -it kafka kafka-topics --create --topic call-center-events --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
```

### 3. O producer Python não conecta
Confirme o valor do `.env`:

```env
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
```

### 4. O consumer não recebe mensagens
Verifique:
- se o tópico está correto
- se o Kafka está rodando
- se o `main.py` executou sem erro
- se o producer está apontando para o broker certo

---

## Resultado esperado na apresentação

Na demonstração do projeto, este módulo deve mostrar que:

- o simulador gera eventos do call center
- o Kafka recebe essas mensagens
- o pipeline está pronto para alimentar as etapas seguintes

Isso ajuda a dar clareza à arquitetura e mostra o funcionamento real da origem dos dados.

---