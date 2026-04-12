import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

coords_0 = [(np.float64(1.0000000000000002), np.float64(-3.011164891004965e-14)), (np.float64(2.5403023058681367), np.float64(4.207354924039482)), (np.float64(7.583853163452859), np.float64(4.546487134128413)), (np.float64(17.01000750339955), np.float64(0.7056000402993295)), (np.float64(31.054631402304196), np.float64(3.217386967432999)), (np.float64(49.842225183227384), np.float64(5.799866680344468)), (np.float64(72.72276983579934), np.float64(4.300533329430004)), (np.float64(98.75390225434336), np.float64(3.2849329935927067)), (np.float64(127.8544999661915), np.float64(4.9467912331150306)), (np.float64(161.08886973811528), np.float64(2.0605924262105435)), (np.float64(199.16092847092355), np.float64(-2.7201055544475414))]
coords_malvada = [(np.float64(1.1282495667244457), np.float64(-3.0779896013865518)), (np.float64(3.013218132111046), np.float64(-7.1426249057903455)), (np.float64(8.06749904926093), np.float64(-7.0610141252653325)), (np.float64(17.141461206913537), np.float64(-2.4492888440362908)), (np.float64(31.346356379136388), np.float64(-3.7840124765396403)), (np.float64(50.28366218546323), np.float64(-4.794621373315692)), (np.float64(72.96017028665037), np.float64(-1.3970774909945793)), (np.float64(98.81658679365664), np.float64(1.7805040500742415)), (np.float64(127.95456405502546), np.float64(2.5452531010987376)), (np.float64(161.0888697381153), np.float64(2.0605924262098028)), (np.float64(199.16092847092352), np.float64(-2.720105554448226))]
coords_0 = [(np.float64(1.0000000000000002), np.float64(-3.011164891004965e-14)), (np.float64(2.5403023058681367), np.float64(4.207354924039482)), (np.float64(7.583853163452859), np.float64(4.546487134128413)), (np.float64(17.01000750339955), np.float64(0.7056000402993295)), (np.float64(31.346356379136388), np.float64(-3.7840124765396395)), (np.float64(50.28366218546323), np.float64(-4.794621373315692)), (np.float64(72.96017028665037), np.float64(-1.3970774909945793)), (np.float64(98.81658679365664), np.float64(1.7805040500742415)), (np.float64(127.95456405502544), np.float64(2.545253101098785)), (np.float64(161.08886973811533), np.float64(2.0605924262081587)), (np.float64(199.16092847092352), np.float64(-2.720105554447216))] # error modificado
coords_0 = [(np.float64(1.0000000000000002), np.float64(-3.011164891004965e-14)), (np.float64(2.5403023058681367), np.float64(4.20735492403948)), (np.float64(7.583853163452858), np.float64(4.546487134128406)), (np.float64(17.010007503399553), np.float64(0.7056000402993368)), (np.float64(31.346356379136388), np.float64(-3.784012476539641)), (np.float64(50.28366218546323), np.float64(-4.794621373315692)), (np.float64(72.96017028665037), np.float64(-1.3970774909945796)), (np.float64(98.75390225434339), np.float64(3.284932993592346)), (np.float64(127.85449996619134), np.float64(4.946791233117712)), (np.float64(161.0888697381153), np.float64(2.0605924262093582)), (np.float64(199.16092847092352), np.float64(-2.7201055544472057))]# dinamico
trayectorias_col_0 = np.loadtxt("trayectoria_ground_truth.csv", delimiter=",", skiprows=1, usecols=(0))
x_g_t = np.loadtxt("trayectoria_ground_truth.csv", delimiter=",", skiprows=1, usecols=(1))
y_g_t  = np.loadtxt("trayectoria_ground_truth.csv", delimiter=",", skiprows=1, usecols=(2))

def P(n : int, y_k : list[float], x : float, x_i : list[float]):
    sumatoria = 0
    for k in range(n+1): #
        sumatoria += y_k[k] * L(n,k,x, x_i)
    return sumatoria

def L(n : int, k : int, x : float, x_i : list[float]):
    productoria = 1
    for i in range(n+1):
        if i == k: continue
        productoria *= (x - x_i[i])/(x_i[k] - x_i[i])
    return productoria

def lagrange_puntos(x_coord, y_coord, cant_puntos : int, step : int):
    # Lagrange
    n = cant_puntos - 1
    x_lagrange, y_lagrange = [], []
    t_nodos = list(np.arange(0, cant_puntos, step)) 
    for t in np.arange(0, cant_puntos, 0.1):
        x_lagrange.append(P(n, x_coord, t, t_nodos))
        y_lagrange.append(P(n, y_coord, t, t_nodos))
    return x_lagrange, y_lagrange


def main():
    # 3. Cargar el Ground Truth (Trayectoria Real)
    df_real = pd.read_csv('trayectoria_ground_truth.csv')

    #coords_0 = dic_coords['semilla_0']
    x_coord, y_coord = [], []
    for x,y in coords_0: 
        x_coord.append(x)
        y_coord.append(y)
    
    # Lagrange con pasos de 1 en 1
    x_lagrange, y_lagrange = lagrange_puntos(x_g_t[::10], y_g_t[::10], len(x_g_t[::10]), 1)
    
    graficar_trayectoria(df_real['x'], df_real['y'], x_g_t[::10], y_g_t[::10], x_lagrange, y_lagrange, titulo="Trayectoria vs Lagrange")
    
    # Lagrange con pasos de 0.5 en 0.5
    x_lagrange, y_lagrange = lagrange_puntos(x_g_t[::5], y_g_t[::5], len(x_g_t[::5]), 0.5)

    graficar_trayectoria(df_real['x'], df_real['y'], x_g_t[::5], y_g_t[::5], x_lagrange, y_lagrange, titulo="Trayectoria vs Lagrange")


def graficar_trayectoria(x_real, y_real, x_pts, y_pts, x_interp, y_interp, titulo="Interpolación"):
    plt.figure(figsize=(12, 7))

    # Trayectoria real
    plt.plot(x_real, y_real, linestyle='--', alpha=0.6, label='Ground Truth')

    # Puntos originales
    plt.scatter(x_pts, y_pts, label='Puntos', zorder=5)

    # Interpolación
    plt.plot(x_interp, y_interp, linewidth=2, label='Interpolación')

    plt.title(titulo)
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.7)

    plt.ylim(-10, 15)
    plt.xlim(-10, 220)

    plt.show()

main()