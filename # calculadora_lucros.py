# calculadora_lucros.py

def calcular_lucro(receita, custo):
    """
    Calcula o lucro bruto.
    
    Args:
        receita (float): Valor da receita
        custo (float): Valor do custo
    
    Returns:
        float: Lucro bruto
    """
    return receita - custo


def calcular_margem_lucro(lucro, receita):
    """
    Calcula a margem de lucro em percentual.
    
    Args:
        lucro (float): Valor do lucro
        receita (float): Valor da receita
    
    Returns:
        float: Margem de lucro em %
    """
    if receita == 0:
        return 0
    return (lucro / receita) * 100


def main():
    print("=" * 40)
    print("🧮 CALCULADORA DE LUCROS")
    print("=" * 40)
    
    try:
        # Entrada de dados
        receita = float(input("\n📊 Digite a receita (R$): "))
        custo = float(input("💸 Digite o custo (R$): "))
        
        # Validação
        if receita < 0 or custo < 0:
            print("❌ Valores não podem ser negativos!")
            return
        
        # Cálculos
        lucro = calcular_lucro(receita, custo)
        margem = calcular_margem_lucro(lucro, receita)
        
        # Resultados
        print("\n" + "=" * 40)
        print("📈 RESULTADO")
        print("=" * 40)
        print(f"Receita:        R$ {receita:,.2f}")
        print(f"Custo:          R$ {custo:,.2f}")
        print(f"Lucro:          R$ {lucro:,.2f}")
        print(f"Margem de Lucro: {margem:.2f}%")
        print("=" * 40)
        
        # Feedback
        if lucro > 0:
            print("✅ Parabéns! Você tem lucro!")
        elif lucro == 0:
            print("⚠️  Você está no ponto de equilíbrio!")
        else:
            print("❌ Atenção! Você está com prejuízo!")
    
    except ValueError:
        print("❌ Erro! Digite valores numéricos válidos.")


if __name__ == "__main__":
    main()