import json
import re


class rede:
    def __init__(self):
        self.state = {
            "default_policy": None,
            "interfaces": {},
            "lan_network": None,
            "nat": False,
            "connection_states": [],
            "drop_invalid": False,
            "services": [],
            "blocked_ips": []
        }

    # ----------------------
    # Validações básicas
    # ----------------------
    def validar_ip(self, ip):
        try:
            partes = ip.split(".")
            if len(partes) != 4:
                return False
            for p in partes:
                if not p.isdigit() or not (0 <= int(p) <= 255):
                    return False
            return True
        except:
            return False

    def validar_cidr(self, cidr):
        try:
            ip, mascara = cidr.split("/")
            if not self.validar_ip(ip):
                return False
            if not mascara.isdigit() or not (0 <= int(mascara) <= 32):
                return False
            return True
        except:
            return False

    # -----------------------------
    # PERGUNTAS
    # -----------------------------

    def interfaces(self):
        self.state["interfaces"]["wan"] = input("Qual é a interface WAN (internet)? ")
        self.state["interfaces"]["lan"] = input("Qual é a interface LAN (rede interna)? ")

    def redeInterna(self):
        ipLan = input("Qual é a rede LAN? (ex: 192.168.1.0/24) ")

        while not self.validar_cidr(ipLan):
            print("Rede inválida!")
            ipLan = input("Digite novamente (ex: 192.168.1.0/24): ")

        self.state["lan_network"] = ipLan

    def politica(self):
        while True:
            r = input("Qual é a Política padrão (DROP/ACCEPT)? ").upper()
            if r in ["DROP", "ACCEPT"]:
                self.state["default_policy"] = r
                break
            print("Opção inválida!")

    def nat(self):
        while True:
            r = input("Deseja compartilhar a internet com a rede interna (NAT)? (sim/não) ").lower()
            if r in ["sim", "nao", "não"]:
                self.state["nat"] = (r == "sim")
                break
            print("Resposta inválida!")

    # -----------------------------
    # ESTADO DE CONEXÃO (NOVO)
    # -----------------------------
    def estadoConexao(self):
        while True:
            r = input("Deseja permitir conexões ESTABLISHED e RELATED? (recomendado) (sim/não) ").lower()

            if r in ["sim", "nao", "não"]:
                if r == "sim":
                    self.state["connection_states"] = ["ESTABLISHED", "RELATED"]
                break
            print("Resposta inválida!")

        while True:
            r = input("Deseja bloquear pacotes INVALID? (sim/não) ").lower()

            if r in ["sim", "nao", "não"]:
                self.state["drop_invalid"] = (r == "sim")
                break
            print("Resposta inválida!")

    # -----------------------------
    # SERVIÇOS
    # -----------------------------
    def servicos(self):
        while True:
            r = input("Deseja adicionar um serviço? (sim/não) ").lower()

            if r != "sim":
                break

            servico = {}

            servico["name"] = input("Nome do serviço: ")

            # porta
            while True:
                porta = input("Porta: ")
                if porta.isdigit() and 1 <= int(porta) <= 65535:
                    servico["port"] = int(porta)
                    break
                print("Porta inválida!")

            # protocolo
            while True:
                proto = input("Protocolo (tcp/udp): ").lower()
                if proto in ["tcp", "udp"]:
                    servico["protocol"] = proto
                    break
                print("Protocolo inválido!")

            # acesso
            while True:
                acesso = input("Quem pode acessar? (lan/any/ip): ").lower()

                if acesso == "lan":
                    servico["allowed_from"] = ["lan"]
                    break

                elif acesso == "any":
                    servico["allowed_from"] = ["any"]
                    break

                elif acesso == "ip":
                    ip = input("Digite o IP permitido: ")
                    while not self.validar_ip(ip):
                        print("IP inválido!")
                        ip = input("Digite o IP permitido: ")
                    servico["allowed_from"] = [ip]
                    break

                else:
                    print("Opção inválida!")

            self.state["services"].append(servico)

    # -----------------------------
    # BLOQUEIO DE IP
    # -----------------------------
    def bloquearIps(self):
        while True:
            r = input("Deseja bloquear algum IP? (sim/não) ").lower()

            if r != "sim":
                break

            ip = input("Digite o IP a bloquear: ")

            while not self.validar_ip(ip):
                print("IP inválido!")
                ip = input("Digite o IP a bloquear: ")

            self.state["blocked_ips"].append(ip)

    # -----------------------------
    # EXECUÇÃO
    # -----------------------------
    def executar(self):
        self.interfaces()
        self.redeInterna()
        self.politica()
        self.nat()
        self.estadoConexao()
        self.servicos()
        self.bloquearIps()

        print("\nConfiguração final:")
        print(json.dumps(self.state, indent=2))


# ----------------------
# MAIN
# ----------------------
if __name__ == "__main__":
    user = rede()
    user.executar()