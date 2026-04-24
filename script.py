#ex 1

n = int(input("informe um numero: "))
for i in range(1, n+1):
    if n % i == 0:
        print(i)

#ex 2

soma = 0

for i in range(1, 1000):
    if i % 3 == 0 or i % 5 == 0:
        soma += i

print("A soma é:", soma)'''

#ex 3

'''salario = 2000

for i in range(2016, 2026):
    salario *= 1.015

print(f"Salário em 2026: R$ {salario:.2f}")

#ex 4

def eh_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def primos_ate_um_milhao(limite):
    for num in range(2, limite + 1):
        if eh_primo(num):
            print(num)


primos_ate_um_milhao(1_000_000)







