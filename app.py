from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'chave_super_secreta'

# Função para conectar no banco
def get_db_connection():
    conn = sqlite3.connect('banco.db')
    conn.row_factory = sqlite3.Row # Permite chamar colunas pelo nome
    return conn

# Rota Login
@app.route('/', methods=['GET', 'POST'])
def login():
    erro = None
    if request.method == 'POST':
        usuario = request.form['usuario']
        senha = request.form['senha']
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM usuarios WHERE username = ?', (usuario,)).fetchone()
        conn.close()

        if user and user['password'] == senha:
            session['user_id'] = user['id'] # Salva o ID do usuário na sessão
            session['nome'] = user['username']
            return redirect(url_for('dashboard'))
        else:
            erro = 'Usuário ou senha incorretos.'
            
    return render_template('login.html', erro=erro)

# Rota Dashboard
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session: return redirect(url_for('login'))
    
    conn = get_db_connection()
    # Pega saldo atual
    user = conn.execute('SELECT * FROM usuarios WHERE id = ?', (session['user_id'],)).fetchone()
    # Pega últimas transações
    transacoes = conn.execute('SELECT * FROM transacoes WHERE user_id = ? ORDER BY id DESC', (session['user_id'],)).fetchall()
    conn.close()

    # Formata os dados para o HTML
    dados_cliente = {
        "nome": user['username'].capitalize(),
        "saldo": f"{user['saldo']:,.2f}", # Formata dinheiro
        "fatura_cartao": "4.500,00",
        "transacoes": transacoes
    }
    return render_template('dashboard.html', dados=dados_cliente)

# Rota Pix (Agora faz transação REAL)
@app.route('/pix', methods=['GET', 'POST'])
def pix():
    if 'user_id' not in session: return redirect(url_for('login'))

    if request.method == 'POST':
        valor = float(request.form['valor'])
        chave = request.form['chave']
        
        conn = get_db_connection()
        user = conn.execute('SELECT saldo FROM usuarios WHERE id = ?', (session['user_id'],)).fetchone()
        
        if user['saldo'] >= valor:
            novo_saldo = user['saldo'] - valor
            data_hoje = datetime.now().strftime("%d/%m")
            
            # Atualiza Saldo
            conn.execute('UPDATE usuarios SET saldo = ? WHERE id = ?', (novo_saldo, session['user_id']))
            # Cria registro no extrato
            conn.execute('INSERT INTO transacoes (user_id, descricao, valor, data) VALUES (?, ?, ?, ?)',
                         (session['user_id'], f"Pix enviado para {chave}", f"- {valor:,.2f}", data_hoje))
            conn.commit()
            conn.close()
            return redirect(url_for('dashboard'))
        else:
            flash("Saldo insuficiente!")
            conn.close()

    return render_template('pix.html')

@app.route('/cartoes')
def cartoes():
    if 'user_id' not in session: return redirect(url_for('login'))
    fatura = {"fatura_atual": "4.500,00", "vencimento": "05/12", "limite_disponivel": "5.500,00"}
    return render_template('cartoes.html', dados=fatura)

if __name__ == '__main__':
    app.run(host='localhost', port=5000, debug=True)