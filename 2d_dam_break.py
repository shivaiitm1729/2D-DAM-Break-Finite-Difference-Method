# -*- coding: utf-8 -*-
"""
Created on Thu Dec 22 02:13:52 2022

@author: shiva
"""

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import matplotlib.cm as cm
import matplotlib as mpl
sns.set(style = 'darkgrid')
L=200
B=200
dx=5
dy=5
x = np.arange(0,L+dx,dx)
y = np.arange(0,B+dy,dy)
Cn=0.95
n= len(x)
kp=0.1


cl = 95 # Center line of failure (x direction value--ith)
w1=30  # First wall from x where the collapse has started (measured in y)
w2=170  # Second wall from x where the collapse has ended (measured in y)

B0= int(cl/dx )
B1=B0-1 # Wall before the center line
B2=B0+1 # Wall after the center line
B22=B2+1
B3=int(L/dx)
fl=B3+1 # To feed in last Boundary in for loop

C0= int(w1/dy)
C1=C0+1
C3=int(w2/dy)
C2=C3-1
C4= int(B/dy)
cl=C4+1 # To feed in for loop. 
lb=C4-1
cnl=int(B*0.5/dy)


m=len(y)
Y= np.zeros((n,m))

Yk= np.zeros((n,m))
Yk1= np.zeros((n,m))
Yk2= np.zeros((n,m))
yf= np.zeros((n,m))
nux1=np.zeros((n,m))
nux2=np.zeros((n,m))
nux3=np.zeros((n,m))
nuy1=np.zeros((n,m))
nuy2=np.zeros((n,m))
nuy3=np.zeros((n,m))
ex1=np.zeros((n,m))
ex2=np.zeros((n,m))
ey1=np.zeros((n,m))
ey2=np.zeros((n,m))
u= np.zeros((n,m))
u1= np.zeros((n,m))
u2= np.zeros((n,m))
uk1= np.zeros((n,m))
uk= np.zeros((n,m))
uk2= np.zeros((n,m))
uf= np.zeros((n,m))

v= np.zeros((n,m))
v1= np.zeros((n,m))
v2= np.zeros((n,m))
vk= np.zeros((n,m))
vk1= np.zeros((n,m))
vk2= np.zeros((n,m))
vf= np.zeros((n,m))


sfx= np.zeros((n,m))
sfx1= np.zeros((n,m))
sfy= np.zeros((n,m))
sfy1= np.zeros((n,m))
T=10000
g=9.81

sox=0.001
soy=0.001

mn=0.013
mm=[]

def Printt(x,y,zz):
    
    # y1=Y[:,cnl]
    # fig, ax = plt.subplots(1,1)
    time = tt
    # ax.scatter(y,y1,label='time = %.2f'%(time))
    # ax.legend(loc="upper right")
    # # ax.legend( fontsize='xx-large')
    # ax.set_ylabel('depth')
    # ax.set_xlabel('Long section')
    # # print(f'dj_db at initial w (zeros):{dj_db}' )
    # plt.show()
    # y2=Y[B0+5,:]
    # fig, ax = plt.subplots(1,1)
    # ax.scatter(y,y2)
    # # ax.legend( fontsize='xx-large')
    # ax.set_ylabel('depth')
    # ax.set_xlabel('Long section')
    # plt.show()
    
    
    plt.figure(figsize=(10,8))
    fig = plt.figure(figsize = (12,10))
    ax = plt.axes(projection='3d')
    aa, bb = np.meshgrid(y, x)
    surf = ax.plot_surface(aa, bb, Y, cmap = plt.cm.cividis)
    # ax.legend(loc="upper right")
    
    fake2Dline = mpl.lines.Line2D([0],[0], linestyle="none", c='b',)
    # ax.legend([fake2Dline], ['Lyapunov function on XY plane'], numpoints = 5)

    # ax.set_xlabel('x', labelpad=20)
    # ax.set_ylabel('y', labelpad=20)
    # ax.set_zlabel('z', labelpad=20)
    # ax.view_init(90, 90)
    # fig.colorbar(surf, shrink=0.5, aspect=8)
    # plt.show()
    
    # plt.figure(figsize=(10,8))
    # fig = plt.figure(figsize = (12,10))
    # ax = plt.axes(projection='3d')
    # surf = ax.plot_surface(x, y, Y, cmap = plt.cm.cividis)
    ax.view_init(60, 90)
    ax.legend([fake2Dline], ['time = %.2f'%(time)], numpoints = 5)
    fig.colorbar(surf, shrink=0.5, aspect=8)

    # plt.show()
    
    # plt.figure(figsize=(10,8))
    # fig = plt.figure(figsize = (12,10))
    # ax = plt.axes(projection='3d')
    # surf = ax.plot_surface(x, y, Y, cmap = plt.cm.cividis)
    # ax.view_init(30, 60)
    # fig.colorbar(surf, shrink=0.5, aspect=8)

    # plt.show()
    
    
    # fig,ax=plt.subplots(1,1)
    # cp = ax.contour(x, y, Y)
    # fig.colorbar(cp) # Add a colorbar to a plot    
    # plt.show()


