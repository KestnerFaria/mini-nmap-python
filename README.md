# 🔍 Mini Nmap em Python

Scanner de portas TCP desenvolvido em Python para estudos práticos de **Pentest** e **Segurança Ofensiva**.

Este projeto simula funcionalidades básicas do Nmap, com foco em **reconhecimento e enumeração**, etapas iniciais de um teste de invasão.

---

## 🚀 Funcionalidades

- Scanner de portas TCP
- Timeout configurável
- Lista de portas mais comuns
- Banner Grabbing
- Multithreading para melhor performance
- Execução via linha de comando (CLI)
- Geração de relatório em arquivo `.txt`

---

## 🛠 Tecnologias Utilizadas

- Python 3
- Socket
- ThreadPoolExecutor
- argparse

---

## ▶️ Como executar

```bash
cd scanner
python scanner.py -t scanme.nmap.org --threads 100 -o report.txt
```

---

## 🎯 Objetivo do Projeto

Projeto desenvolvido para **aprendizado prático em Pentest**, com foco em:

- Reconhecimento de serviços
- Enumeração de portas
- Automação de tarefas de segurança
- Desenvolvimento de ferramentas próprias

---

## ⚠️ Aviso Legal

Este projeto é destinado **exclusivamente para fins educacionais**.  
Utilize apenas em ambientes autorizados ou de sua propriedade.

---

## 📚 O que aprendi

- Funcionamento do protocolo TCP
- Uso de sockets em Python
- Enumeração de serviços
- Paralelismo com threads
- Organização de código para projetos de segurança
