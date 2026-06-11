class Usuario:
    def __init__(self, id_usuario: int, nome: str, email: str, senha: str):
       
        self.id = id_usuario
        self.nome = nome
        self.email = email
        self.senha = senha  

    def __str__(self) -> str:
       
        return f"Usuário [{self.id}]: {self.nome} | E-mail: {self.email}"

    def verificar_senha(self, senha_tentativa: str) -> bool:
        
        if self.senha == senha_tentativa:
            print(f"[Login] Usuário '{self.nome}' autenticado com sucesso!")
            return True
        print(f"[Alerta] Senha incorreta para o usuário '{self.nome}'.")
        return False

    def atualizar_email(self, novo_email: str):
       
        if "@" in novo_email:
            self.email = novo_email
            print(f"[Sucesso] E-mail de {self.nome} atualizado para: {novo_email}")
        else:
            print(f"[Erro] O e-mail '{novo_email}' é inválido.")


class Categoria:
    def __init__(self, id_categoria: int, nome: str, descricao: str, limite_mensal: float):
     
        self.id = id_categoria
        self.nome = nome
        self.descricao = descricao
        self.limite_mensal = limite_mensal

    def __str__(self) -> str:
       
        return f"Categoria [{self.id}]: {self.nome} | Limite Mensal: R$ {self.limite_mensal:.2f}"


    def atualizar_limite(self, novo_limite: float):
  
        if novo_limite >= 0:
            self.limite_mensal = novo_limite
            print(f"[Orçamento] Novo limite da categoria '{self.nome}': R$ {self.limite_mensal:.2f}")
        else:
            print("[Erro] O limite mensal não pode ser negativo.")

    def verificar_meta(self, valor_gasto: float) -> bool:
        
        if valor_gasto > self.limite_mensal:
            print(f"[ALERTA] Alerta de Gastos! Você gastou R$ {valor_gasto:.2f} na categoria '{self.nome}' (Limite: R$ {self.limite_mensal:.2f}).")
            return True
        print(f"[OK] Gastos de R$ {valor_gasto:.2f} estão dentro do limite para '{self.nome}'.")
        return False
    
class Movimentacao:
    def __init__(self, id_mov: int, valor: float, data: str, descricao: str, tipo: str, usuario_id: int, categoria_id: int):
      
        self.id = id_mov
        self.valor = valor          
        self.data = data            
        self.descricao = descricao
        self.tipo = tipo.upper()    
        self.usuario_id = usuario_id
        self.categoria_id = categoria_id

    def __str__(self) -> str:
       
        sinal = "+" if self.tipo == "RECEITA" else "-"
        return f"Movimentação [{self.id}] - Data: {self.data} | {self.descricao} | Valor: {sinal}R$ {self.valor:.2f} ({self.tipo})"

    
    def alterar_valor(self, novo_valor: float):
   
        if novo_valor > 0:
            print(f"[Ajuste] Alterando valor da mov. {self.id} de R$ {self.valor:.2f} para R$ {novo_valor:.2f}")
            self.valor = novo_valor
        else:
            print("[Erro] O valor da movimentação deve ser maior que zero.")

    
    def exibir_extrato_linha(self) -> str:
       
        sinal = "(+)" if self.tipo == "RECEITA" else "(-)"
        return f"{self.data} | {self.descricao:<20} | {sinal} R$ {self.valor:>8.2f}"



if __name__ == "__main__":
    print("--- SISTEMA FINANCEIRO: INSTANCIANDO OBJETOS ---\n")

   
    user1 = Usuario(1, "Alice Silva", "alice@email.com", "senha123")
    user2 = Usuario(2, "Bruno Costa", "bruno@email.com", "bruno2026")

    
    cat1 = Categoria(10, "Alimentação", "Gastos com supermercado e delivery", 600.00)
    cat2 = Categoria(20, "Lazer", "Cinema, shows e viagens", 300.00)

    
    mov1 = Movimentacao(100, 55.90, "2026-06-01", "Almoço de domingo", "DESPESA", user1.id, cat1.id)
    mov2 = Movimentacao(101, 2500.00, "2026-06-05", "Salário Mensal", "RECEITA", user1.id, cat2.id)

   
    print("--- Dados Cadastrados (Método __str__) ---")
    print(user1)
    print(user2)
    print(cat1)
    print(cat2)
    print(mov1)
    print(mov2)
    print("-" * 60)

    print("\n--- Testando Métodos: Classe 'Usuario' ---")
    user1.verificar_senha("senha_errada")  
    user1.verificar_senha("senha123")     
    user2.atualizar_email("bruno.novo@provedor.com")

    print("\n--- Testando Métodos: Classe 'Categoria' ---")
    cat1.atualizar_limite(750.00)
    cat2.verificar_meta(350.00)            

    print("\n--- Testando Métodos: Classe 'Movimentacao' ---")
    mov1.alterar_valor(62.50)             
    print("\nVisualização no Extrato Dinâmico:")
    print(mov1.exibir_extrato_linha())
    print(mov2.exibir_extrato_linha())
    print("-" * 60)