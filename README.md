#  Infraestrutura Corporativa Isolada com Monitoramento Ativo e Autocura (Self-Healing)
Projeto prático de Engenharia de Infraestrutura, Redes, Bancos de Dados e Cibersegurança simulando um ambiente corporativo híbrido (Linux + Windows Server) protegido por firewall de borda e automação em Python

## Arquitetura da Solução

```mermaid
graph TD
    Internet((Internet / WAN)) -->|Bridge| pfSense[Firewall pfSense<br>Gateway: 10.0.0.1/24]
    subgraph Rede Corporativa Isolada [LAN: 10.0.0.0/24]
        pfSense -->|DHCP / HTTPS Admin| WinServer[Windows Server 2025<br>Estação de Gerência: 10.0.0.103]
        pfSense -->|DHCP / Filtragem| Ubuntu[Ubuntu Server 24.04<br>Servidor de Dados: 10.0.0.100]
    end
    subgraph Camadas Internas Ubuntu
        Cron[Crontab - 1 min] -->|Executa| Python[monitor.py<br>Self-Healing]
        Python -->|TCP 127.0.0.1:3306| MySQL[(MySQL Server<br>Base: empresa_infra)]
        UFW[Firewall UFW] -.->|Bloqueia 3306 Externa / Libera SSH 22| Ubuntu
    end
```

##  Tecnologias e Competências Aplicadas

* **Redes e Perímetro (`pfSense` & `Netplan`):** Segmentação de rede interna (`10.0.0.0/24`), servidor DHCP, análise de tráfego TCP/IP, regras Anti-Lockout e migração do painel administrativo para **HTTPS (SSL/TLS)**.
* **Administração de Sistemas (`Ubuntu Server` & `Windows Server 2025`):** Gerenciamento de daemons (`systemd`), análise de portas (`ss`, `Test-NetConnection`), controle de permissões (`chmod`, `chown`) e privilégios granulares via `visudo`.
* **Banco de Dados (`MySQL Server`):** Provisionamento, hardening (`mysql_secure_installation`) e segregação de acesso aplicando o **Princípio do Menor Privilégio** (`monitor_bot` restrito a `127.0.0.1` com permissão apenas de `SELECT`).
* **Automação e Confiabilidade (`Python` & `Crontab`):** Script de monitoramento contínuo com tratamento de exceções (`try/except`), geração de logs auditáveis (`alerta.log`) e recuperação automática de serviço (*Self-Healing*).
* **Cibersegurança / Hardening (`UFW` & `SSH`):** Defesa em profundidade com firewall host-based bloqueando conexões externas ao banco, autenticação via chaves criptográficas **Ed25519** e bloqueio total de senhas SSH (`sshd_config.d`).

##  Como o Mecanismo de Autocura Funciona

1. O agendador nativo do Linux (`Crontab`) dispara o script `scripts/monitor.py` a cada 60 segundos.
2. O script abre um socket TCP local (`127.0.0.1:3306`) utilizando credenciais segregadas.
3. Em caso de indisponibilidade do serviço (`ConnectionRefusedError` / `Timeout`), o bloco de exceção registra o timestamp exato em `alerta.log` e aciona o `systemd` (`sudo systemctl restart mysql`) via regra específica no `/etc/sudoers` sem senha, restaurando a operação automaticamente.
