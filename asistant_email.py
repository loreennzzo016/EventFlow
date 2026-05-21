import os
import datetime
import base64
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = [
    'https://www.googleapis.com/auth/calendar.events',
    'https://www.googleapis.com/auth/gmail.modify'
]

def conectar_servicios():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists('credentials.json'):
                print("ERROR: No encuentro credentials.json.")
                return None, None
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return build('gmail', 'v1', credentials=creds), build('calendar', 'v3', credentials=creds)

def leer_correos_gmail(gmail):
    print("Buscando correos nuevos en Gmail...")
    query = "is:unread (school OR evento)"
    resultado = gmail.users().messages().list(userId='me', q=query).execute()
    mensajes = resultado.get('messages', [])
    correos_procesados = []
    
    for msg in mensajes[:3]:
        txt = gmail.users().messages().get(userId='me', id=msg['id'], format='full').execute()
        payload = txt.get('payload', {})
        headers = payload.get('headers', [])
        asunto = "Sin Asunto"
        for h in headers:
            if h['name'] == 'Subject':
                asunto = h['value']
        cuerpo = ""
        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    data = part['body'].get('data', '')
                    cuerpo = base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')
        else:
            data = payload.get('body', {}).get('data', '')
            if data:
                cuerpo = base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')
        
        if cuerpo:
            # Corregido: Guardamos correctamente los correos en la lista
            correos_procesados.append({'id': msg['id'], 'asunto': asunto, 'cuerpo': cuerpo})
            
    return correos_procesados

def clasificador_gratuito(cuerpo_correo):
    texto = cuerpo_correo.lower()
    palabras_spam = ["ganaste", "premio", "crypto", "oferta", "casino"]
    if any(p in texto for p in palabras_spam):
        return {"categoria": "SPAM"}
    if "big school" in texto or "evento" in texto:
        return {
            "categoria": "EVENTO",
            "titulo": "Evento detectado en Gmail",
            "fecha": "2026-05-25",
            "hora": "16:00",
            "descripcion": cuerpo_correo
        }
    return {"categoria": "NADA"}

def agendar_en_calendario(calendar, datos_evento):
    fecha_inicio = f"{datos_evento['fecha']}T{datos_evento['hora']}:00"
    hora_fin = str(int(datos_evento['hora'].split(':')[0]) + 1) + ":" + datos_evento['hora'].split(':')[1]
    fecha_fin = f"{datos_evento['fecha']}T{hora_fin}:00"
    evento = {
        'summary': datos_evento['titulo'],
        'description': datos_evento['descripcion'],
        'start': {'dateTime': fecha_inicio, 'timeZone': 'Europe/Madrid'},
        'end': {'dateTime': fecha_fin, 'timeZone': 'Europe/Madrid'},
    }
    try:
        evento_creado = calendar.events().insert(calendarId='primary', body=evento).execute()
        print(f"-> Evento agendado con exito: {evento_creado.get('htmlLink')}")
    except Exception as e:
        print(f"Error en calendario: {e}")

def ejecutar_agente():
    print("Conectando con Google...")
    gmail, calendar = conectar_servicios()
    if not gmail: return
    correos_nuevos = leer_correos_gmail(gmail)
    print(f"Se encontraron {len(correos_nuevos)} correos nuevos con el filtro.\n")
    for correo in correos_nuevos:
        print(f"Procesando correo: {correo['asunto']}")
        analisis = clasificador_gratuito(correo['cuerpo'])
        print(f"Resultado del analisis: {analisis['categoria']}")
        if analisis["categoria"] == "EVENTO":
            print("Agendando automaticamente...")
            analisis['titulo'] = f"Calendario: {correo['asunto']}"
            agendar_en_calendario(calendar, analisis)
        print("-" * 40)

if __name__ == "__main__":
    ejecutar_agente()
