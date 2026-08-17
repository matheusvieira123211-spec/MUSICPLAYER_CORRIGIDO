from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

def index(request):
    return render(request, 'musicapp/index.html')

@csrf_exempt
def buscar_musica(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            consulta = data.get('consulta', '')
            
            # ========== BANCO DE DADOS DE MÚSICAS ==========
            musicas = {
                'imagine': {
                    'musica': 'Imagine',
                    'artista': 'John Lennon',
                    'video_id': 'jEOkxRLzBf0',
                    'palavras_chave': ['imagine', 'john', 'lennon'],
                    'letras': 'Imagine there\'s no heaven\nIt\'s easy if you try\nNo hell below us\nAbove us only sky\n\nImagine all the people\nLiving for today...\n\nImagine there\'s no countries\nIt isn\'t hard to do\nNothing to kill or die for\nAnd no religion too\n\nImagine all the people\nLiving life in peace...\n\nYou may say I\'m a dreamer\nBut I\'m not the only one\nI hope someday you\'ll join us\nAnd the world will be as one'
                },
                'bohemian rhapsody': {
                    'musica': 'Bohemian Rhapsody',
                    'artista': 'Queen',
                    'video_id': 'vbUR0SRceq0',
                    'palavras_chave': ['bohemian', 'rhapsody', 'queen', 'freddie'],
                    'letras': 'Is this the real life?\nIs this just fantasy?\nCaught in a landslide\nNo escape from reality\n\nOpen your eyes\nLook up to the skies and see\nI\'m just a poor boy, I need no sympathy\nBecause I\'m easy come, easy go\nA little high, little low\n\nAnyway the wind blows, doesn\'t really matter to me, to me\n\nMama, just killed a man\nPut a gun against his head\nPulled my trigger, now he\'s dead\nMama, life had just begun\nBut now I\'ve gone and thrown it all away'
                },
                'teto temporal': {
                    'musica': 'Temporal',
                    'artista': 'Teto',
                    'video_id': '6J7QT-P5W_w',
                    'palavras_chave': ['teto', 'temporal', 'teto temporal'],
                    'letras': 'Ela me chamou pro baile\nEu disse que não vou\nEla quer me ver sofrer\nMas eu tô bem melhor\n\nHoje eu vou curtir meu som\nEla que se lasque\nEu vou viver minha vida\nE ela que me esqueça\n\nTô no meu canto, de boa\nCom minha tropa, na estrada\nEla quer me ver na pior\nMas eu tô na melhor fase\n\nTemporal, temporal\nEla quer me ver mal\nMas eu tô de boa\nCom a minha coroa'
                },
                'shape of you': {
                    'musica': 'Shape of You',
                    'artista': 'Ed Sheeran',
                    'video_id': '3iSbD8Q0FOY',
                    'palavras_chave': ['shape', 'sheeran', 'ed sheeran'],
                    'letras': 'The club isn\'t the best place to find a lover\nSo the bar is where I go\nMe and my friends at the table doing shots\nDrinking fast and then we talk slow\n\nCome over and start up a conversation with just me\nAnd trust me I\'ll give it a chance now\nTake my hand, stop, put Van the Man on the jukebox\nAnd then we start to dance\n\nAnd now I\'m singing like\nGirl, you know I want your love\nYour love was handmade for somebody like me'
                },
                'billie jean': {
                    'musica': 'Billie Jean',
                    'artista': 'Michael Jackson',
                    'video_id': 'yN2HVvkA2Yk',
                    'palavras_chave': ['billie', 'jean', 'billie jean', 'michael', 'jackson'],
                    'letras': 'She was more like a beauty queen from a movie scene\nI said don\'t mind, but what do you mean, I am the one\nWho will dance on the floor in the round\n\nShe said I am the one, who will dance on the floor in the round\nShe told me her name was Billie Jean, as she caused a scene\nThen every head turned with eyes that dreamed of being the one\nWho will dance on the floor in the round\n\nPeople always told me be careful of what you do\nAnd don\'t go around breaking young girls\' hearts'
                },
                'hotel california': {
                    'musica': 'Hotel California',
                    'artista': 'Eagles',
                    'video_id': '2rQaCZg4nBw',
                    'palavras_chave': ['hotel', 'california', 'hotel california', 'eagles'],
                    'letras': 'On a dark desert highway, cool wind in my hair\nWarm smell of colitas, rising up through the air\nUp ahead in the distance, I saw a shimmering light\nMy head grew heavy and my sight grew dim\nI had to stop for the night\n\nThere she stood in the doorway;\nI heard the mission bell\nAnd I was thinking to myself,\n"This could be Heaven or this could be Hell"\nThen she lit up a candle and she showed me the way\nThere were voices down the corridor,\nI thought I heard them say...\n\nWelcome to the Hotel California\nSuch a lovely place, such a lovely face'
                }
            }
            
            # ========== BUSCA INTELIGENTE ==========
            resultado = None
            consulta_lower = consulta.lower().strip()
            consulta_palavras = consulta_lower.split()
            
            # 1. Busca por palavras-chave
            for chave, valor in musicas.items():
                for palavra in consulta_palavras:
                    if palavra in valor['palavras_chave']:
                        resultado = valor
                        break
                if resultado:
                    break
            
            # 2. Se não encontrou, busca por nome da música
            if not resultado:
                for chave, valor in musicas.items():
                    if consulta_lower in chave or chave in consulta_lower:
                        resultado = valor
                        break
            
            # 3. Se não encontrou, busca por artista
            if not resultado:
                for chave, valor in musicas.items():
                    if consulta_lower in valor['artista'].lower() or valor['artista'].lower() in consulta_lower:
                        resultado = valor
                        break
            
            # 4. Se não encontrou, busca por qualquer palavra no nome
            if not resultado:
                for chave, valor in musicas.items():
                    nome_musica = valor['musica'].lower()
                    for palavra in consulta_palavras:
                        if palavra in nome_musica or nome_musica in palavra:
                            resultado = valor
                            break
                    if resultado:
                        break
            
            if resultado:
                return JsonResponse({
                    'sucesso': True,
                    'musica': resultado['musica'],
                    'artista': resultado['artista'],
                    'video_id': resultado['video_id'],
                    'letras': resultado['letras']
                })
            else:
                return JsonResponse({
                    'sucesso': False,
                    'erro': 'Música não encontrada! Tente: Imagine, Bohemian Rhapsody, Temporal, Shape of You, Billie Jean ou Hotel California'
                })
                
        except Exception as e:
            return JsonResponse({
                'sucesso': False,
                'erro': f'Erro: {str(e)}'
            })
    
    return JsonResponse({'erro': 'Método não permitido'}, status=405)