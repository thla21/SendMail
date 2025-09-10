import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

def send_enail()
    remetente = <email_remetente>
    senha = <password>                 # Se for no caso do gmail podemos criar uma senha de app
    destinatario = <email_destinatario>
    assunto = "Relatório"
    Corpo = "Este email é para fins acadêmicos"

    mensagem = MIMEMultipart()
    mensagem["From"] = remetente
    mensagem["To"]= destinatario
    mensagem["Subject"] = assunto
    mensagem.attach(MIMEText(corpo, "plain"))

    servidor = smptlib.SMTP("SMTP.gmail.com", 587)
    servidor.starttls()
    servidor.login(remetente, senha)
    servidor.sendmail(remetente, destinatário, mensagem.as_string())
    servidor.quit()
    print("Email enviado com sucesso")

send_enail()
