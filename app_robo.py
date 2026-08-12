import os
import time
import tkinter as tk
from tkinter import messagebox
import threading 

def rodar_extracao():
    btn_executar.config(state="disabled", text="Extraindo dados...")
    lbl_status.config(text="Status: 🤖 O robô está processando os dados...", fg="#FFD700")
    
    def processo_segundo_plano():
        # Simulamos uma pequena espera de 2 segundos para o usuário ver o robô trabalhando
        time.sleep(2)
        
        try:
            # BANCO DE DADOS LOCAL (Simula os dados que viriam do portal de fornecedores)
            produtos_fornecedor = [
                {"title": "Notebook Gamer Acer Nitro", "price": 4500.00, "category": "Eletrônicos"},
                {"title": "Monitor UltraWide 29 LG", "price": 1200.00, "category": "Eletrônicos"},
                {"title": "Teclado Mecânico RGB", "price": 350.00, "category": "Periféricos"},
                {"title": "Mouse Gamer Wireless", "price": 250.00, "category": "Periféricos"},
                {"title": "Cadeira Ergonômica de Escritório", "price": 980.00, "category": "Móveis"},
                {"title": "Headset HyperX Cloud", "price": 420.00, "category": "Periféricos"},
                {"title": "Smartphone Samsung Galaxy S23", "price": 3900.00, "category": "Eletrônicos"},
                {"title": "Mesa Digitalizadora Wacom", "price": 550.00, "category": "Eletrônicos"}
            ]

            nome_arquivo = "relatorio_final_usuario.csv"
            
            # Grava a planilha de forma nativa no computador
            with open(nome_arquivo, "w", encoding="utf-8-sig") as f:
                # Escreve o cabeçalho padrão para o Excel do usuário
                f.write("Nome do Produto;Preço (R$);Categoria do Item\n")
                
                for item in produtos_fornecedor:
                    titulo = item.get("title").replace(";", "-")
                    preco = f"{item.get('price'):.2f}"
                    categoria = item.get("category")
                    
                    # Salva a linha organizada
                    f.write(f"{titulo};{preco};{categoria}\n")
            
            # Feedback visual de sucesso completo na interface
            lbl_status.config(text="Status: ✅ Automação concluída com sucesso!", fg="#4CAF50")
            messagebox.showinfo("Sucesso!", f"Planilha gerada com {len(produtos_fornecedor)} produtos!\n\nSalva em:\n{os.path.abspath(nome_arquivo)}")
            
        except Exception as e:
            lbl_status.config(text="Status: 💥 Erro ao gerar relatório.", fg="#FF5252")
            messagebox.showerror("Erro Crítico", f"Ocorreu uma falha no sistema: {e}")
            
        finalizar_interface()

    def finalizar_interface():
        btn_executar.config(state="normal", text="INICIAR PROCESSO")

    threading.Thread(target=processo_segundo_plano).start()

# CONFIGURAÇÃO VISUAL DA INTERFACE
janela = tk.Tk()
janela.title("Painel de Automação Comercial - ADS")
janela.geometry("400x300")
janela.configure(bg="#212121")

lbl_titulo = tk.Label(janela, text="ROBÔ COLETOR DE PREÇOS", bg="#212121", fg="#4CAF50", font=("Arial", 14, "bold"))
lbl_titulo.pack(pady=20)

lbl_descricao = tk.Label(janela, text="Esta ferramenta processa os dados do fornecedor,\norganiza os valores atuais e gera um relatório Excel.", bg="#212121", fg="#B0BEC5", font=("Arial", 10), justify="center")
lbl_descricao.pack(pady=10)

btn_executar = tk.Button(janela, text="INICIAR PROCESSO", command=rodar_extracao, bg="#4CAF50", fg="white", font=("Arial", 11, "bold"), width=22, height=2, cursor="hand2")
btn_executar.pack(pady=20)

lbl_status = tk.Label(janela, text="Status: 💤 Aguardando comando.", bg="#212121", fg="#90A4AE", font=("Arial", 9, "italic"))
lbl_status.pack(pady=10)

janela.mainloop()
