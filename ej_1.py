import numpy as np

mediciones = np.loadtxt("mediciones_trayectoria.csv", delimiter=",", skiprows=1, usecols=(1, 2, 3)) #el skiprows se salteea la primer fila
sensores = np.loadtxt("sensores.csv", delimiter=",", skiprows=1, usecols=(1, 2))
trayectorias = np.loadtxt("trayectoria_ground_truth.csv", delimiter=",", skiprows=1, usecols=(1,2))

def F(X_n, sensores : list[list[float]], d: list, cant_ecs: list):
    x, y = X_n

    f = [0] * len(cant_ecs)
    for i in range(len(cant_ecs)):
        x_sensor, y_sensor = sensores[cant_ecs[i]]
        f[i] = (x - x_sensor)**2 + (y - y_sensor)**2 - d[i]**2

    return np.array(f)

def jacobiano(X_n, sensores : list[list[float]], cant_ecs):
    x, y = X_n

    j = [0] * len(cant_ecs)
    for i in range(len(cant_ecs)):
        x_sensor, y_sensor = sensores[cant_ecs[i]]
        j[i] = 2*(x - x_sensor), 2*(y - y_sensor)

    return np.array(j)

def newton(d : list[float], X_n, sensores : list[list[float]], cant_ecs : list[int], tol : float, n=100):
    i = 0
    for _ in range(n):
        i += 1
        f = F(X_n, sensores, d, cant_ecs)
        j = jacobiano(X_n, sensores, cant_ecs)

        W_n = np.linalg.solve(j, -f)

        # Obtengo X_n+1
        X_n_sig = W_n + X_n

        error = np.max(np.abs(X_n_sig - X_n))

        if error < tol:
            print("iteraciones de Newton: ", i)
            return X_n_sig[0], X_n_sig[1]

        X_n = X_n_sig

    print("iteraciones de Newton: ", i)
    return X_n[0], X_n[1]
dic_coords = {}
def main():

    x3, y3 = sensores[2]
    tol = 1e-6
    # semillas
    x = np.array([[1.0, 0.0], [50.0, 49.0], [-45.0, -44.0]])
    # x = np.array([[1.0, -15.0]])
    # ¡La última es la semilla malvada!
    i = 0
    for j in range(len(x)):
        print("\n------ Semilla", j, '--------\n')
        x_n = x[j][0]
        y_n = x[j][1]
        coords = []

        # linea de simetría
        m = (sensores[1][1] - sensores[0][1])/(sensores[1][0] - sensores[0][0]) # (y1 - y0)/(x1 - x0)
        b = sensores[1][1] - m * sensores[1][0]

        for d1, d2, d3 in mediciones:
            # Resuelvo la 'misma' ecuacion pero con dist d diferentes, pq se va alejando
            # x_n, y_n = newton([d1, d2], np.array([x_n, y_n]), sensores, [0, 1], tol)

            # dist_d3_obs = np.linalg.norm(np.array([x_n - x3, y_n - y3]) )

            

            # newton para las dos intersecciones
            x_n_0, y_n_0 = newton([d1, d2], np.array([x_n, y_n]), sensores, [0, 1], tol)
            dist_d3_obs_0 = np.linalg.norm(np.array([x_n_0 - x3, y_n_0 - y3]) )

            y_simetria = m*(x_n_0) + b
            y_n_1 = (y_simetria - y_n_0) + y_simetria

            # la otra interseccion está en -y
            x_n_1, y_n_1 = newton([d1, d2], np.array([x_n_0, y_n_1]), sensores, [0, 1], tol)
            dist_d3_obs_1 = np.linalg.norm(np.array([x_n_1 - x3, y_n_1 - y3]) )

            # verifico cual de las dos posiciones aproxima mejor el d3
            if abs(d3 - dist_d3_obs_0) < abs(d3 - dist_d3_obs_1):
                # la primer interseccion es más similar al d3
                dist_d3_obs = dist_d3_obs_0
                x_n, y_n = x_n_0, y_n_0
            else: 
                dist_d3_obs = dist_d3_obs_1
                x_n, y_n = x_n_1, y_n_1

            print(f"(iter {i}): error de d3 de las coordenadas: {x_n} e {y_n} es:",abs(d3 - dist_d3_obs))
            i += 1
            coords.append((x_n, y_n))



            # if abs(d3 - dist_d3_obs) < 0.1: # cuanta tol 0.000001
            #     coords.append((x_n, y_n))

            # else:
            #     y_n = - y_n
            #     x_n, y_n = newton([d1, d2], np.array([x_n, y_n]), sensores, [0, 1], tol)
            #     coords.append((x_n, y_n))
            print("El dron se encuentra en las coord: ", x_n, y_n, '\n')
        #tu función newton calcula la posición del dron para ese instante de tiempo y actualiza x_n e y_n
        dic_coords[f"semilla_{j}"] = coords

    print(dic_coords)
main()