PDF Assembler v1.0 📄⚖️

PDF Assembler es una solución de escritorio diseñada para la digitalización, alineación y procesamiento por lotes de documentos y libros impresos. 
Desarrollado bajo la premisa de la eficiencia y la preservación digital, este software automatiza el flujo de trabajo desde la preparacion de imagenes escaneadas hasta la creación de archivos PDF/A con OCR de alta precisión.

✨ Características Principales

    Alineación Geométrica Inteligente (v1.0): Algoritmo basado en el análisis de masa de texto y transformadas de Hough para corregir desviaciones en documentos escaneados a altas resoluciones (hasta 1200 DPI).

    Procesado Modular: Panel de control intuitivo que permite activar o desactivar funciones de deskew, limpieza de fondo, mejora de contraste y binarización.

    Motor OCR Integrado: Generación de capas de texto buscable mediante Tesseract OCR y optimización para el estándar de archivo a largo plazo PDF/A.

    Arquitectura Híbrida: Soporta ejecución mediante interfaz gráfica (GUI) moderna basada en CustomTkinter y ejecución automatizada mediante línea de comandos (CLI).

    Gestión de Rutas: Integración total con las variables de entorno de Windows, organizando los proyectos en carpetas dedicadas dentro de los documentos del usuario.

🚀 Instalación y Uso

Requisitos del Sistema

    Windows 10 o superior.

    Tesseract OCR y Ghostscript (instalados automáticamente por el asistente de configuración).

Instalación

    Descarga los archivos PDF assembler.py e install.bat y ejecutar el install.bat

    El asistente install.bat creara las carpetas de forma automatizada configurara el sistema e instalara las dependencias necesarias.
    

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

Este proyecto está bajo la Licencia GNU General Public License v3.0.

    "Creemos que el conocimiento debe compartirse. La libertad de estudiar, modificar y redistribuir el software es fundamental para el progreso tecnológico y la transparencia en la gestión documental."

Consulta el archivo LICENSE para más detalles.
🤝 Contribuciones

Las contribuciones son lo que hacen que la comunidad de código abierto sea un lugar increíble para aprender, inspirar y crear. Cualquier contribución que hagas será muy apreciada.

    Haz un Fork del proyecto.

    Crea una rama para tu mejora (git checkout -b feature/MejoraIncreible).

    Haz un Commit de tus cambios (git commit -m 'Add some MejoraIncreible').

    Haz un Push a la rama (git push origin feature/MejoraIncreible).

    Abre un Pull Request.

Desarrollado con compromiso por la preservación digital y el software libre.