def predictor(i,j):
    sfx[i,j]= ((mn**2)*(u[i,j])*(u[i,j]**2+v[i,j]**2)**0.5)/(Y[i,j]**1.33)
    sfy[i,j]= ((mn**2)*(v[i,j])*(u[i,j]**2+v[i,j]**2)**0.5)/(Y[i,j]**1.33)
    Yk1[i,j]=Y[i,j]-(fk/dx)*(u[i,j]*Y[i,j]-u[i-1,j]*Y[i-1,j])-(fk/dy)*(v[i,j]*Y[i,j]-v[i,j-1]*Y[i,j-1])
    uk1[i,j]=(1/Yk1[i,j])*(u[i,j]*Y[i,j]-(fk/dx)*((u[i,j]**2)*Y[i,j]+0.5*g*(Y[i,j]**2)-(u[i-1,j]**2)*Y[i-1,j]-0.5*g*(Y[i-1,j]**2))-(fk/dy)*(u[i,j]*v[i,j]*Y[i,j]-u[i,j-1]*v[i,j-1]*Y[i,j-1])+fk*(g*Y[i,j]*(sox-sfx[i,j])))
    vk1[i,j]=(1/Yk1[i,j])*(v[i,j]*Y[i,j]-(fk/dx)*(u[i,j]*v[i,j]*Y[i,j]-u[i-1,j]*v[i-1,j]*Y[i-1,j])-(fk/dy)*((v[i,j]**2)*Y[i,j]+0.5*g*(Y[i,j]**2)-(v[i,j-1]**2)*Y[i,j-1]-0.5*g*(Y[i,j-1]**2))+fk*(g*Y[i,j]*(soy-sfy[i,j]))) 
    
    return(Yk1[i,j],uk1[i,j],vk1[i,j])

def predictor_1(i,j):
    i=i+1

    sfx[i,j]= ((mn**2)*(u[i,j])*(u[i,j]**2+v[i,j]**2)**0.5)/(Y[i,j]**1.33)
    sfy[i,j]= ((mn**2)*(v[i,j])*(u[i,j]**2+v[i,j]**2)**0.5)/(Y[i,j]**1.33)
    Yk1[i,j]=Y[i,j]-(fk/dx)*(u[i,j]*Y[i,j]-u[i-1,j]*Y[i-1,j])-(fk/dy)*(v[i,j]*Y[i,j]-v[i,j-1]*Y[i,j-1])
    uk1[i,j]=(1/Yk1[i,j])*(u[i,j]*Y[i,j]-(fk/dx)*((u[i,j]**2)*Y[i,j]+0.5*g*(Y[i,j]**2)-(u[i-1,j]**2)*Y[i-1,j]-0.5*g*(Y[i-1,j]**2))-(fk/dy)*(u[i,j]*v[i,j]*Y[i,j]-u[i,j-1]*v[i,j-1]*Y[i,j-1])+fk*(g*Y[i,j]*(sox-sfx[i,j])))
    vk1[i,j]=(1/Yk1[i,j])*(v[i,j]*Y[i,j]-(fk/dx)*(u[i,j]*v[i,j]*Y[i,j]-u[i-1,j]*v[i-1,j]*Y[i-1,j])-(fk/dy)*((v[i,j]**2)*Y[i,j]+0.5*g*(Y[i,j]**2)-(v[i,j-1]**2)*Y[i,j-1]-0.5*g*(Y[i,j-1]**2))+fk*(g*Y[i,j]*(soy-sfy[i,j]))) 
    
    return(Yk1[i,j],uk1[i,j],vk1[i,j])
