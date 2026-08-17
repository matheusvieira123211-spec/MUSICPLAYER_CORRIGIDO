from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import requests
import re
from urllib.parse import quote

def index(request):
    return render(request, 'musicapp/index.html')

@csrf_exempt
def buscar_musica(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            consulta = data.get('consulta', '')
            
            if not consulta:
                return JsonResponse({
                    'sucesso': False,
                    'erro': 'Digite o nome da música!'
                })
            
            # ========== BUSCA VÍDEO NO YOUTUBE ==========
            video_info = buscar_video_youtube(consulta)
            
            if not video_info:
                return JsonResponse({
                    'sucesso': False,
                    'erro': 'Música não encontrada no YouTube!'
                })
            
            capa = f"https://img.youtube.com/vi/{video_info['video_id']}/hqdefault.jpg"
            
            return JsonResponse({
                'sucesso': True,
                'musica': video_info['titulo'],
                'artista': video_info['artista'],
                'video_id': video_info['video_id'],
                'capa': capa
            })
                
        except Exception as e:
            return JsonResponse({
                'sucesso': False,
                'erro': f'Erro: {str(e)}'
            })
    
    return JsonResponse({'erro': 'Método não permitido'}, status=405)


def buscar_video_youtube(consulta):
    """Busca vídeo no YouTube"""
    try:
        url = f"https://www.youtube.com/results?search_query={quote(consulta)}+music"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=15)
        
        padrao = r'"videoId":"([^"]+)"'
        matches = re.findall(padrao, response.text)
        
        if matches:
            video_id = matches[0]
            
            titulo = consulta
            padrao_titulo = r'"title":{"runs":\[{"text":"([^"]+)"'
            titulo_match = re.search(padrao_titulo, response.text)
            if titulo_match:
                titulo = titulo_match.group(1)
            
            artista = "Artista Desconhecido"
            padrao_artista = r'"ownerText":{"runs":\[{"text":"([^"]+)"'
            artista_match = re.search(padrao_artista, response.text)
            if artista_match:
                artista = artista_match.group(1)
            
            return {
                'video_id': video_id,
                'titulo': titulo,
                'artista': artista
            }
        
        return None
        
    except Exception as e:
        print(f"Erro YouTube: {e}")
        return None