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

def main():
    L = 1000
    mediciones_L = mediciones / L
    sensores_L = sensores / L

    x3, y3 = sensores_L[2]
    coords = []
    tol = 1e-6
    # semillas
    x = [(1.0, 0.0), (50.0, 49.0), (-45.0, -44.0)]
    x = x/L
    i = 0; j = 0
    for x_n, y_n in x:
      print("\n------ Semilla", j, '--------\n')
      j+=1
      for d1, d2, d3 in mediciones_L:
          # Resuelvo la 'misma' ecuacion pero con dist d diferentes, pq se va alejando
          x_n, y_n = newton([d1, d2], np.array([x_n, y_n]), sensores_L, [0, 1], tol)

          dist_d3_obs = np.linalg.norm(np.array([x_n - x3, y_n - y3]) )

          print(f"(iter {i}): error de: {x_n} e {y_n}",abs(d3 - dist_d3_obs))
          i += 1
          if abs(d3 - dist_d3_obs) < 0.5: # cuanta tol 0.000001
              coords.append((x_n * L, y_n * L))
          else:
              y_n = - y_n
              x_n, y_n = newton([d1, d2], np.array([x_n, y_n]), sensores_L, [0, 1], tol)
              coords.append((x_n * L, y_n * L))
          print("El dron se encuentra en las coord: ", x_n, y_n, '\n')
      #tu función newton calcula la posición del dron para ese instante de tiempo y actualiza x_n e y_n

main()