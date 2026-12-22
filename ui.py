import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import json, threading, queue

def launch(name, subtitle, accent, fields, actions):
    root=tk.Tk(); root.title(name+' | Christmas Collection 2026'); root.geometry('960x700'); root.minsize(760,580); root.configure(bg='#F7F5EF')
    style=ttk.Style(root); style.theme_use('clam'); style.configure('TFrame',background='#F7F5EF'); style.configure('TLabel',background='#F7F5EF',foreground='#163E32',font=('Arial',11)); style.configure('TButton',font=('Arial',10,'bold'),padding=9); style.configure('Action.TButton',background=accent,foreground='white'); style.map('Action.TButton',background=[('active','#31594A'),('disabled','#777777')])
    header=tk.Frame(root,bg=accent); header.pack(fill='x'); tk.Label(header,text='CHRISTMAS COLLECTION 2026',bg=accent,fg='#DDBB72',font=('Arial',10,'bold')).pack(anchor='w',padx=28,pady=(18,0)); tk.Label(header,text=name,bg=accent,fg='white',font=('Arial',32,'bold')).pack(anchor='w',padx=26); tk.Label(header,text=subtitle,bg=accent,fg='#F7F5EF',font=('Arial',12)).pack(anchor='w',padx=28,pady=(0,20))
    body=ttk.Frame(root,padding=24); body.pack(fill='both',expand=True); values={}; controls=[]; q=queue.Queue()
    for key,label,kind,default in fields:
        row=ttk.Frame(body); row.pack(fill='x',pady=4); ttk.Label(row,text=label,width=24).pack(side='left'); v=tk.StringVar(value=default); values[key]=v; e=ttk.Entry(row,textvariable=v); e.pack(side='left',fill='x',expand=True); controls.append(e)
        if kind!='text':
            def browse(v=v,kind=kind):
                p={'file':filedialog.askopenfilename,'folder':filedialog.askdirectory,'save':filedialog.asksaveasfilename}[kind]();
                if p:v.set(p)
            b=ttk.Button(row,text='Browse',command=browse); b.pack(side='left',padx=(8,0)); controls.append(b)
    bar=ttk.Frame(body); bar.pack(fill='x',pady=14); status=tk.StringVar(value='Ready • Your data stays on this computer'); ttk.Label(body,textvariable=status).pack(anchor='w',pady=(0,6)); output=tk.Text(body,wrap='word',bg='white',fg='#163E32',font=('Consolas',11),relief='flat',padx=14,pady=12); output.pack(fill='both',expand=True); output.insert('end','Choose an action above to begin.\n'); output.config(state='disabled')
    def start(label,fn):
        data={k:v.get().strip() for k,v in values.items()}; status.set('Working: '+label)
        for c in controls:c.config(state='disabled')
        def worker():
            try:q.put((True,fn(data)))
            except Exception as e:q.put((False,str(e)))
        threading.Thread(target=worker,daemon=True).start()
    def poll():
        try:ok,result=q.get_nowait()
        except queue.Empty:pass
        else:
            output.config(state='normal'); output.delete('1.0','end'); output.insert('end',json.dumps(result,indent=2,ensure_ascii=False) if ok else 'ERROR: '+result); output.config(state='disabled'); status.set('Completed' if ok else 'Action failed — review details');
            for c in controls:c.config(state='normal')
        root.after(100,poll)
    for label,fn in actions:
        b=ttk.Button(bar,text=label,style='Action.TButton',command=lambda l=label,f=fn:start(l,f)); b.pack(side='left',padx=(0,8)); controls.append(b)
    tk.Label(root,text='Built with Appy.py  •  Local-first  •  MIT  •  No Docker',bg='#163E32',fg='#DDBB72',font=('Arial',10)).pack(fill='x',ipady=9); root.after(100,poll); return root
