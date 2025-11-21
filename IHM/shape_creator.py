import tkinter as tk

def CorrectionDesCoordonnees(event,canvas,obstacle):
        width = canvas.winfo_width() - 4
        height = canvas.winfo_height() - 4
        x_virtual = event.x * obstacle.shape[1] / width
        y_virtual = event.y * obstacle.shape[0] / height
        return (int(x_virtual), int(y_virtual))

def CorrectionDesCoordonneesV2(x,y,canvas,obstacle):
        width = canvas.winfo_width() - 4
        height = canvas.winfo_height() - 4
        x_virtual = x * obstacle.shape[1] / width
        y_virtual = y * obstacle.shape[0] / height
        return (int(x_virtual), int(y_virtual))



def CreerSegment(x1,y1,event,canvas,obstacle):

    canvas.create_line(
                x1,y1, 
                event.x, event.y,
                fill="black",
                width=3,
                capstyle=tk.ROUND,
                smooth=tk.TRUE
            )

    new_pos = CorrectionDesCoordonnees(event,canvas,obstacle)
    x2 = new_pos[0]
    y2 = new_pos[1]

    (x1,y1) = CorrectionDesCoordonneesV2(x1,y1,canvas,obstacle)

    dx = abs(x2 - x1)
    dy = -abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx + dy

    while True:
        obstacle[y1 - 1: y1 + 1,x1 - 1: x1 + 1]= True
        
        if x1 == x2 and y1 == y2:
            break
        
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x1 += sx
        if e2 <= dx:
            err += dx
            y1 += sy

def DansLeCanvas(canvas,x,y):
    return (x>=0) and (y >=0) and (x<canvas.winfo_width()-4) and (y<canvas.winfo_height()-4)

def CreerSphere(event,rayon,canvas,obstacle):
    pos = (event.x,event.y)
    rayonimage = rayon / obstacle.shape[1] * canvas.winfo_width()
    xsup=pos[0] - rayonimage
    ysup = pos[1] - rayonimage
    xinf=pos[0] + rayonimage
    yinf = pos[1] + rayonimage
    canvas.create_oval(xsup,ysup,xinf,yinf,fill="black")

    pos = CorrectionDesCoordonnees(event,canvas,obstacle)
    xsup=pos[0] - rayon
    ysup = pos[1] - rayon
    xinf=pos[0] + rayon
    yinf = pos[1] + rayon

    for x in range(pos[0]-rayon,pos[0]+rayon):
        for y in range(pos[1]-rayon,pos[1]+rayon):
            distancecarre=(x-pos[0])**2 + (y-pos[1])**2
            if distancecarre<=rayon**2:
                if(DansLeCanvas(canvas,x,y)):
                    obstacle[y,x]= True

def CreerCarre(event,rayon,canvas,obstacle):

    rayonimage = rayon / obstacle.shape[1] * canvas.winfo_width()
    pos = (event.x,event.y)
    xsup=pos[0] - rayonimage
    ysup = pos[1] - rayonimage
    xinf=pos[0] + rayonimage
    yinf = pos[1] + rayonimage
    canvas.create_rectangle(xsup,yinf,xinf,ysup,fill="black")


    pos = CorrectionDesCoordonnees(event,canvas,obstacle)
    xsup=pos[0] - rayon
    ysup = pos[1] - rayon
    xinf=pos[0] + rayon
    yinf = pos[1] + rayon
    for x in range(pos[0]-rayon,pos[0]+rayon):
        for y in range(pos[1]-rayon,pos[1]+rayon):
            if(DansLeCanvas(canvas,x,y)):
               obstacle[y,x]= True