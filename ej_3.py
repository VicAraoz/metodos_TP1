import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy.interpolate import CubicSpline

coords_0 = [(np.float64(1.0000000000000002), np.float64(-3.011164891004965e-14)), (np.float64(2.5403023058681367), np.float64(4.207354924039482)), (np.float64(7.583853163452859), np.float64(4.546487134128413)), (np.float64(17.01000750339955), np.float64(0.7056000402993295)), (np.float64(31.054631402304196), np.float64(3.217386967432999)), (np.float64(49.842225183227384), np.float64(5.799866680344468)), (np.float64(72.72276983579934), np.float64(4.300533329430004)), (np.float64(98.75390225434336), np.float64(3.2849329935927067)), (np.float64(127.8544999661915), np.float64(4.9467912331150306)), (np.float64(161.08886973811528), np.float64(2.0605924262105435)), (np.float64(199.16092847092355), np.float64(-2.7201055544475414))]
coords_malvada = [(np.float64(1.1282495667244457), np.float64(-3.0779896013865518)), (np.float64(3.013218132111046), np.float64(-7.1426249057903455)), (np.float64(8.06749904926093), np.float64(-7.0610141252653325)), (np.float64(17.141461206913537), np.float64(-2.4492888440362908)), (np.float64(31.346356379136388), np.float64(-3.7840124765396403)), (np.float64(50.28366218546323), np.float64(-4.794621373315692)), (np.float64(72.96017028665037), np.float64(-1.3970774909945793)), (np.float64(98.81658679365664), np.float64(1.7805040500742415)), (np.float64(127.95456405502546), np.float64(2.5452531010987376)), (np.float64(161.0888697381153), np.float64(2.0605924262098028)), (np.float64(199.16092847092352), np.float64(-2.720105554448226))]
coords_0 = [(np.float64(1.0000000000000002), np.float64(-3.011164891004965e-14)), (np.float64(2.5403023058681367), np.float64(4.207354924039482)), (np.float64(7.583853163452859), np.float64(4.546487134128413)), (np.float64(17.01000750339955), np.float64(0.7056000402993295)), (np.float64(31.346356379136388), np.float64(-3.7840124765396395)), (np.float64(50.28366218546323), np.float64(-4.794621373315692)), (np.float64(72.96017028665037), np.float64(-1.3970774909945793)), (np.float64(98.81658679365664), np.float64(1.7805040500742415)), (np.float64(127.95456405502544), np.float64(2.545253101098785)), (np.float64(161.08886973811533), np.float64(2.0605924262081587)), (np.float64(199.16092847092352), np.float64(-2.720105554447216))] # error modificado
coords_0 = [(np.float64(1.0000000000000002), np.float64(-3.011164891004965e-14)), (np.float64(2.5403023058681367), np.float64(4.20735492403948)), (np.float64(7.583853163452858), np.float64(4.546487134128406)), (np.float64(17.010007503399553), np.float64(0.7056000402993368)), (np.float64(31.346356379136388), np.float64(-3.784012476539641)), (np.float64(50.28366218546323), np.float64(-4.794621373315692)), (np.float64(72.96017028665037), np.float64(-1.3970774909945796)), (np.float64(98.75390225434339), np.float64(3.284932993592346)), (np.float64(127.85449996619134), np.float64(4.946791233117712)), (np.float64(161.0888697381153), np.float64(2.0605924262093582)), (np.float64(199.16092847092352), np.float64(-2.7201055544472057))]# dinamico
trayectorias_col_0 = np.loadtxt("trayectoria_ground_truth.csv", delimiter=",", skiprows=1, usecols=(0))
x_g_t = np.loadtxt("trayectoria_ground_truth.csv", delimiter=",", skiprows=1, usecols=(1))
y_g_t  = np.loadtxt("trayectoria_ground_truth.csv", delimiter=",", skiprows=1, usecols=(2))


def graficar_trayectoria(x_real, y_real, x_pts, y_pts, x_interp, y_interp, titulo="Interpolación"):
    plt.figure(figsize=(12, 7))

    # Trayectoria real
    plt.plot(x_real, y_real, linestyle='--', alpha=0.6, label='Ground Truth')

    # Puntos originales
    plt.scatter(x_pts, y_pts, label='Puntos', zorder=5)

    # Interpolación
    plt.plot(x_interp, y_interp, linewidth=2, label=titulo)

    plt.title(titulo)
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.7)

    plt.show()

    
def graficar(df_real, x_base, y_base, lista_x, lista_y, textos_labels, titulo, texto_puntos="Nodos base", estilos=None):
    plt.figure(figsize=(12, 7))

    # 1. El Ground Truth de fondo para tener contexto
    plt.plot(df_real['x'], df_real['y'], linestyle='--', color='black', alpha=0.4, label='Ground Truth', zorder=1)

    # 2. Los puntos base (scatter)
    plt.scatter(x_base, y_base, color='gray', label=texto_puntos, zorder=10)

    # Si no le pasás estilos especiales, le pone grosor 2 a todo por defecto
    if estilos is None:
        estilos = [{'linewidth': 2}] * len(lista_x)

    # 3. Dibujamos dinámicamente TODAS las curvas que le pases en las listas
    for i in range(len(lista_x)):
        # El **estilos[i] desempaqueta el diccionario (ej: color, linewidth, linestyle)
        plt.plot(lista_x[i], lista_y[i], label=textos_labels[i], zorder=i+2, **estilos[i])

    # 4. Detalles estéticos
    plt.title(titulo)
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.7)

    plt.show()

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

