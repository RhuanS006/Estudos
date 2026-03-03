class ContaBancaria:
    def __init__(self, titular, saldo = 0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            return f"Depósito de R${valor} realizado com sucessso!."
        else:
            return "Valor de depósito inválido."
        

    def sacar(self, valor):
        if valor > 0 and valor <= self.saldo:
            self.saldo -= valor
            return f"Saque de R${valor} realizado  com sucesso!."
        elif valor > self.saldo:
            return "Saldo insuficiente para realizar o saque."
        else:
            return "Valor de saque inválido."
        
    def consultar_saldo(self):
        return f"Saldo atual: R${self.saldo}."
    
conta1 = ContaBancaria("Maria")
conta2 = ContaBancaria("Marcos", 1000)

print(f"Titular: {conta1.titular}")
print(conta1.depositar(500))
print(conta1.sacar(200))
print(conta1.consultar_saldo())

print("------------")

print(f"Titular: {conta2.titular}")
print(conta2.depositar(300))
print(conta2.sacar(150))
print(conta2.consultar_saldo())

