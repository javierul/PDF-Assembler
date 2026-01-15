PDF Assembler v1.0 📄⚖️

PDF Assembler es una solución de escritorio diseñada para la digitalización, alineación y procesamiento por lotes de documentos y libros impresos.

Está diseñada para admitir documentos escaneados desde un alimentador automático (ADF) siguiendo un patrón específico: archivos A_xx.jpg en sentido creciente para los anversos y R_xx.jpg en sentido decreciente para los reversos. Gracias a esto, el taco de folios escaneado por el anverso simplemente se puede girar en su eje vertical (en A4, el lado largo) para escanear el reverso; la aplicación se encargará de barajarlos, tratarlos y unirlos en un PDF único de forma ordenada.

Desarrollado bajo la premisa de la eficiencia y la preservación digital, este software automatiza el flujo de trabajo desde la preparación de imágenes hasta la creación de archivos PDF/A con OCR de alta precisión.

    Nota: Se recomienda activar la función de alineado automático en el escáner al usar el ADF. Aunque el algoritmo de la aplicación corrige la inclinación de la hoja, en determinados escenarios de baja calidad o mucho ruido, el apoyo del hardware garantiza un resultado óptimo.

Preparación de archivos (Caso de uso: Multifuncionales Brother)

Esta aplicación ha sido diseñada optimizando el flujo de trabajo de los equipos Brother. A continuación, se muestra cómo configurar la generación de los archivos JPG:

<img width="713" height="368" alt="imagen" src="https://github.com/user-attachments/assets/dd314015-91d9-4980-889e-05737defe9c0" />


<img width="572" height="512" alt="imagen" src="https://github.com/user-attachments/assets/721ffc60-9403-4900-88d6-d3fbc9e2570e" />


<img width="543" height="317" alt="imagen" src="https://github.com/user-attachments/assets/f5ecf035-8237-4064-a612-c61a4b609bff" />


<img width="445" height="468" alt="imagen" src="https://github.com/user-attachments/assets/6352a798-3728-4613-9e0e-e51cbcf2afc4" />


En la configuración del prefijo, utilizaremos "A" para los Anversos (orden creciente) y "R" para los Reversos. De esta forma, los reversos se generarán desde el último folio hasta el primero, permitiendo que el programa los intercale correctamente con sus anversos correspondientes.
✨ Características Principales

    Alineación Geométrica Inteligente (v1.0): Algoritmo basado en el análisis de masa de texto y transformadas de Hough para corregir desviaciones en documentos escaneados a altas resoluciones (hasta 1200 DPI).

    Procesado Modular: Panel de control intuitivo que permite activar o desactivar funciones de deskew, limpieza de fondo, mejora de contraste y binarización.

    Motor OCR Integrado: Generación de capas de texto buscable mediante Tesseract OCR y optimización para el estándar de archivo a largo plazo PDF/A.

    Arquitectura Híbrida: Soporta ejecución mediante interfaz gráfica (GUI) moderna basada en CustomTkinter y ejecución automatizada mediante línea de comandos (CLI).

    Gestión de Rutas: Integración total con las variables de entorno de Windows, organizando los proyectos en carpetas dedicadas dentro de los documentos del usuario.

🚀 Instalación y Uso
Requisitos del Sistema

    Windows 10 o superior.

    Tesseract OCR y Ghostscript (instalados automáticamente por el asistente).

Instalación

    Descarga los archivos PDF_Assembler.py e install.bat.

    Ejecuta install.bat como administrador.

    El asistente creará las carpetas, configurará las variables de entorno del sistema e instalará todas las dependencias necesarias de forma automática.

Modo Comandos (CLI)

Para integrar el ensamblador en scripts automatizados:
Bash

pdf_assembler --folios 50 --deskew --ocr

🛠️ Tecnologías Utilizadas

    Python 3.10+

    OpenCV: Procesamiento de visión artificial para alineación.

    Pillow (PIL): Manipulación y mejora de imágenes.

    OCRmyPDF & Tesseract: Motores de reconocimiento óptico de caracteres.

    CustomTkinter: Interfaz de usuario moderna y adaptativa.

📜 Licencia

Este proyecto está bajo la Licencia GNU General Public License v3.0. "Creemos que el conocimiento debe compartirse. La libertad de estudiar, modificar y redistribuir el software es fundamental para el progreso tecnológico y la transparencia en la gestión documental."