def lagrange_puntos(x_coord, y_coord, step : float, salto : int):
    t_nodos = trayectorias_col_0[::salto]
    n = len(t_nodos) - 1
    x_lagrange, y_lagrange = [], []
    
    # evaluar en el MISMO dominio (tiempo real)
    t_eval = np.arange(t_nodos[0], t_nodos[-1], step)
    for t in t_eval:
        x_lagrange.append(P(n, x_coord, t, t_nodos))
        y_lagrange.append(P(n, y_coord, t, t_nodos))
    return x_lagrange, y_lagrange

def cubic_spline(x_coord, y_coord, t_nodos):
    # var indep, var dep, spline natural
    cs_x = CubicSpline(t_nodos, x_coord, bc_type='natural')
    cs_y = CubicSpline(t_nodos, y_coord, bc_type='natural')

    t_eval = np.arange(t_nodos[0], t_nodos[-1], 0.01)
    x_spline =(cs_x(t_eval))
    y_spline = (cs_y(t_eval))

    # graficar_trayectoria(df_real['x'], df_real['y'], x_coord, y_coord, x_spline, y_spline, "Spline cúbico natural")
    return x_spline, y_spline

def ruido(df_real):
    sigma = 0.5

    saltos = 2 # 51 nodos
    spline = []
    puntos_ruido = []
    #genero 10 lkistas de puntos con ruido
    for _ in range(10):
        # Distribución del ruido
        ruido_e = np.random.normal(0, sigma, len(y_g_t[::saltos]))
        y_k = y_g_t[::saltos] + ruido_e
        puntos_ruido.append(y_k)

        # Spline sobre los datos con ruido (para S_bar_y)
        _a, y_spline_0 = cubic_spline(x_g_t[::saltos], y_k, trayectorias_col_0[::saltos])
        spline.append(y_spline_0)

    # promedio del ruido (S_k)) y construcción de S_prom_y
    # La mejor forma de saber por dónde pasaste realmente es promediar tus lecturas en cada instante de tiempo
    S_bar_y = np.mean(spline, axis = 0) # con el axis = 0 devuelve una lista
    # print(S_bar_y, len(S_bar_y),'\n', puntos_ruido)
    
    prom_ruido_y = np.mean(puntos_ruido, axis=0) 
    S_prom_x, S_prom_y = cubic_spline(x_g_t[::saltos], prom_ruido_y, trayectorias_col_0[::saltos])

    estilos_ruido = [
        {'linewidth': 6, 'color': 'blue', 'alpha': 0.4}, 
        {'linewidth': 2, 'color': 'red', 'linestyle': '--'} 
    ]
    graficar(df_real, x_g_t[::saltos], y_g_t[::saltos], [S_prom_x, S_prom_x], [S_prom_y, S_bar_y], ['S_bar(t) (Promedio de Splines)', 'S_prom(t) (Spline del Promedio)'], titulo="Comparación de Splines Cúbicos Naturales con ruido", estilos=estilos_ruido)


def main():
    # 3. Cargar el Ground Truth (Trayectoria Real)
    df_real = pd.read_csv('trayectoria_ground_truth.csv')

    #coords_0 = dic_coords['semilla_0']
    x_coord, y_coord = [], []
    for x,y in coords_0: 
        x_coord.append(x)
        y_coord.append(y)

    var = [10,2,1]
    """" Parte 1 """
    # Lagrange con pasos de n en n 
    for n in var:
        x_lagrange, y_lagrange = lagrange_puntos(x_g_t[::n], y_g_t[::n], 0.01, n)
        graficar_trayectoria(df_real['x'], df_real['y'], x_g_t[::n], y_g_t[::n], x_lagrange, y_lagrange, titulo=f"Trayectoria vs Lagrange {len(x_g_t[::n])-1} nodos")

    """ Parte 2 """
    # Splines
    spline = []
    label_sp = []
    for n in var:
        x_spline_0, y_spline_0 = cubic_spline(x_g_t[::n], y_g_t[::n], trayectorias_col_0[::n])
        spline.append([x_spline_0, y_spline_0])
        label_sp.append(f'Spline {n} nodos')


    estilos_sp =  [
        # Nodos 11: Base. La línea más ancha. Naranja semi-transparente de fondo.
        # Es la que más se debe desviar en las curvas cerradas.
        {'linewidth': 6, 'color': '#FF8000', 'linestyle': '-', 'alpha': 0.5},   

        # Nodos 51: Intermedia. Línea verde de guiones (dashed), grosor medio.
        # Se tiene que ver cómo "cabalga" sobre el naranja.
        {'linewidth': 3.5, 'color': '#00B300', 'linestyle': '--'},                

        # Nodos 101: Top. Violeta eléctrico, de puntitos (:), pero MÁS ANCHO.
        # Al ser punteado deja ver el verde por los huecos, pero con zorder superior.
        {'linewidth': 3, 'color': '#BF00FF', 'linestyle': ':'}                  
    ]
    graficar(df_real, x_g_t[::10], y_g_t[::10], [spline[0][0], spline[1][0], spline[2][0]], [spline[0][1], spline[1][1], spline[2][1]], textos_labels=label_sp, titulo=f"Trayectoria vs Splines naturales", estilos=estilos_sp)  # Puntos para el scatter plot

    """ Parte 3 """
    ruido(df_real)
    
    

main()


