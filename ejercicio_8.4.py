
"""Ejercicio 8.4 - Administrador de nómina empresarial."""

import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog


TIPOS_CARGO = ["Directivo", "Estratégico", "Operativo"]


# ======================== MODELO ========================

class Trabajador:
    def __init__(self, nombres, apellidos, puesto, sexo, valor_diario,
                 dias_laborados, ingresos_extra, salud, pension):
        self.nombres = nombres
        self.apellidos = apellidos
        self.puesto = puesto
        self.sexo = sexo
        self.valor_diario = valor_diario
        self.dias_laborados = dias_laborados
        self.ingresos_extra = ingresos_extra
        self.salud = salud
        self.pension = pension

    def obtener_pago(self):
        return (
            self.valor_diario * self.dias_laborados
            + self.ingresos_extra
            - self.salud
            - self.pension
        )


class AdministradorNomina:
    def __init__(self):
        self.registros = []

    def registrar(self, trabajador):
        self.registros.append(trabajador)

    def total_empresa(self):
        return sum(persona.obtener_pago() for persona in self.registros)

    def exportar(self, directorio):
        ubicacion = os.path.join(directorio, "Nomina.txt")

        with open(ubicacion, "w", encoding="utf-8") as archivo:
            archivo.write("REPORTE GENERAL DE NOMINA\n")
            archivo.write("-" * 45 + "\n")

            for posicion, persona in enumerate(self.registros, start=1):
                archivo.write(f"\nREGISTRO {posicion}\n")
                archivo.write(f"Nombres: {persona.nombres}\n")
                archivo.write(f"Apellidos: {persona.apellidos}\n")
                archivo.write(f"Puesto: {persona.puesto}\n")
                archivo.write(f"Genero: {persona.sexo}\n")
                archivo.write(f"Pago diario: ${persona.valor_diario:,.2f}\n")
                archivo.write(f"Dias laborados: {persona.dias_laborados}\n")
                archivo.write(f"Ingresos extra: ${persona.ingresos_extra:,.2f}\n")
                archivo.write(f"Salud: ${persona.salud:,.2f}\n")
                archivo.write(f"Pension: ${persona.pension:,.2f}\n")
                archivo.write(f"Pago mensual: ${persona.obtener_pago():,.2f}\n")

            archivo.write("\n" + "-" * 45)
            archivo.write(
                f"\nTOTAL EMPRESA: ${self.total_empresa():,.2f}\n"
            )

        return ubicacion


# ======================== FORMULARIO DE REGISTRO ========================

