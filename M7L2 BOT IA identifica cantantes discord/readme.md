# 🤖 Discord Image Classifier Bot

Este es un bot de Discord desarrollado en **Python** que utiliza un modelo de **TensorFlow Lite** para clasificar imágenes enviadas por los usuarios en tiempo real.

## 🚀 Características
* **Clasificación en tiempo real:** Usa el comando `!check` junto a una imagen adjunta.
* **Inferencia Ligera:** Implementa `tf.lite.Interpreter` para un consumo bajo de recursos.
* **Preprocesamiento Automático:** Redimensiona y convierte las imágenes al formato requerido por el modelo ($224 \times 224$ px).
* **Gestión de Archivos:** Crea automáticamente una carpeta local para procesar las imágenes recibidas.

---

## 🛠️ Requisitos Previos

Asegúrate de tener instalado **Python 3.8+** y las siguientes librerías:

```bash
pip install discord.py tensorflow numpy Pillow
```

## Archivos Necesarios
Para que el bot funcione, debes tener estos dos archivos en la raíz del proyecto:

model.tflite: Tu modelo de IA entrenado.
labels.txt: Un archivo de texto con los nombres de las categorías (una por línea).

## 📂 Estructura del Proyecto
main.py: El código principal del bot.
/images: Carpeta autogenerada donde se guardan temporalmente las fotos para analizar.
model.tflite: El "cerebro" del bot.
labels.txt: Diccionario de etiquetas para los resultados.

## ⚙️ Configuración e Instalación
Obtener un Token: Ve al Discord Developer Portal, crea una aplicación y copia el Bot Token.
Activar Intents: En la sección "Bot" del panel de desarrolladores, activa Message Content Intent.
Configurar el Código:
Abre el archivo de Python y reemplaza la última línea con tu token real
Python
bot.run("TU_TOKEN_AQUÍ")
Ejecutar:

```bash
python nombre_del_archivo.py
```
## 📝 Modo de Uso
Una vez que el bot esté en línea (verás el mensaje Bot conectado como... en la consola):
-Sube una imagen a cualquier canal donde el bot tenga permisos.
-En el comentario de la imagen (o respondiendo a ella), escribe:
!check
El bot responderá con la categoría que la IA ha identificado.

## ⚠️ Notas Técnicas
[!IMPORTANT]
Entrada del Modelo: El código está configurado para modelos que aceptan tensores de entrada de 224x224 píxeles.
Seguridad: No compartas tu archivo con el Token de Discord en repositorios públicos. Se recomienda usar variables de entorno para mayor seguridad.