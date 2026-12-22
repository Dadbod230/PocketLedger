from modules import importer,analyze,report
from ui import launch

def gui():
    def load(d):return importer.run(d['csv'])
    def summary(d):return analyze.run(load(d),d['budget'])
    return launch('PocketLedger','Understand your spending without sharing your bank credentials.','#8B2938',[('csv','Transaction CSV','file',''),('budget','Monthly budget','text','0'),('out','New JSON report','save','')],[('Import',lambda d:{'transactions':len(load(d)),'preview':load(d)[:20]}),('Analyze',summary),('Export report',lambda d:report.run(summary(d),d['out']))])
if __name__=='__main__':gui().mainloop()
