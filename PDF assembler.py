import os
import sys
import argparse
import configparser
import threading
import time
import subprocess
from pathlib import Path

# Librerías externas necesarias: pip install customtkinter PIL opencv-python img2pdf
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image, ImageEnhance
import cv2
import numpy as np
import img2pdf

# --- CONFIGURACIÓN DE APARIENCIA ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

# ==============================================================================
# GESTIÓN DE RUTAS Y SISTEMA (AUTÓNOMO)
# ==============================================================================
class SystemManager:
    @staticmethod
    def get_paths():
        # Rutas profesionales en variables de entorno de Windows
        appdata_dir = Path(os.environ.get('APPDATA', '')) / "PDFAssembler"
        user_docs = Path(os.environ.get('USERPROFILE', '')) / "Documents" / "PDF Assembler"
        local_temp = Path(os.environ.get('LOCALAPPDATA', '')) / "PDF Assembler" / "Temp"

        paths = {
            "config_dir": appdata_dir,
            "config_file": appdata_dir / "config.ini",
            "input": user_docs / "Entrada",
            "output": user_docs / "Finalizados",
            "temp": local_temp
        }

        # Autocreación de estructura de directorios
        for key, path in paths.items():
            if key != "config_file":
                path.mkdir(parents=True, exist_ok=True)
        return paths

    @staticmethod
    def load_config(paths):
        config = configparser.ConfigParser()
        if not paths["config_file"].exists():
            config["PATHS"] = {
                "input": str(paths["input"]),
                "output": str(paths["output"]),
                "temp": str(paths["temp"])
            }
            with open(paths["config_file"], "w") as f:
                config.write(f)
        else:
            config.read(paths["config_file"])
        return config

# ==============================================================================
# MOTOR DE PROCESAMIENTO V1
# ==============================================================================
class Processor:
    @staticmethod
    def deskew_v11(pil_img):
        cv_img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
        gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
        # Reducción para análisis rápido de masa de texto
        scale = 1500 / float(gray.shape[1])
        small = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
        blur = cv2.medianBlur(small, 5)
        thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]
        coords = np.column_stack(np.where(thresh > 0))
        if len(coords) == 0: return pil_img, 0
        rect = cv2.minAreaRect(coords)
        angle = rect[-1]
        angle = -(90 + angle) if angle < -45 else -angle
        if abs(angle) > 15: angle = 0
        return pil_img.rotate(angle, resample=Image.BICUBIC, expand=True, fillcolor=(255, 255, 255)), angle

    @staticmethod
    def enhance_v11(pil_img):
        enhancer = ImageEnhance.Contrast(pil_img)
        img = enhancer.enhance(1.4)
        return ImageEnhance.Brightness(img).enhance(1.1)