def predictor_2(i,j):

    j=j+1
    sfx[i,j]= ((mn**2)*(u[i,j])*(u[i,j]**2+v[i,j]**2)**0.5)/(Y[i,j]**1.33)
    sfy[i,j]= ((mn**2)*(v[i,j])*(u[i,j]**2+v[i,j]**2)**0.5)/(Y[i,j]**1.33)
    Yk1[i,j]=Y[i,j]-(fk/dx)*(u[i,j]*Y[i,j]-u[i-1,j]*Y[i-1,j])-(fk/dy)*(v[i,j]*Y[i,j]-v[i,j-1]*Y[i,j-1])
    uk1[i,j]=(1/Yk1[i,j])*(u[i,j]*Y[i,j]-(fk/dx)*((u[i,j]**2)*Y[i,j]+0.5*g*(Y[i,j]**2)-(u[i-1,j]**2)*Y[i-1,j]-0.5*g*(Y[i-1,j]**2))-(fk/dy)*(u[i,j]*v[i,j]*Y[i,j]-u[i,j-1]*v[i,j-1]*Y[i,j-1])+fk*(g*Y[i,j]*(sox-sfx[i,j])))
    vk1[i,j]=(1/Yk1[i,j])*(v[i,j]*Y[i,j]-(fk/dx)*(u[i,j]*v[i,j]*Y[i,j]-u[i-1,j]*v[i-1,j]*Y[i-1,j])-(fk/dy)*((v[i,j]**2)*Y[i,j]+0.5*g*(Y[i,j]**2)-(v[i,j-1]**2)*Y[i,j-1]-0.5*g*(Y[i,j-1]**2))+fk*(g*Y[i,j]*(soy-sfy[i,j]))) 
    
    return(Yk1[i,j],uk1[i,j],vk1[i,j])

def corrector(i,j):
    sfx1[i,j]= ((mn**2)*(uk1[i,j])*(uk1[i,j]**2+vk1[i,j]**2)**0.5)/(Yk1[i,j]**1.33)
    sfy1[i,j]= ((mn**2)*(vk1[i,j])*(uk1[i,j]**2+vk1[i,j]**2)**0.5)/(Yk1[i,j]**1.33)
    
    Yk2[i,j]= Y[i,j] -(fk/dx)*(uk1[i+1,j]*Yk1[i+1,j]-uk1[i,j]*Yk1[i,j])-(fk/dy)*(vk1[i,j+1]*Yk1[i,j+1]-vk1[i,j]*Yk1[i,j])
    uk2[i,j]= (1/Yk2[i,j])*(u[i,j]*Y[i,j]-(fk/dx)*((uk1[i+1,j]**2)*Yk1[i+1,j]+0.5*g*(Yk1[i+1,j]**2)-(uk1[i,j]**2)*Yk1[i,j]-0.5*g*(Yk1[i,j]**2))-(fk/dy)*(uk1[i,j+1]*vk1[i,j+1]*Yk1[i,j+1]-uk1[i,j]*vk1[i,j]*Yk1[i,j]) +fk*g*Yk1[i,j]*(sox-sfx1[i,j]))
    vk2[i,j]=(1/Yk2[i,j])*(v[i,j]*Y[i,j]-(fk/dx)*(uk1[i+1,j]*vk1[i+1,j]*Yk1[i+1,j]-uk1[i,j]*vk1[i,j]*Yk1[i,j])-(fk/dy)*((vk1[i,j+1]**2)*Yk1[i,j+1]+0.5*g*(Yk1[i,j+1]**2)-(vk1[i,j]**2)*Yk1[i,j]-0.5*g*(Yk1[i,j]**2)) +fk*g*Yk1[i,j]*(soy-sfy1[i,j]))

    
    return(Yk2[i,j],uk2[i,j],vk2[i,j])

#Initial BC: for depth
for i in range(0,B0):
    for j in range(0,m):
        Y[i,j]=10

        yf[i,j]=10

# print(Y[0,40])

for i in range(B0,B2):
    for j in range(0,m):
        Y[i,j]=5

        yf[i,j]=5
