import json

def run(summary,path):
    with open(path,'x',encoding='utf-8') as f:json.dump(summary,f,indent=2)
    return {'report':str(path),'months':len(summary)}
