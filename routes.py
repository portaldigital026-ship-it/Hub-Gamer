from flask import render_template, redirect, url_for
import database

def configurar_rotas(app):

    # 1. ROTA PRINCIPAL: CARREGA O DASHBOARD COM DADOS DO BANCO
    @app.route('/')
    def index():
        conn = database.conectar()
        cursor = conn.cursor()

        # Busca os dados do aluno logado (João Pedro ID 1)
        cursor.execute("SELECT * FROM alunos WHERE id = 1")
        aluno_row = cursor.fetchone()
        aluno = dict(aluno_row)
        aluno['ranking'] = 1  # Definição estática para o topo do ranking

        # Busca as badges reais do banco
        cursor.execute("SELECT titulo, raridade FROM badges WHERE aluno_id = 1")
        badges = [dict(row) for row in cursor.fetchall()]

        # Busca as missões dinâmicas do banco
        cursor.execute("SELECT id, titulo, xp, status FROM missoes WHERE aluno_id = 1")
        missoes = [dict(row) for row in cursor.fetchall()]

        # Busca os itens comprados (Inventário) dinâmico
        cursor.execute("SELECT item_nome FROM inventario WHERE aluno_id = 1")
        inventario = [dict(row) for row in cursor.fetchall()]

        conn.close()

        return render_template(
            'index.html',
            aluno=aluno,
            badges=badges,
            missoes=missoes,
            inventario=inventario
        )

    # 2. ROTA DA RECOMPENSA DIÁRIA: Adiciona +100 moedas ao saldo
    @app.route('/recompensa', methods=['POST'])
    def recompensa():
        conn = database.conectar()
        cursor = conn.cursor()
        cursor.execute("UPDATE alunos SET moedas = moedas + 100 WHERE id = 1")
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    # 3. ROTA DA LOJA GAMER: Deduz moedas e adiciona o item ao inventário
    @app.route('/comprar/<item_nome>/<int:preco>', methods=['POST'])
    def comprar(item_nome, preco):
        conn = database.conectar()
        cursor = conn.cursor()
        
        cursor.execute("SELECT moedas FROM alunos WHERE id = 1")
        moedas_atuais = cursor.fetchone()['moedas']
        
        if moedas_atuais >= preco:
            # Desconta o valor do saldo do aluno
            cursor.execute("UPDATE alunos SET moedas = moedas - ? WHERE id = 1", (preco,))
            # Insere o item na tabela de inventário
            cursor.execute("INSERT INTO inventario (item_nome, aluno_id) VALUES (?, 1)", (item_nome,))
            conn.commit()
            
        conn.close()
        return redirect(url_for('index'))

    # 4. ROTA DE MISSÕES: Conclui a missão e adiciona o respectivo XP ao perfil
    @app.route('/concluir_missao/<int:missao_id>', methods=['POST'])
    def concluir_missao(missao_id):
        conn = database.conectar()
        cursor = conn.cursor()
        
        cursor.execute("SELECT xp, status FROM missoes WHERE id = ?", (missao_id,))
        missao = cursor.fetchone()
        
        if missao and missao['status'] == 'Pendente':
            # Atualiza o status para Concluída
            cursor.execute("UPDATE missoes SET status = 'Concluída' WHERE id = ?", (missao_id,))
            # Adiciona o XP ao aluno
            cursor.execute("UPDATE alunos SET xp = xp + ? WHERE id = 1", (missao['xp'],))
            conn.commit()
            
        conn.close()
        return redirect(url_for('index'))

    # 5. ROTA DO MODO AVATAR: Atualiza o link da foto de perfil escolhida pelo aluno
    @app.route('/mudar_avatar/<path:nome_avatar>', methods=['POST'])
    def mudar_avatar(nome_avatar):
        conn = database.conectar()
        cursor = conn.cursor()
        cursor.execute("UPDATE alunos SET avatar = ? WHERE id = 1", (nome_avatar,))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
