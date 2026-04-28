# 🏰 La Mazmorra Olvidada

Una aventura de texto por consola desarrollada en Python. El jugador toma decisiones que determinan su camino a través de una mazmorra llena de peligros, objetos y un dragón final.

---

## 📦 Librería externa utilizada

**colorama** (`pip install colorama`)

Permite imprimir texto con colores en la consola de forma sencilla y compatible con Windows, Linux y Mac. En este proyecto se usa para:

- Colorear la narración según el tipo de evento (rojo = peligro, verde = éxito, amarillo = objeto encontrado, cian = opciones e interfaz).
- Crear los marcos decorativos del título y los separadores.
- Mejorar la legibilidad y la experiencia del jugador durante la partida.

---

## ⚙️ Instalación de dependencias

Asegúrate de tener Python 3.8 o superior instalado. Luego, en la carpeta del proyecto, ejecuta:

```bash
pip install -r requirements.txt
```

Esto instalará `colorama` automáticamente.

---

## ▶️ Cómo ejecutar la aplicación

Desde la carpeta raíz del proyecto:

```bash
python main.py
```

---

## 🗂️ Estructura del proyecto

```
B03_NombreApellidos/
│
├── main.py         → Punto de entrada. Lanza el juego y gestiona la repetición.
├── juego.py        → Flujo principal: conecta escenas y gestiona inicio/fin.
├── escenas.py      → Todas las escenas del juego como funciones independientes.
├── jugador.py      → Clase Jugador: vida, inventario y métodos relacionados.
├── utils.py        → Funciones auxiliares: colores, pausas, entrada del usuario.
├── requirements.txt
└── README.md
```

---

## 🎮 Funcionamiento general

1. El jugador introduce su nombre al iniciar la partida.
2. Avanza por escenas eligiendo opciones numeradas en cada una.
3. Sus decisiones afectan su vida, su inventario y el camino que toma.
4. Hay dos rutas principales (camino iluminado / camino oscuro) que convergen en la sala final.
5. El objetivo es escapar de la mazmorra derrotando o esquivando al dragón final.
6. Al terminar, puede elegir jugar otra partida.

### Módulos estándar utilizados

- **`random`**: genera daño aleatorio en combates y determina si ciertos eventos ocurren o no.
- **`time`**: introduce pausas entre fragmentos de narración para dar ritmo a la historia.

### Control de errores

- La función `pedir_opcion()` en `utils.py` valida que el jugador escriba un número dentro del rango válido. Si escribe letras o un número incorrecto, muestra un mensaje de error y vuelve a pedir la entrada.
- La función `pantalla_inicio()` en `juego.py` no acepta un nombre vacío.
- El bucle principal de `juego.py` comprueba que la clave de escena devuelta existe en el mapa de escenas antes de ejecutarla.

---

## 📋 Requisitos

- Python 3.8+
- colorama 0.4.6
