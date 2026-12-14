import tkinter as tk 
from tkinter import messagebox as msg
import json as js
from pathlib import Path


#------------------------------------------------------------------------------------
ventana = tk.Tk()
ventana.title('administrar inventario')
ventana.geometry('1280x720')
ventana.config(bg='#1E1E1E')
#---------------------------------------------------------------------------------------


def ruta_usuario(nombre_archivo):
    carpeta = Path.home() / "negocio"
    carpeta.mkdir(exist_ok=True)
    return str(carpeta / nombre_archivo)

def poner(cntrl, xs, ys):
    cntrl.place(x=xs, y=ys)

def boton(text, alclik, x=None, y=None):
    b=tk.Button(
        ventana,
        text=text,
        command=alclik,
        bg='#1E1E1E',
        fg='#FFFFFF',
        font=('Arial', 12)
    )

    if not x == None:
        poner(b, x, y)

    return b

def text(txt, tamaño=None, x=None, y=None):
    if tamaño == None:
        tamaño = 12

    b=tk.Label(
        ventana,
        text=txt,
        bg='#1E1E1E',
        fg='#FFFFFF',
        font=('Arial', tamaño)
    )

    if not x == None:
        poner(b, x, y)

    return b

def caja(ancho, alto, tamaño=None, x=None, y=None):
    if tamaño == None:
        tamaño = 12

    c = tk.Text(
        ventana,
        width=ancho,
        height=alto,
        font=('Arial', tamaño),
        bg='#1E1E1E',
        fg='#FFFFFF',
        state='disabled'
    )

    if not x == None:
        poner(c, x, y)

    return c

def entrada(ancho, x=None, y=None):
    c = tk.Entry(
        ventana,
        width=ancho
    )
    if not x == None:
        poner(c, x, y)
    return c

def quit_list(list):
    for i in list:
        i.place_forget()

def gd_pd(pd):
    with open(ruta_usuario('productos.json'), 'w', encoding='utf-8') as h:
        js.dump(pd, h, indent=4, ensure_ascii=False)

def leer_pd():
    with open(ruta_usuario('productos.json'), 'r', encoding='utf-8') as h:
        return js.load(h)

def pner_dicc(dicc):
    for w, i in dicc.items():
        x = i['x']
        y = i['y']
        poner(w, x, y)

def is_positive(n):
    try:
        n = float(n)
    except:
        return False
    if n < 0:
        return False
    else:
        return True

def mdf_pd():
    nmb = entr_nmb_pd.get()
    pc = entr_pc_pd.get()
    cnt_dis = entr_pd_dis.get()

    if is_positive(pc) is False or is_positive(cnt_dis) is False:
        msg.showwarning(
            'no puedes hacer esto',
            'el precio y lo disponible deben ser numeros'
        )
        return

    if  nmb == '' or pc == '' or cnt_dis == '':
        msg.showwarning(
            'no puedes hacer esto',
            'llena los datos'
        )
        return
    
    pds = leer_pd()

    if not nmb in pds.keys():
        msg.showwarning(
            'no puedes hacer esto',
            'este producto no esta registrado'
        )
        return

    for pd, info in pds.items():
        if pd == nmb:
            info['precio'] = float(pc)
            info['cantidad disponible'] = cnt_dis

    gd_pd(pds)

    entr_nmb_pd.delete(0, tk.END)
    entr_pc_pd.delete(0, tk.END)
    entr_pd_dis.delete(0, tk.END)
    vnt.colocar_produc(class_vnt)
    quit_list(cntrls_rg_pd)

