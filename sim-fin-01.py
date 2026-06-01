import tkinter as tk

from tkinter import*

# Realiza operacao

def aos():

    numero0 = float(entrada0.get())
    numero1 = float(entrada1.get())
    numero2 = float(entrada2.get())
    numero3 = float(entrada3.get())
    numero4 = float(entrada4.get())
    numero5 = float(entrada5.get())
    numero6 = float(entrada6.get())

    soma = numero1+numero2+numero3+numero4+numero5+numero6

    saldo = numero0-soma
   
    texto_asx.config(text=f"Total das despesas: {soma}")

    texto_asx2.config(text=f"Saldo final: {saldo}")

    texto_asx3.config(text=f"EINFTRONIC")


# Cria janela

janela = tk.Tk()
janela.title("SIMULADOR FINANCEIRO-VS01")
janela.geometry("300x400")

# Cria label e define entrada Salario

label = tk.Label(janela, text="Salario")
label.pack()

entrada0 = tk.Entry(janela, width=20)
entrada0.pack()


# Cria label e define entrada 1

label = tk.Label(janela, text="Internet")
label.pack()

entrada1 = tk.Entry(janela, width=20)
entrada1.pack()

# Cria label e define entrada 2

label = tk.Label(janela, text="Energia")
label.pack()

entrada2 = tk.Entry(janela, width=20)
entrada2.pack()

# Cria label e define entrada 3

label = tk.Label(janela, text="Comida")
label.pack()

entrada3 = tk.Entry(janela, width=20)
entrada3.pack()

# Cria label e define entrada 4

label = tk.Label(janela, text="Diversao")
label.pack()

entrada4 = tk.Entry(janela, width=20)
entrada4.pack()

# Cria label e define entrada 5

label = tk.Label(janela, text="Aluquel")
label.pack()

entrada5 = tk.Entry(janela, width=20)
entrada5.pack()

# Cria label e define entrada 6

label = tk.Label(janela, text="Outros")
label.pack()

entrada6 = tk.Entry(janela, width=20)
entrada6.pack()
       
# Cria o botão para exibir a resposta
    
botao_exibir = tk.Button(janela, text="Exibir uma Resposta", command=aos)
botao_exibir.pack()

# Caixa de texto para exibir a resposta

texto_asx = tk.Label(janela, text="")
texto_asx.pack()


# Caixa de texto para exibir a resposta

texto_asx2 = tk.Label(janela, text="")
texto_asx2.pack()

texto_asx3 = tk.Label(janela, text="")
texto_asx3.pack()

