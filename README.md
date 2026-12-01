#  Infraestrutura Corporativa Isolada com Monitoramento Ativo e Autocura (Self-Healing)
Projeto prático de Engenharia de Infraestrutura, Redes, Bancos de Dados e Cibersegurança simulando um ambiente corporativo híbrido (Linux + Windows Server) protegido por firewall de borda e automação em Python

## Arquitetura da Solução

```mermaid
graph TD
    Internet((Internet / WAN)) -->|Bridge| pfSense[Firewall pfSense<br>Gateway: 10.0.0.1/24]
    
    subgraph LAN ["Rede Corporativa Isolada (10.0.0.0/24)"]
        pfSense -->|DHCP / HTTPS Admin| WinServer[Windows Server 2025<br>Estação de Gerência: 10.0.0.103]
        pfSense -->|DHCP / Filtragem| Ubuntu[Ubuntu Server 24.04<br>Servidor de Dados: 10.0.0.100]
    end

    Ubuntu --> Cron

    subgraph Interno ["Camadas Internas do Ubuntu"]
        Cron[Crontab - 1 min] -->|Executa| Python[monitor.py<br>Self-Healing]
        Python -->|TCP 127.0.0.1:3306| MySQL[(MySQL Server<br>Base: empresa_infra)]
        UFW[Firewall UFW] -.->|Bloqueia 3306 / Libera SSH 22| Python
    end
