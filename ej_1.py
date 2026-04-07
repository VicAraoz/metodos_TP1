import numpy as np

mediciones = np.loadtxt("mediciones_trayectoria.csv", delimiter=",", skiprows=1, usecols=(1, 2, 3)) #el skiprows se salteea la primer fila
sensores = np.loadtxt("sensores.csv", delimiter=",", skiprows=1, usecols=(1, 2))
trayectorias = np.loadtxt("trayectoria_ground_truth.csv", delimiter=",", skiprows=1, usecols=(1,2))

# def F(X_n, sensores : list[list[float]], d1 : float, d2 : float):
#     x, y = X_n
#     # sensores de la estación
#     x1, y1 = sensores[0]
#     x2, y2 = sensores[1]

#     return np.array([(x - x1)**2 + (y - y1)**2 + - d1**2, (x - x2)**2 + (y - y2)**2 + - d2**2])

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

    for _ in range(n):
        f = F(X_n, sensores, d, cant_ecs)
        j = jacobiano(X_n, sensores, cant_ecs)
        # print("f:", f)
        # print("j:", j)

        # Resuelvo el sistema, el cual obtengo W_n = X_n+1 - X_n
        if(len(cant_ecs) == 1):
            W_n = - f[0] / j[0][0]
            W_n = np.array([W_n, 0.0])
        else: 
            W_n = np.linalg.solve(j, -f)
        # print("W_N: ", W_n)

        # Obtengo X_n+1
        X_n_sig = W_n + X_n
        # print("X_N: ", X_n)
        error = np.max(np.abs(X_n_sig - X_n))

        # print("X_n_sig",X_n_sig)
        
        if error < tol:
            return X_n_sig[0], X_n_sig[1]
        
        X_n = X_n_sig
    # print("X_N: ",X_n)
    return X_n[0], X_n[1]

def main():
    # sensores de la estación
    # x1, y1 = sensores[0]
    # x2, y2 = sensores[1]
    x3, y3 = sensores[2]
    coords = []
    tol = 1e-6
    # semilla n = 0
    x_n = 1.0
    y_n = 0.0
    i = 1
    for d1,d2,d3 in mediciones:
        # Resuelvo la 'misma' ecuacion pero con dist d diferentes, pq se va alejando
        x_n , y_n = newton([d1,d2], np.array([x_n,y_n]), sensores, [0, 1], tol)

        dist_d3_obs = np.linalg.norm(np.array([x_n - x3, y_n - y3]) )

        print(f"error de: {x_n} e {y_n} (iter {i})",abs(d3 - dist_d3_obs))
        i += 1
        if abs(d3 - dist_d3_obs) < tol: # cuanta tol 0.000001
            coords.append((x_n, y_n))
        else:
            # PREGUNTAR SEMILLA 
            y_n = - y_n
            x_n , y_n = newton([d3], np.array([x_n,y_n]), sensores, [2], tol)
            coords.append((x_n, y_n))
        print("El dron se encuentra en las coord: ", x_n, y_n)
    #tu función newton calcula la posición del dron para ese instante de tiempo y actualiza x_n e y_n


main()