for i in range(B2,fl):   
    for j in range(0,m):
        Y[i,j]=5
        yf[i,j]=5
#Initial BC: for velocity

for i in range(0,B0):
    for j in range(0,m):
        u[i,j]=0
        v[i,j]=0



for i in range(B0,B1):
    for j in range(0,m):
        u[i,j]=0
        v[i,j]=0


for i in range(B1,fl):   
    for j in range(0,m):
        u[i,j]=0
        v[i,j]=0

check=1
dd=list()
dd1=list()
#----------------------------------------------
tt=0
ft=10
for t in range(1,T):
    if (tt<ft):
        dummy=[]
        k=list()

        for i in range(1,B1): 
            for j in range(1,m):
                dummy=dx*Cn/((u[i,j-1]+v[i,j-1]+2*(9.81*Y[i,j-1])**0.5)) #HYDRAULIC DEPTH
                if (dummy>0):
                    k.append(dummy)
                fk1=np.amin(k) 
        for i in range(B2,B3): 
            for j in range(1,m):
                dummy=dx*Cn/((u[i,j-1]+v[i,j-1]+2*(9.81*Y[i,j-1])**0.5)) #HYDRAULIC DEPTH
                k.append(dummy)
                fk2=np.amin(k) 
                
        fk=min(fk1,fk2)      
        # print(fk)
        for i in range(1,B3): # Reservoir node
            for j in range(1,B3):
                # print(i,j)
                if (i<B1):
        #Predictor
                    Yk1[i,j],uk1[i,j],vk1[i,j] =predictor(i,j)
            #Corrector (requires predictor for the next node as well)  -- for uk1[i+1,j] etc..
            #Update the codes using functions
                    # i=i+1 # i+1,j node
                    Yk1[i+1,j],uk1[i+1,j],vk1[i+1,j] =predictor_1(i,j)
                    Yk1[i,j+1],uk1[i,j+1],vk1[i,j+1] =predictor_2(i,j)
                #Corrector actual equations:     
                    Yk2[i,j],uk2[i,j],vk2[i,j]= corrector(i,j)                   
                    yf[i,j]=0.5*(Yk1[i,j]+Yk2[i,j])
                    uf[i,j]=0.5*(uk1[i,j]+uk2[i,j])
                    vf[i,j]=0.5*(vk1[i,j]+vk2[i,j])
                if (i==B1) :
                    if ((j<C1) | (j>C2)):
                        yf[i,j]=yf[i-1,j]
                        uf[i,j]=0
                        vf[i,j]=vf[i-1,j]
                        
                        
                    if (j>=C1) & (j<=C2):   
         #Predictor
                        Yk1[i,j],uk1[i,j],vk1[i,j] =predictor(i,j)
                        #Corrector (requires predictor for the next node as well)  -- for uk1[i+1,j] etc..
                        #Update the codes using functions
                        # i=i+1 # i+1,j node
                        Yk1[i+1,j],uk1[i+1,j],vk1[i+1,j] =predictor_1(i,j)
                        Yk1[i,j+1],uk1[i,j+1],vk1[i,j+1] =predictor_2(i,j)
                        #Corrector actual equations:     
                        Yk2[i,j],uk2[i,j],vk2[i,j]= corrector(i,j)                   
                        yf[i,j]=0.5*(Yk1[i,j]+Yk2[i,j])
                        uf[i,j]=0.5*(uk1[i,j]+uk2[i,j])
                        vf[i,j]=0.5*(vk1[i,j]+vk2[i,j])
                    
 # --------------------upstream dam edge nodes the BC are computed above ------------------------------
                if (i==B0) :
                    if ((j<C0) | (j>C3)):
                        yf[i,j]=0
                        uf[i,j]=0
                        vf[i,j]=0

                    if ((j==C0)):
                            
                        yf[i,j]=yf[i,j+1]
                        uf[i,j]=uf[i,j+1]
                        vf[i,j]=0
                        
                    if ((j==C3)):
                            
                        yf[i,j]=yf[i,j-1]
                        uf[i,j]=uf[i,j-1]
                        vf[i,j]=0
                        
                    if (j>=C1) & (j<=C2):   
                        #Predictor

        #Predictor
                       Yk1[i,j],uk1[i,j],vk1[i,j] =predictor(i,j)
                       #Corrector (requires predictor for the next node as well)  -- for uk1[i+1,j] etc..
                       #Update the codes using functions
                       # i=i+1 # i+1,j node
                       Yk1[i+1,j],uk1[i+1,j],vk1[i+1,j] =predictor_1(i,j)
                       Yk1[i,j+1],uk1[i,j+1],vk1[i,j+1] =predictor_2(i,j)
                       #Corrector actual equations:     
                       Yk2[i,j],uk2[i,j],vk2[i,j]= corrector(i,j)                   
                       yf[i,j]=0.5*(Yk1[i,j]+Yk2[i,j])
                       uf[i,j]=0.5*(uk1[i,j]+uk2[i,j])
                       vf[i,j]=0.5*(vk1[i,j]+vk2[i,j])
                        
                        
                if (i==B2):
                    if ((j<C1) | (j>C2)):
                        yf[i,j]=yf[i+1,j]
                        uf[i,j]=0
                        vf[i,j]=vf[i+1,j]
                        
                    if (j>=C1) & (j<=C2):   
                        Yk1[i,j],uk1[i,j],vk1[i,j] =predictor(i,j)
                        #Corrector (requires predictor for the next node as well)  -- for uk1[i+1,j] etc..
                        #Update the codes using functions
                        # i=i+1 # i+1,j node
                        Yk1[i+1,j],uk1[i+1,j],vk1[i+1,j] =predictor_1(i,j)
                        Yk1[i,j+1],uk1[i,j+1],vk1[i,j+1] =predictor_2(i,j)
                        #Corrector actual equations:     
                        Yk2[i,j],uk2[i,j],vk2[i,j]= corrector(i,j)                   
                        yf[i,j]=0.5*(Yk1[i,j]+Yk2[i,j])
                        uf[i,j]=0.5*(uk1[i,j]+uk2[i,j])
                        vf[i,j]=0.5*(vk1[i,j]+vk2[i,j])
                    # if (j==20):   
                            
                    #     yf[i,j]=yf[i,j-1]
                    #     uf[i,j]=uf[i,j-1]
                    #     vf[i,j]=vf[i,j-1]
                if (i>B2) & (i<B3):

                        Yk1[i,j],uk1[i,j],vk1[i,j] =predictor(i,j)
                        #Corrector (requires predictor for the next node as well)  -- for uk1[i+1,j] etc..
                        #Update the codes using functions
                        # i=i+1 # i+1,j node
                        Yk1[i+1,j],uk1[i+1,j],vk1[i+1,j] =predictor_1(i,j)
                        Yk1[i,j+1],uk1[i,j+1],vk1[i,j+1] =predictor_2(i,j)
                        #Corrector actual equations:     
                        Yk2[i,j],uk2[i,j],vk2[i,j]= corrector(i,j)                   
                        yf[i,j]=0.5*(Yk1[i,j]+Yk2[i,j])
                        uf[i,j]=0.5*(uk1[i,j]+uk2[i,j])
                        vf[i,j]=0.5*(vk1[i,j]+vk2[i,j])

                if (i==B3):
              
                    yf[i,j]=5
                    uf[i,j]=0
                    vf[i,j]=0
                    
                
        for i in range (B2,B22):
            for j in range (1,C4):
                   if ((j<C1) | (j>C2)):
                       yf[i,j]=yf[i+1,j]
                       uf[i,j]=0
                       vf[i,j]=vf[i+1,j]
  
        yf[B0,C0]=yf[B0,C1] # Reflection point -- Center line point having j+1 value
        uf[B0,C0]=uf[B0,C1]
        vf[B0,C0]=vf[B0,C1]
        #-----------------------------------------------------------------------------------------------------------------------------------
