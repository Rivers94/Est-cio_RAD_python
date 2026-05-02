import tkinter as tk
from tkinter import filedialog, messagebox, font
from tkinter.scrolledtext import ScrolledText
import os

class EditorTextoSimples:
    def __init__(self, root):
        self.root = root
        self.root.title("Editor de Texto Simples")
        self.root.geometry("800x600")
        
        # Arquivo atual
        self.arquivo_atual = None
        
        # Configurar o menu
        self.criar_menu()
        
        # Configurar a barra de ferramentas
        self.criar_barra_ferramentas()
        
        # Área de texto com scroll
        self.texto = ScrolledText(
            self.root,
            wrap=tk.WORD,  # Quebra de linha por palavras
            font=("Arial", 12),
            undo=True,     # Permitir desfazer
            autoseparators=True
        )
        self.texto.pack(expand=True, fill='both', padx=5, pady=5)
        
        # Configurar atalhos de teclado
        self.configurar_atalhos()
        
        # Atualizar título da janela
        self.atualizar_titulo()
        
        # Configurar evento de fechar janela
        self.root.protocol("WM_DELETE_WINDOW", self.sair)
        
    def criar_menu(self):
        """Cria a barra de menu"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Menu Arquivo
        menu_arquivo = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Arquivo", menu=menu_arquivo)
        menu_arquivo.add_command(label="Novo", command=self.novo_arquivo, accelerator="Ctrl+N")
        menu_arquivo.add_command(label="Abrir", command=self.abrir_arquivo, accelerator="Ctrl+O")
        menu_arquivo.add_command(label="Salvar", command=self.salvar_arquivo, accelerator="Ctrl+S")
        menu_arquivo.add_command(label="Salvar Como", command=self.salvar_como, accelerator="Ctrl+Shift+S")
        menu_arquivo.add_separator()
        menu_arquivo.add_command(label="Sair", command=self.sair, accelerator="Ctrl+Q")
        
        # Menu Editar
        menu_editar = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Editar", menu=menu_editar)
        menu_editar.add_command(label="Desfazer", command=self.desfazer, accelerator="Ctrl+Z")
        menu_editar.add_command(label="Refazer", command=self.refazer, accelerator="Ctrl+Y")
        menu_editar.add_separator()
        menu_editar.add_command(label="Recortar", command=self.recortar, accelerator="Ctrl+X")
        menu_editar.add_command(label="Copiar", command=self.copiar, accelerator="Ctrl+C")
        menu_editar.add_command(label="Colar", command=self.colar, accelerator="Ctrl+V")
        menu_editar.add_separator()
        menu_editar.add_command(label="Selecionar Tudo", command=self.selecionar_tudo, accelerator="Ctrl+A")
        
        # Menu Formatar
        menu_formatar = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Formatar", menu=menu_formatar)
        
        # Submenu Fonte
        self.fonte_atual = "Arial"
        self.tamanho_fonte = 12
        
        menu_fonte = tk.Menu(menu_formatar, tearoff=0)
        menu_formatar.add_cascade(label="Fonte", menu=menu_fonte)
        
        # Opções de fonte
        fontes = ["Arial", "Courier New", "Times New Roman", "Verdana"]
        for f in fontes:
            menu_fonte.add_command(label=f, command=lambda f=f: self.mudar_fonte(f))
        
        menu_formatar.add_separator()
        
        # Submenu Tamanho da Fonte
        menu_tamanho = tk.Menu(menu_formatar, tearoff=0)
        menu_formatar.add_cascade(label="Tamanho da Fonte", menu=menu_tamanho)
        
        for tamanho in [8, 10, 12, 14, 16, 18, 20, 24]:
            menu_tamanho.add_command(label=str(tamanho), command=lambda t=tamanho: self.mudar_tamanho(t))
        
        # Menu Ajuda
        menu_ajuda = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ajuda", menu=menu_ajuda)
        menu_ajuda.add_command(label="Sobre", command=self.sobre)
        
    def criar_barra_ferramentas(self):
        """Cria a barra de ferramentas com botões"""
        toolbar = tk.Frame(self.root, bg="lightgray", relief=tk.RAISED, bd=1)
        toolbar.pack(side=tk.TOP, fill=tk.X)
        
        # Botões
        botoes = [
            ("Novo", self.novo_arquivo),
            ("Abrir", self.abrir_arquivo),
            ("Salvar", self.salvar_arquivo),
            ("Recortar", self.recortar),
            ("Copiar", self.copiar),
            ("Colar", self.colar)
        ]
        
        for texto, comando in botoes:
            btn = tk.Button(toolbar, text=texto, command=comando, relief=tk.RAISED, bd=1)
            btn.pack(side=tk.LEFT, padx=2, pady=2)
    
    def configurar_atalhos(self):
        """Configura os atalhos de teclado"""
        self.root.bind('<Control-n>', lambda e: self.novo_arquivo())
        self.root.bind('<Control-N>', lambda e: self.novo_arquivo())
        self.root.bind('<Control-o>', lambda e: self.abrir_arquivo())
        self.root.bind('<Control-O>', lambda e: self.abrir_arquivo())
        self.root.bind('<Control-s>', lambda e: self.salvar_arquivo())
        self.root.bind('<Control-S>', lambda e: self.salvar_arquivo())
        self.root.bind('<Control-Shift-S>', lambda e: self.salvar_como())
        self.root.bind('<Control-q>', lambda e: self.sair())
        self.root.bind('<Control-Q>', lambda e: self.sair())
        self.root.bind('<Control-z>', lambda e: self.desfazer())
        self.root.bind('<Control-Z>', lambda e: self.desfazer())
        self.root.bind('<Control-y>', lambda e: self.refazer())
        self.root.bind('<Control-Y>', lambda e: self.refazer())
        self.root.bind('<Control-x>', lambda e: self.recortar())
        self.root.bind('<Control-X>', lambda e: self.recortar())
        self.root.bind('<Control-c>', lambda e: self.copiar())
        self.root.bind('<Control-C>', lambda e: self.copiar())
        self.root.bind('<Control-v>', lambda e: self.colar())
        self.root.bind('<Control-V>', lambda e: self.colar())
        self.root.bind('<Control-a>', lambda e: self.selecionar_tudo())
        self.root.bind('<Control-A>', lambda e: self.selecionar_tudo())
    
    def atualizar_titulo(self):
        """Atualiza o título da janela com o nome do arquivo"""
        if self.arquivo_atual:
            nome = os.path.basename(self.arquivo_atual)
            self.root.title(f"Editor de Texto Simples - {nome}")
        else:
            self.root.title("Editor de Texto Simples - Novo Arquivo")
    
    def novo_arquivo(self):
        """Cria um novo arquivo"""
        if self.texto.get(1.0, tk.END).strip():
            if messagebox.askyesno("Novo Arquivo", "Deseja salvar o arquivo atual?"):
                if not self.salvar_arquivo():
                    return
        
        self.texto.delete(1.0, tk.END)
        self.arquivo_atual = None
        self.atualizar_titulo()
    
    def abrir_arquivo(self):
        """Abre um arquivo existente"""
        if self.texto.get(1.0, tk.END).strip():
            if messagebox.askyesno("Abrir Arquivo", "Deseja salvar o arquivo atual?"):
                if not self.salvar_arquivo():
                    return
        
        arquivo = filedialog.askopenfilename(
            defaultextension=".txt",
            filetypes=[("Arquivos de Texto", "*.txt"), ("Todos os Arquivos", "*.*")]
        )
        
        if arquivo:
            try:
                with open(arquivo, 'r', encoding='utf-8') as f:
                    conteudo = f.read()
                self.texto.delete(1.0, tk.END)
                self.texto.insert(1.0, conteudo)
                self.arquivo_atual = arquivo
                self.atualizar_titulo()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao abrir o arquivo:\n{str(e)}")
    
    def salvar_arquivo(self):
        """Salva o arquivo atual"""
        if self.arquivo_atual:
            try:
                conteudo = self.texto.get(1.0, tk.END)
                with open(self.arquivo_atual, 'w', encoding='utf-8') as f:
                    f.write(conteudo)
                messagebox.showinfo("Sucesso", "Arquivo salvo com sucesso!")
                return True
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao salvar o arquivo:\n{str(e)}")
                return False
        else:
            return self.salvar_como()
    
    def salvar_como(self):
        """Salva o arquivo com um novo nome"""
        arquivo = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Arquivos de Texto", "*.txt"), ("Todos os Arquivos", "*.*")]
        )
        
        if arquivo:
            self.arquivo_atual = arquivo
            return self.salvar_arquivo()
        return False
    
    def sair(self):
        """Sai do editor"""
        if self.texto.get(1.0, tk.END).strip():
            resposta = messagebox.askyesnocancel("Sair", "Deseja salvar as alterações antes de sair?")
            if resposta is None:  # Cancelar
                return
            elif resposta:  # Sim
                if not self.salvar_arquivo():
                    return
        
        self.root.quit()
        self.root.destroy()
    
    def desfazer(self):
        """Desfaz a última ação"""
        try:
            self.texto.edit_undo()
        except:
            pass
    
    def refazer(self):
        """Refaz a última ação desfeita"""
        try:
            self.texto.edit_redo()
        except:
            pass
    
    def recortar(self):
        """Recorta o texto selecionado"""
        try:
            self.texto.event_generate("<<Cut>>")
        except:
            pass
    
    def copiar(self):
        """Copia o texto selecionado"""
        try:
            self.texto.event_generate("<<Copy>>")
        except:
            pass
    
    def colar(self):
        """Cola o texto da área de transferência"""
        try:
            self.texto.event_generate("<<Paste>>")
        except:
            pass
    
    def selecionar_tudo(self):
        """Seleciona todo o texto"""
        self.texto.tag_add("sel", "1.0", "end-1c")
        self.texto.mark_set("insert", "1.0")
        self.texto.see("insert")
    
    def mudar_fonte(self, fonte):
        """Muda a fonte do texto"""
        self.fonte_atual = fonte
        self.texto.config(font=(self.fonte_atual, self.tamanho_fonte))
    
    def mudar_tamanho(self, tamanho):
        """Muda o tamanho da fonte"""
        self.tamanho_fonte = tamanho
        self.texto.config(font=(self.fonte_atual, self.tamanho_fonte))
    
    def sobre(self):
        """Mostra informações sobre o programa"""
        messagebox.showinfo(
            "Sobre",
            "Editor de Texto Simples\n\n"
            "Versão: 1.0\n\n"
            "Um editor de texto básico desenvolvido em Python com Tkinter.\n\n"
            "Funcionalidades:\n"
            "• Criar, abrir e salvar arquivos\n"
            "• Desfazer/Refazer ações\n"
            "• Recortar/Copiar/Colar\n"
            "• Personalizar fonte e tamanho\n"
            "• Atalhos de teclado"
        )

def main():
    """Função principal"""
    root = tk.Tk()
    app = EditorTextoSimples(root)
    root.mainloop()

if __name__ == "__main__":
    main()