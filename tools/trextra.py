import importlib.util,re,sys
from concurrent.futures import ThreadPoolExecutor
src=open('tools/trailers.py').read()
Q=['Hoppers Pixar official trailer','Pixar Hoppers final trailer','Wicker official trailer Black Bear Olivia Colman','Woman Unknown May el-Toukhy trailer English subtitles','Kvinde ukendt trailer','Iron Boy Le Corset trailer English subtitles','Godzilla Minus Zero trailer English subtitles','Coyote vs Acme official trailer Ketchup Entertainment','Danse Macabre Hisko Hulsing short film','Pigeons Amos Sussigan trailer animated short','Free Joan Little trailer Yoruba Richen','A Month in Minnesota Anne Sundberg trailer','Water Cooler Emma V.F. documentary short trailer','Flesh Impact Maggie Gyllenhaal official trailer','A Family Woman Anna Arden Linnea Arden short film trailer','Trio Fridtjof Stensæth Josefsen short film trailer','Callback Matthew Puccini short film trailer','Kiloran Bay Michael Bruce short film trailer','Gauze GOBELINS trailer','Living with a Visionary Stephen Neary trailer','A Derailment Nathan Truesdell trailer','Listen Taliesin Black-Brown trailer','18 Months Paulo Garcia animated short trailer','Tangles 2026 official trailer Leah Nelson','God Is Shy Jocelyn Charles trailer English']
sys.path.insert(0,'tools'); import trailers as T,urllib.parse
def g(q):
    try: return q,T.vids(T.get('https://www.youtube.com/results?hl=en&gl=US&search_query='+urllib.parse.quote(q)))[:7]
    except Exception as e: return q,[[str(e)]*4]
with ThreadPoolExecutor(6) as p:
    for q,v in p.map(g,Q):
        print('#',q)
        for x in v: print('  ',x[0],x[3],'|',x[1][:85],'|',x[2][:28])