# ==============================================================================
# INTERFAZ GRÁFICA
# ==============================================================================
class PDFAssemblerGUI(ctk.CTk):
    def __init__(self, config, paths):
        super().__init__()
        self.config = config
        self.paths = paths
        
        self.title("PDF Assembler v1.0")
        self.geometry("850x720")
        
        # Tabs
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(padx=20, pady=20, fill="both", expand=True)
        self.tab_proc = self.tabview.add("Panel de Control")
        self.tab_conf = self.tabview.add("Configuración de Rutas")

        self.setup_proc_ui()
        self.setup_conf_ui()

    def setup_proc_ui(self):
        ctk.CTkLabel(self.tab_proc, text="Ensamblado de Libros", font=("Segoe UI", 18, "bold")).pack(pady=15)
        
        self.ent_folios = ctk.CTkEntry(self.tab_proc, width=180, placeholder_text="Folios totales")
        self.ent_folios.pack(pady=10)

        # Switches
        self.sw_deskew = ctk.CTkSwitch(self.tab_proc, text="Alinear Imágenes (Deskew v1)"); self.sw_deskew.pack(pady=5); self.sw_deskew.select()
        self.sw_clean = ctk.CTkSwitch(self.tab_proc, text="Mejora de imagen"); self.sw_clean.pack(pady=5); self.sw_clean.select()
        self.sw_ocr = ctk.CTkSwitch(self.tab_proc, text="OCR"); self.sw_ocr.pack(pady=5)
        self.sw_pdfa = ctk.CTkSwitch(self.tab_proc, text="PDF/A"); self.sw_pdfa.pack(pady=5)

        self.btn_run = ctk.CTkButton(self.tab_proc, text="EJECUTAR PROCESO", command=self.start_thread, height=45, font=("Segoe UI", 14, "bold"))
        self.btn_run.pack(pady=25)

        self.lbl_status = ctk.CTkLabel(self.tab_proc, text="Sistema en espera..."); self.lbl_status.pack()
        self.progress = ctk.CTkProgressBar(self.tab_proc, width=500); self.progress.pack(pady=10); self.progress.set(0)
        self.lbl_eta = ctk.CTkLabel(self.tab_proc, text="ETA: --:--"); self.lbl_eta.pack()

    def setup_conf_ui(self):
        # Campos de rutas leídos del config
        self.var_in = ctk.StringVar(value=self.config["PATHS"]["input"])
        self.var_out = ctk.StringVar(value=self.config["PATHS"]["output"])
        self.var_tmp = ctk.StringVar(value=self.config["PATHS"]["temp"])

        for lbl, var in [("Entrada (JPGs)", self.var_in), ("Salida (PDF)", self.var_out), ("Temporal", self.var_tmp)]:
            ctk.CTkLabel(self.tab_conf, text=lbl, font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=50, pady=(10,0))
            ctk.CTkEntry(self.tab_conf, textvariable=var, width=650).pack(pady=5)

        ctk.CTkButton(self.tab_conf, text="Guardar Cambios", fg_color="#28a745", command=self.save_settings).pack(pady=30)

    def save_settings(self):
        self.config["PATHS"] = {"input": self.var_in.get(), "output": self.var_out.get(), "temp": self.var_tmp.get()}
        with open(self.paths["config_file"], "w") as f:
            self.config.write(f)
        messagebox.showinfo("v1.0", "Configuración actualizada correctamente.")

    def start_thread(self):
        if not self.ent_folios.get().isdigit():
            messagebox.showerror("Error", "Indique el número de folios.")
            return
        self.btn_run.configure(state="disabled")
        threading.Thread(target=self.process_logic, daemon=True).start()

    def process_logic(self):
        try:
            folios = int(self.ent_folios.get())
            total_imgs = folios * 2
            start_t = time.time()
            in_dir = Path(self.var_in.get())
            out_dir = Path(self.var_out.get())
            tmp_dir = Path(self.var_tmp.get())
            
            print(f"\n>>> INICIO DE PROCESADO: {time.strftime('%H:%M:%S')}")
            print(f"[*] Origen: {in_dir}")
            
            processed_paths = []
            for i in range(1, folios + 1):
                # Lógica Notarial: Anverso (A) y Reverso (R) en orden inverso
                lote = [(f"A_{i:02d}.jpg", "Cara"), (f"R_{folios - i + 1:02d}.jpg", "Dorso")]
                
                for nombre, tipo in lote:
                    ruta_img = in_dir / nombre
                    if not ruta_img.exists():
                        print(f"[!] Faltante: {nombre}")
                        continue

                    print(f"[@] Procesando {nombre}...", end="\r")
                    
                    with Image.open(ruta_img) as img:
                        if self.sw_deskew.get():
                            img, ang = Processor.deskew_v11(img)
                        if self.sw_clean.get():
                            img = Processor.enhance_v11(img)
                        
                        t_path = tmp_dir / f"proc_{nombre}"
                        img.save(t_path, "JPEG", quality=95)
                        processed_paths.append(str(t_path))

                    # Actualización de UI
                    curr = len(processed_paths)
                    pct = curr / total_imgs
                    elapsed = time.time() - start_t
                    eta = (elapsed / curr) * (total_imgs - curr) if curr > 0 else 0
                    self.after(0, self.update_ui, pct, curr, total_imgs, eta)

            print(f"\n[*] Imágenes listas: {len(processed_paths)}. Ensamblando...")
            self.after(0, lambda: self.lbl_status.configure(text="Generando PDF..."))
            
            # PDF Base
            out_pdf = out_dir / "Libro_Ensamblado.pdf"
            with open(out_pdf, "wb") as f:
                f.write(img2pdf.convert(processed_paths))
            
            # OCR Motor
            if self.sw_ocr.get():
                print("[*] Iniciando motor OCR...")
                self.after(0, lambda: self.lbl_status.configure(text="Ejecutando OCR..."))
                final_pdf = out_dir / "Libro_Final_OCR.pdf"
                cmd = ["ocrmypdf", "--language", "spa", "--rotate-pages", "--deskew", str(out_pdf), str(final_pdf)]
                if self.sw_pdfa.get(): cmd.insert(3, "--output-type"); cmd.insert(4, "pdfa")
                subprocess.run(cmd, check=True)
                os.remove(out_pdf)
                print(f"[OK] Archivo Final OCR: {final_pdf}")

            print(">>> PROCESO FINALIZADO CON ÉXITO\n")
            self.after(0, lambda: messagebox.showinfo("v1.0", "Libro ensamblado con éxito."))

        except Exception as e:
            print(f"\n[ERROR] {e}")
            self.after(0, lambda: messagebox.showerror("Error", str(e)))
        finally:
            self.after(0, lambda: self.btn_run.configure(state="normal"))

    def update_ui(self, pct, cur, tot, eta):
        self.progress.set(pct)
        self.lbl_status.configure(text=f"Procesando: {cur} / {tot}")
        m, s = divmod(int(eta), 60)
        self.lbl_eta.configure(text=f"ETA: {m:02d}:{s:02d} | {int(pct*100)}%")

# ==============================================================================
# MAIN
# ==============================================================================
if __name__ == "__main__":
    paths = SystemManager.get_paths()
    config = SystemManager.load_config(paths)
    
    # Soporte CLI básico
    parser = argparse.ArgumentParser()
    parser.add_argument("--folios", type=int)
    args = parser.parse_args()

    if args.folios:
        print(f"Modo Comando: {args.folios} folios detectados.")
        # Aquí llamarías a una función CLI pura si fuera necesario
    else:
        app = PDFAssemblerGUI(config, paths)
        app.mainloop()