#ARTIFICIAL VISCOSITY----------------------------------------------------------------------------------------------------------------------
        if (tt<ft):
            for i in range(1,B1): 
                for j in range(2,lb):
                    nux1[i,j]=(abs(Y[i+1,j]-2*Y[i,j]+Y[i-1,j])/(abs(Y[i+1,j])+abs(2*Y[i,j])+abs(Y[i-1,j])))
                    nuy1[i,j]=(abs(Y[i,j+1]-2*Y[i,j]+Y[i,j-1])/(abs(Y[i,j+1])+abs(2*Y[i,j])+abs(Y[i,j-1])))
            for i in range(1,B1): # Reservoir node
                for j in range(2,C4-1):                  
                        
                    ex1[i,j]=kp*max(nux1[i,j],nux1[i+1,j])
                    ex2[i,j]=kp*max(nux1[i,j],nux1[i-1,j])
                        
        
                    ey1[i,j]=kp*max(nuy1[i,j],nuy1[i,j+1])
                    ey2[i,j]=kp*max(nuy1[i,j],nuy1[i,j-1])
                        
                    Y[i,j]=Y[i,j]+ex1[i,j]*(Y[i+1,j]-Y[i,j])-ex2[i,j]*(Y[i,j]-Y[i-1,j])+ey1[i,j]*(Y[i,j+1]-Y[i,j])-ey2[i,j]*(Y[i,j]-Y[i,j-1])
                    u[i,j]= (1/(Y[i,j]))*(u[i,j]*Y[i,j]+ex1[i,j]*(u[i+1,j]*Y[i+1,j]-u[i,j]*Y[i,j])-ex2[i,j]*(u[i,j]*Y[i,j]-u[i-1,j]*Y[i-1,j])+ey1[i,j]*(u[i,j+1]*Y[i,j+1]-u[i,j]*Y[i,j])-ey2[i,j]*(u[i,j]*Y[i,j]-u[i,j-1])*Y[i,j-1])
                    v[i,j]= (1/(Y[i,j]))*(v[i,j]*Y[i,j]+ex1[i,j]*(v[i+1,j]*Y[i+1,j]-v[i,j]*Y[i,j])-ex2[i,j]*(v[i,j]*Y[i,j]-v[i-1,j]*Y[i-1,j])+ey1[i,j]*(v[i,j+1]*Y[i,j+1]-v[i,j]*Y[i,j])-ey2[i,j]*(v[i,j]*Y[i,j]-v[i,j-1])*Y[i,j-1])
            for i in range(B1,B22): # Reservoir node
                for j in range(C1,C2):
                    nux1[i,j]=(abs(Y[i+1,j]-2*Y[i,j]+Y[i-1,j])/(abs(Y[i+1,j])+abs(2*Y[i,j])+abs(Y[i-1,j])))
                    nuy1[i,j]=(abs(Y[i,j+1]-2*Y[i,j]+Y[i,j-1])/(abs(Y[i,j+1])+abs(2*Y[i,j])+abs(Y[i,j-1])))
            for i in range(B1,B22): # Reservoir node
                for j in range(C0,C3+1):
                    if ((j>=C1)|(j<=C2)):
                        ex1[i,j]=kp*max(nux1[i,j],nux1[i+1,j])
                        ex2[i,j]=kp*max(nux1[i,j],nux1[i-1,j])
                            
        
                        ey1[i,j]=kp*max(nuy1[i,j],nuy1[i,j+1])
                        ey2[i,j]=kp*max(nuy1[i,j],nuy1[i,j-1])
                            
                        Y[i,j]=Y[i,j]+ex1[i,j]*(Y[i+1,j]-Y[i,j])-ex2[i,j]*(Y[i,j]-Y[i-1,j])+ey1[i,j]*(Y[i,j+1]-Y[i,j])-ey2[i,j]*(Y[i,j]-Y[i,j-1])
                        u[i,j]= (1/(Y[i,j]))*(u[i,j]*Y[i,j]+ex1[i,j]*(u[i+1,j]*Y[i+1,j]-u[i,j]*Y[i,j])-ex2[i,j]*(u[i,j]*Y[i,j]-u[i-1,j]*Y[i-1,j])+ey1[i,j]*(u[i,j+1]*Y[i,j+1]-u[i,j]*Y[i,j])-ey2[i,j]*(u[i,j]*Y[i,j]-u[i,j-1])*Y[i,j-1])
                        v[i,j]= (1/(Y[i,j]))*(v[i,j]*Y[i,j]+ex1[i,j]*(v[i+1,j]*Y[i+1,j]-v[i,j]*Y[i,j])-ex2[i,j]*(v[i,j]*Y[i,j]-v[i-1,j]*Y[i-1,j])+ey1[i,j]*(v[i,j+1]*Y[i,j+1]-v[i,j]*Y[i,j])-ey2[i,j]*(v[i,j]*Y[i,j]-v[i,j-1])*Y[i,j-1])
                    if (j==C0):
                        yf[i,j]=yf[i,j+1]
                        uf[i,j]=uf[i,j+1]
                        vf[i,j]=0
                    if (j==C3):
                        yf[i,j]=yf[i,j-1]
                        uf[i,j]=uf[i,j-1]
                        vf[i,j]=0
                        
                        
            for i in range(B22,B3): # Reservoir node
                for j in range(2,C4-1):          
                    nux1[i,j]=(abs(Y[i+1,j]-2*Y[i,j]+Y[i-1,j])/(abs(Y[i+1,j])+abs(2*Y[i,j])+abs(Y[i-1,j])))
                    nuy1[i,j]=(abs(Y[i,j+1]-2*Y[i,j]+Y[i,j-1])/(abs(Y[i,j+1])+abs(2*Y[i,j])+abs(Y[i,j-1])))
            for i in range(B22,B3): # Reservoir node
                for j in range(2,C4-1):  
                    ex1[i,j]=kp*max(nux1[i,j],nux1[i+1,j])
                    ex2[i,j]=kp*max(nux1[i,j],nux1[i-1,j])
                        
        
                    ey1[i,j]=kp*max(nuy1[i,j],nuy1[i,j+1])
                    ey2[i,j]=kp*max(nuy1[i,j],nuy1[i,j-1])
                        
                    Y[i,j]=Y[i,j]+ex1[i,j]*(Y[i+1,j]-Y[i,j])-ex2[i,j]*(Y[i,j]-Y[i-1,j])+ey1[i,j]*(Y[i,j+1]-Y[i,j])-ey2[i,j]*(Y[i,j]-Y[i,j-1])
                    u[i,j]= (1/(Y[i,j]))*(u[i,j]*Y[i,j]+ex1[i,j]*(u[i+1,j]*Y[i+1,j]-u[i,j]*Y[i,j])-ex2[i,j]*(u[i,j]*Y[i,j]-u[i-1,j]*Y[i-1,j])+ey1[i,j]*(u[i,j+1]*Y[i,j+1]-u[i,j]*Y[i,j])-ey2[i,j]*(u[i,j]*Y[i,j]-u[i,j-1])*Y[i,j-1])
                    v[i,j]= (1/(Y[i,j]))*(v[i,j]*Y[i,j]+ex1[i,j]*(v[i+1,j]*Y[i+1,j]-v[i,j]*Y[i,j])-ex2[i,j]*(v[i,j]*Y[i,j]-v[i-1,j]*Y[i-1,j])+ey1[i,j]*(v[i,j+1]*Y[i,j+1]-v[i,j]*Y[i,j])-ey2[i,j]*(v[i,j]*Y[i,j]-v[i,j-1])*Y[i,j-1])
            for i in range(B1,B0): 
                for j in range(2,C4-1):  
                    if ((j<=C0)|(j>=C3)):
                        Y[i,j]=Y[i-1,j]
                        u[i,j]=u[i-1,j]
                        v[i,j]=v[i-1,j]
            for i in range(B2,B22): 
                for j in range(2,C4-1):  
                    if ((j<=C0)|(j>=C3)):
                        Y[i,j]=Y[i+1,j]
                        u[i,j]=u[i+1,j]
                        v[i,j]=v[i+1,j]  
                    
        mm.append(fk)
        tt= np.sum(mm)
        Y=yf
        u=uf
        v=vf  
        Y = np.round(Y,2)  
        u=np.around(u, 2) 
        v=np.around(v, 2) 
        Printt(x,y,Y)
        # dd.append(Y[23,14])
        # dd1.append(Y[19,14])
        depth=np.array(dd)
# fig = plt.figure(figsize = (12,10))
# ax = plt.axes(projection='3d')
# x, y = np.meshgrid(x, y)
# surf = ax.plot_surface(x, y, Y, cmap = plt.cm.cividis)
# ax.set_xlabel('x', labelpad=20)
# ax.set_ylabel('y', labelpad=20)
# ax.set_zlabel('z', labelpad=20)
# ax.view_init(30, 60)
# fig.colorbar(surf, shrink=0.5, aspect=8)

# plt.show()


# p1=Y[15,:]       
# p2=Y[19,:]
# p3=Y[23,:]
            
            
            
