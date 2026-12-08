valor = float(input("Digite o valor da compra: "))
pagamento = input("Digite a forma de pagamento (P=pix, C=cartão, PA3=parcelado em até 3 vezes, PA+3= parcelado em mais de 3 vezes" \
"): ")


if pagamento =="P":
    desconto = valor * 0.10
    valor_final = valor - desconto
    print(f"O valor final da compra é de: R$ {valor_final:}")

elif pagamento == "c":
    desconto = valor *0.05
    valor_final = valor - desconto
    print(f"O valor final da compra é de: R$ {valor_final:}")

elif pagamento == "PA3":
    valor_final = valor
    print(f"O valor final da compra é de: R$ {valor_final:}")

elif pagamento == "PA+3":
    juros = valor * 0.15
    valor_final = valor + juros
    print(f"O valor final da compra é de: R$ {valor_final:}")