class RegistroTrabajador(tk.Toplevel):
    def __init__(self, ventana, administrador):
        super().__init__(ventana)

        self.administrador = administrador

        self.title("Registro de trabajador")
        self.geometry("590x530")
        self.resizable(False, False)
        self.transient(ventana)
        self.grab_set()
        self.configure(bg="#F3F0F7")

        # Variables del formulario
        self.nombre_var = tk.StringVar()
        self.apellido_var = tk.StringVar()
        self.sexo_var = tk.StringVar(value="Masculino")
        self.puesto_var = tk.StringVar(value="Operativo")
        self.pago_var = tk.StringVar()
        self.dias_var = tk.IntVar(value=30)
        self.extra_var = tk.StringVar(value="0")
        self.salud_var = tk.StringVar(value="0")
        self.pension_var = tk.StringVar(value="0")

        # Encabezado
        encabezado = tk.Frame(self, bg="#49345F", height=65)
        encabezado.pack(fill="x")

        tk.Label(
            encabezado,
            text="NUEVO EMPLEADO",
            font=("Segoe UI", 16, "bold"),
            bg="#49345F",
            fg="white"
        ).pack(pady=17)

        # Área principal
        contenido = tk.Frame(self, bg="#F3F0F7", padx=16, pady=12)
        contenido.pack(fill="both", expand=True)

        # Primera sección: datos personales
        personal = tk.LabelFrame(
            contenido,
            text=" Información personal ",
            font=("Segoe UI", 10, "bold"),
            bg="#F3F0F7",
            fg="#49345F",
            padx=12,
            pady=8
        )
        personal.pack(fill="x", pady=5)

        tk.Label(
            personal,
            text="Apellidos:",
            bg="#F3F0F7"
        ).grid(row=0, column=0, sticky="w", pady=5)

        ttk.Entry(
            personal,
            textvariable=self.apellido_var,
            width=27
        ).grid(row=0, column=1, padx=8, pady=5)

        tk.Label(
            personal,
            text="Nombres:",
            bg="#F3F0F7"
        ).grid(row=1, column=0, sticky="w", pady=5)

        ttk.Entry(
            personal,
            textvariable=self.nombre_var,
            width=27
        ).grid(row=1, column=1, padx=8, pady=5)

        tk.Label(
            personal,
            text="Género:",
            bg="#F3F0F7"
        ).grid(row=2, column=0, sticky="w", pady=5)

        opciones_sexo = tk.Frame(personal, bg="#F3F0F7")
        opciones_sexo.grid(row=2, column=1, sticky="w")

        ttk.Radiobutton(
            opciones_sexo,
            text="Masculino",
            value="Masculino",
            variable=self.sexo_var
        ).pack(side="left")

        ttk.Radiobutton(
            opciones_sexo,
            text="Femenino",
            value="Femenino",
            variable=self.sexo_var
        ).pack(side="left", padx=10)

        # Segunda sección: información económica
        economica = tk.LabelFrame(
            contenido,
            text=" Información laboral y económica ",
            font=("Segoe UI", 10, "bold"),
            bg="#F3F0F7",
            fg="#49345F",
            padx=12,
            pady=8
        )
        economica.pack(fill="x", pady=6)

        tk.Label(
            economica,
            text="Cargo:",
            bg="#F3F0F7"
        ).grid(row=0, column=0, sticky="w", pady=5)

        ttk.Combobox(
            economica,
            textvariable=self.puesto_var,
            values=TIPOS_CARGO,
            state="readonly",
            width=24
        ).grid(row=0, column=1, padx=8, pady=5)

        campos = [
            ("Días trabajados:", self.dias_var),
            ("Salario por día:", self.pago_var),
            ("Otros ingresos:", self.extra_var),
            ("Descuento de salud:", self.salud_var),
            ("Aporte de pensión:", self.pension_var)
        ]

        for fila, (etiqueta, variable) in enumerate(campos, start=1):
            tk.Label(
                economica,
                text=etiqueta,
                bg="#F3F0F7"
            ).grid(row=fila, column=0, sticky="w", pady=4)

            if etiqueta == "Días trabajados:":
                ttk.Spinbox(
                    economica,
                    from_=1,
                    to=31,
                    textvariable=variable,
                    width=10
                ).grid(row=fila, column=1, sticky="w", padx=8)
            else:
                ttk.Entry(
                    economica,
                    textvariable=variable,
                    width=27
                ).grid(row=fila, column=1, sticky="w", padx=8)

        # Botones
        acciones = tk.Frame(contenido, bg="#F3F0F7")
        acciones.pack(pady=10)

        ttk.Button(
            acciones,
            text="Registrar empleado",
            command=self.registrar
        ).pack(side="left", padx=7)

        ttk.Button(
            acciones,
            text="Cancelar",
            command=self.destroy
        ).pack(side="left", padx=7)

    def convertir_numero(self, variable, etiqueta):
        try:
            numero = float(variable.get().replace(",", "."))

            if numero < 0:
                raise ValueError

            return numero

        except ValueError:
            raise ValueError(
                f"El campo {etiqueta} debe contener un número "
                "mayor o igual a cero."
            )

    def registrar(self):
        try:
            nombres = self.nombre_var.get().strip()
            apellidos = self.apellido_var.get().strip()

            if not nombres or not apellidos:
                raise ValueError(
                    "Debe ingresar los nombres y apellidos."
                )

            dias = int(self.dias_var.get())

            if dias < 1 or dias > 31:
                raise ValueError(
                    "Los días trabajados deben estar entre 1 y 31."
                )

            nuevo = Trabajador(
                nombres,
                apellidos,
                self.puesto_var.get(),
                self.sexo_var.get(),
                self.convertir_numero(self.pago_var, "salario diario"),
                dias,
                self.convertir_numero(self.extra_var, "otros ingresos"),
                self.convertir_numero(self.salud_var, "salud"),
                self.convertir_numero(self.pension_var, "pensión")
            )

        except (ValueError, tk.TclError) as error:
            messagebox.showerror(
                "Error en el registro",
                str(error) if str(error) else "Revise los datos ingresados.",
                parent=self
            )
            return

        self.administrador.registrar(nuevo)

        messagebox.showinfo(
            "Registro exitoso",
            f"Empleado registrado: {nuevo.nombres} {nuevo.apellidos}",
            parent=self
        )

        continuar = messagebox.askyesno(
            "Nuevo registro",
            "¿Desea registrar otro trabajador?",
            parent=self
        )

        if continuar:
            self.limpiar_formulario()
        else:
            self.destroy()

    def limpiar_formulario(self):
        self.nombre_var.set("")
        self.apellido_var.set("")
        self.sexo_var.set("Masculino")
        self.puesto_var.set("Operativo")
        self.pago_var.set("")
        self.dias_var.set(30)
        self.extra_var.set("0")
        self.salud_var.set("0")
        self.pension_var.set("0")


# ======================== CONSULTA DE NÓMINA ========================