def rg_pd():
    nmb = entr_nmb_pd.get()
    pc = entr_pc_pd.get()
    cnt_dis = entr_pd_dis.get()

    if is_positive(pc) is False or is_positive(cnt_dis) is False:
        msg.showwarning(
            'no puedes hacer esto',
            'el precio y cantidad tienes que ser numeros'
        )
        return

    if nmb == '' or pc == '' or cnt_dis == '':
        msg.showwarning(
            'no puedes hacer esto',
            'llena los datos'
        )
        return

    pds = leer_pd()

    if nmb in pds.keys():
        msg.showwarning(
        'no puedes hacer esto',
        'este producto ya esta registredo'
        )
        return

    pds[nmb] = {
        'precio': float(pc),
        'cantidad disponible': float(cnt_dis)
    }

    gd_pd(pds)

    entr_nmb_pd.delete(0, tk.END)
    entr_pc_pd.delete(0, tk.END)
    entr_pd_dis.delete(0, tk.END)
    vnt.colocar_produc(class_vnt)
    quit_list(cntrls_rg_pd)

#CONTROLES DE LA VENTANA---------------------------------------------------------------------------------------
caja_invent = caja(ancho=120, alto=32, x=1, y=60)
txt_produc = text('inventario:', tamaño=20, x=1, y=1)
#REGISTRAR PRODUCTOS
txt_nmb_pd = text('nombre del producto')
entr_nmb_pd = entrada(ancho=15)
txt_pc_pd = text('precio del producto')
entr_pc_pd = entrada(ancho=15)
txt_pd_dis = text('cantidad disponibles')
entr_pd_dis = entrada(ancho=15)
btn_mdf_pd = boton(text='modificar producto', alclik=mdf_pd)
btn_rg_pd = boton(text='registrar producto', alclik=rg_pd)
btn_cancelar_rg = boton(text='cancelar', alclik=lambda: quit_list(cntrls_rg_pd))

#lista de controles para modificar/registrar un producto -------------------------------------------------------------------
cntrls_rg_pd = [
    txt_nmb_pd, entr_nmb_pd, txt_pc_pd, entr_pc_pd,
    txt_pd_dis, entr_pd_dis, btn_mdf_pd, btn_rg_pd,
    btn_cancelar_rg
]

# DICC CONTROLES PARA REGISTRAR/ MODIFICAR PRODUCTOS--------------------------------------------------------------------------------------
dicc_cntrls_rg_pd ={
    txt_nmb_pd: {'x': 1130, 'y': 60},
    entr_nmb_pd: {'x': 1150, 'y':80},
    txt_pc_pd: {'x':1130, 'y':120},
    entr_pc_pd: {'x': 1150, 'y':140},
    txt_pd_dis: {'x':1130, 'y':180},
    entr_pd_dis: {'x':1150, 'y':200},
    btn_mdf_pd: {'x':1130, 'y': 240},
    btn_rg_pd: {'x': 1130, 'y': 280},
    btn_cancelar_rg: {'x': 1130, 'y': 320}
}

#BOTON MAS ABAJO PARA EVITAR PROLEMAS---------------------------------------------------------------------------------------
btn_rgstr_prducts = boton(text='registrar productos', alclik=lambda: pner_dicc(dicc_cntrls_rg_pd), x=1130, y=1)

cntrls_vnt = [
    ('caja_invent', caja_invent), ('txt_produc', txt_produc),
    ('btn_rgstr_prducts', btn_rgstr_prducts)
    ]

#CLASE PARA LA VENTA-------------------------------------------------------------------------------------------------
class vnt:

    def __init__(self, list):
        for nombre, wd in list:
            setattr(self, nombre, wd)

    def colocar_produc(self):
        self.caja_invent.config(state='normal')
        self.caja_invent.delete('1.0', tk.END)
        
        with open(ruta_usuario('productos.json'), 'r', encoding='utf-8') as d:
            pd = js.load(d)

        for  nombre, info in pd.items():
            self.caja_invent.insert('1.0', f'producto: {nombre}, precio: {info['precio']}, cantidad disponible: {info['cantidad disponible']} \n')
        self.caja_invent.config(state='disabled')
#----------------------------------------------------------------------------------------------------


class_vnt = vnt(cntrls_vnt)
vnt.colocar_produc(class_vnt)
ventana.mainloop()