# una foto suelta, para mirar:  $PY uno.py <segundo> salida.png [alto] [muestras]
import sys, time, anima, mesa
t0 = time.time(); e = anima.estado(float(sys.argv[1])); v = e['vista']; e['vista'] = v if isinstance(v, str) else mesa.entre(*v); mesa.monta(e); mesa.rinde(sys.argv[2], int((sys.argv[3:] or [960])[0]), int((sys.argv[4:] or [12])[0])); print('segundos', round(time.time() - t0, 1))