class ResumenNomina(tk.Toplevel):
    def __init__(self, ventana, administrador):
        super().__init__(ventana)

        self.title("Resumen de pagos")
        self.geometry("650x390")
        self.minsize(550, 330)
        self.transient(ventana)

        self.configure(bg="#F3F0F7")

        encabezado = tk.Frame(self, bg="#49345F", pady=12)
        encabezado.pack(fill="x")

        tk.Label(
            encabezado,
            text="RESUMEN GENERAL DE NÓMINA",
            font=("Segoe UI", 14, "bold"),
            bg="#49345F",
            fg="white"
        ).pack()

        zona_tabla = ttk.Frame(self, padding=12)
        zona_tabla.pack(fill="both", expand=True)

        columnas = ("pago", "empleado", "cargo")

        tabla = ttk.Treeview(
            zona_tabla,
            columns=columnas,
            show="headings"
        )

        tabla.heading("pago", text="Sueldo mensual")
        tabla.heading("empleado", text="Nombre del empleado")
        tabla.heading("cargo", text="Cargo")

        tabla.column("pago", width=150, anchor="e")
        tabla.column("empleado", width=260, anchor="w")
        tabla.column("cargo", width=140, anchor="center")

        barra = ttk.Scrollbar(
            zona_tabla,
            orient="vertical",
            command=tabla.yview
        )

        tabla.configure(yscrollcommand=barra.set)

        tabla.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")

        for persona in administrador.registros:
            tabla.insert(
                "",
                tk.END,
                values=(
                    f"${persona.obtener_pago():,.2f}",
                    f"{persona.nombres} {persona.apellidos}",
                    persona.puesto
                )
            )

        pie = tk.Frame(self, bg="#E5DCEC", pady=12)
        pie.pack(fill="x")

        tk.Label(
            pie,
            text=f"TOTAL A PAGAR: ${administrador.total_empresa():,.2f}",
            font=("Segoe UI", 12, "bold"),
            bg="#E5DCEC",
            fg="#49345F"
        ).pack()


# ======================== VENTANA DE INICIO ========================

class AplicacionNomina(tk.Tk):
    def __init__(self):
        super().__init__()

        self.administrador = AdministradorNomina()

        self.title("Administración de nómina")
        self.geometry("510x370")
        self.resizable(False, False)
        self.configure(bg="#49345F")

        self.eval("tk::PlaceWindow . center")

        self.crear_estilos()
        self.crear_menu()
        self.crear_contenido()

    def crear_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "TButton",
            font=("Segoe UI", 10),
            padding=9,
            background="#DCCFE8",
            foreground="#38284B"
        )

        estilo.map(
            "TButton",
            background=[("active", "#C4B0D7")]
        )

    def crear_menu(self):
        barra = tk.Menu(self)

        menu_archivo = tk.Menu(barra, tearoff=0)

        menu_archivo.add_command(
            label="Registrar trabajador",
            command=self.abrir_registro
        )

        menu_archivo.add_command(
            label="Ver nómina",
            command=self.mostrar_resumen
        )

        menu_archivo.add_command(
            label="Exportar información",
            command=self.guardar_reporte
        )

        menu_archivo.add_separator()
        menu_archivo.add_command(label="Cerrar", command=self.destroy)

        barra.add_cascade(label="Administración", menu=menu_archivo)
        self.config(menu=barra)

    def crear_contenido(self):
        cabecera = tk.Frame(self, bg="#49345F", pady=24)
        cabecera.pack(fill="x")

        tk.Label(
            cabecera,
            text="GESTIÓN DE PERSONAL",
            font=("Segoe UI", 20, "bold"),
            bg="#49345F",
            fg="white"
        ).pack()

        tk.Label(
            cabecera,
            text="Sistema de registro y liquidación de empleados",
            font=("Segoe UI", 9),
            bg="#49345F",
            fg="#E0D5EC"
        ).pack(pady=5)

        panel = tk.Frame(
            self,
            bg="#F3F0F7",
            padx=35,
            pady=18
        )
        panel.pack(fill="both", expand=True)

        tk.Label(
            panel,
            text="Seleccione una operación",
            font=("Segoe UI", 12, "bold"),
            bg="#F3F0F7",
            fg="#49345F"
        ).pack(pady=(0, 12))

        ttk.Button(
            panel,
            text="Registrar nuevo empleado",
            command=self.abrir_registro
        ).pack(fill="x", pady=4)

        ttk.Button(
            panel,
            text="Consultar nómina mensual",
            command=self.mostrar_resumen
        ).pack(fill="x", pady=4)

        ttk.Button(
            panel,
            text="Guardar reporte en archivo",
            command=self.guardar_reporte
        ).pack(fill="x", pady=4)

    def abrir_registro(self):
        RegistroTrabajador(self, self.administrador)

    def comprobar_registros(self):
        if not self.administrador.registros:
            messagebox.showwarning(
                "No hay información",
                "Primero debe registrar al menos un empleado.",
                parent=self
            )
            return False

        return True

    def mostrar_resumen(self):
        if self.comprobar_registros():
            ResumenNomina(self, self.administrador)

    def guardar_reporte(self):
        if not self.comprobar_registros():
            return

        directorio = filedialog.askdirectory(
            title="Seleccione dónde guardar el reporte"
        )

        if not directorio:
            return

        try:
            archivo = self.administrador.exportar(directorio)

            messagebox.showinfo(
                "Reporte generado",
                f"El archivo se guardó correctamente:\n{archivo}",
                parent=self
            )

        except OSError as error:
            messagebox.showerror(
                "Error al guardar",
                f"No fue posible crear el archivo:\n{error}",
                parent=self
            )


# ======================== INICIO DEL PROGRAMA ========================

if __name__ == "__main__":
    programa = AplicacionNomina()
    programa.mainloop()
