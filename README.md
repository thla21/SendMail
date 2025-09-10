# SendMail 📧

Um projeto Python simples para envio de emails usando SMTP. Este projeto permite enviar emails através de servidores SMTP, com suporte especial para Gmail.

## 📋 Funcionalidades

- Envio de emails via SMTP
- Suporte para Gmail com autenticação de aplicativo
- Interface simples e direta
- Configuração fácil de remetente, destinatário e conteúdo

## 🚀 Instalação

### Pré-requisitos

- Python 3.12 ou superior
- Conta de email configurada (Gmail recomendado)

### Instalação do Projeto

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd SendMail
```

2. Instale as dependências (se houver):
```bash
pip install -r requirements.txt
```

## ⚙️ Configuração

### Para Gmail

1. **Ative a verificação em duas etapas** na sua conta Google
2. **Gere uma senha de aplicativo**:
   - Acesse: [Configurações de segurança do Google](https://myaccount.google.com/security)
   - Vá em "Senhas de aplicativo"
   - Gere uma nova senha para "Email"
   - Use esta senha no código

### Configuração do Código

Edite o arquivo `main.py` e configure as seguintes variáveis:

```python
remetente = "seu_email@gmail.com"
senha = "sua_senha_de_aplicativo"  # Senha de aplicativo do Gmail
destinatario = "destinatario@exemplo.com"
assunto = "Seu Assunto"
corpo = "Conteúdo do seu email"
```

## 📖 Como Usar

1. Configure as variáveis no arquivo `main.py`
2. Execute o script:

```bash
python main.py
```

3. Se tudo estiver configurado corretamente, você verá a mensagem:
   ```
   Email enviado com sucesso
   ```

## 🔧 Configurações SMTP

### Gmail
- **Servidor SMTP**: smtp.gmail.com
- **Porta**: 587
- **Segurança**: TLS

### Outros Provedores

Para outros provedores de email, ajuste as configurações SMTP no código:

```python
servidor = smtplib.SMTP("smtp.provedor.com", porta)
```

## 📁 Estrutura do Projeto

```
SendMail/
├── main.py          # Script principal para envio de emails
├── pyproject.toml   # Configurações do projeto
└── README.md        # Este arquivo
```

## 🛠️ Desenvolvimento

### Melhorias Futuras

- [ ] Interface gráfica
- [ ] Suporte a anexos
- [ ] Múltiplos destinatários
- [ ] Templates de email
- [ ] Configuração via arquivo
- [ ] Logs de envio

### Contribuindo

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## ⚠️ Problemas Conhecidos

- O código atual tem alguns erros de sintaxe que precisam ser corrigidos
- Variável `corpo` está em minúsculo mas é referenciada como `Corpo` (maiúsculo)
- Função `send_enail()` tem erro de digitação no nome
- `smptlib` deveria ser `smtplib`

## 🔒 Segurança

- **Nunca** commite senhas ou credenciais no código
- Use variáveis de ambiente para informações sensíveis
- Para Gmail, sempre use senhas de aplicativo
- Mantenha suas credenciais seguras

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📞 Suporte

Se você encontrar algum problema ou tiver dúvidas:

1. Verifique se as configurações SMTP estão corretas
2. Confirme se a senha de aplicativo está válida
3. Verifique se a verificação em duas etapas está ativada (Gmail)
4. Abra uma issue no repositório

## 🙏 Agradecimentos

- Python Standard Library (smtplib, email)
- Comunidade Python
- Documentação oficial do Gmail

---

**Nota**: Este é um projeto educacional. Para uso em produção, considere implementar validações adicionais e tratamento de erros mais robusto.
