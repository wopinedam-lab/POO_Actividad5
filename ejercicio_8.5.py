
"""Ejercicio 8.5 - Sistema de control hotelero."""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime, date


FORMATO_FECHA = "%Y-%m-%d"


def validar_fecha(valor):
    try:
        return datetime.strptime(valor.strip(), FORMATO_FECHA).date()
    except ValueError:
        return None


# ======================== MODELO ========================

class PersonaHospedada:
    def __init__(self, nombre, apellido, cedula):
        self.nombre = nombre
        self.apellido = apellido
        self.cedula = cedula

    def nombre_identificado(self):
        return f"{self.nombre} {self.apellido}"


class UnidadHotel:
    def __init__(self, numero, valor):
        self.numero = numero
        self.valor = valor
        self.ocupante = None
        self.ingreso = None

    @property
    def disponible(self):
        return self.ocupante is None

    def registrar_ocupacion(self, persona, fecha):
        self.ocupante = persona
        self.ingreso = fecha

    def cerrar_ocupacion(self):
        self.ocupante = None
        self.ingreso = None

    def dias_hospedados(self, fecha_final):
        return (fecha_final - self.ingreso).days

    def cuenta_total(self, fecha_final):
        return self.dias_hospedados(fecha_final) * self.valor


class ControlHotel:
    def __init__(self):
        self.unidades = [
            UnidadHotel(i, 120000 if i <= 5 else 160000)
            for i in range(1, 11)
        ]

    def encontrar_unidad(self, numero):
        for unidad in self.unidades:
            if unidad.numero == numero:
                return unidad
        return None


# ======================== VENTANA PRINCIPAL ========================

class InicioHotel(tk.Tk):
    def __init__(self):
        super().__init__()

        self.control = ControlHotel()

        self.title("Control Hotelero")
        self.geometry("500x340")
        self.resizable(False, False)
        self.configure(bg="#172B4D")

        self.crear_estilos()
        self.crear_menu()
        self.crear_inicio()

        self.eval("tk::PlaceWindow . center")

    def crear_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "TButton",
            font=("Segoe UI", 10),
            padding=8,
            background="#DCE8F5",
            foreground="#172B4D"
        )

        estilo.map(
            "TButton",
            background=[("active", "#B8D0E8")]
        )

        estilo.configure(
            "TLabel",
            font=("Segoe UI", 10),
            foreground="#263B57",
            background="#F1F5FA"
        )

    def crear_menu(self):
        menu = tk.Menu(self)
        operaciones = tk.Menu(menu, tearoff=0)

        operaciones.add_command(
            label="Administrar habitaciones",
            command=self.abrir_habitaciones
        )

        operaciones.add_command(
            label="Procesar salida",
            command=self.buscar_salida
        )

        operaciones.add_separator()
        operaciones.add_command(label="Salir", command=self.destroy)

        menu.add_cascade(label="Opciones", menu=operaciones)
        self.config(menu=menu)

    def crear_inicio(self):
        encabezado = tk.Frame(self, bg="#172B4D", pady=22)
        encabezado.pack(fill="x")

        tk.Label(
            encabezado,
            text="HOTEL CENTRAL",
            font=("Segoe UI", 23, "bold"),
            bg="#172B4D",
            fg="#FFFFFF"
        ).pack()

        tk.Label(
            encabezado,
            text="Administración y control de hospedaje",
            font=("Segoe UI", 10),
            bg="#172B4D",
            fg="#C6D8EC"
        ).pack(pady=5)

        contenido = tk.Frame(self, bg="#F1F5FA", padx=30, pady=20)
        contenido.pack(fill="both", expand=True)

        tk.Label(
            contenido,
            text="Panel de operaciones",
            font=("Segoe UI", 13, "bold"),
            bg="#F1F5FA",
            fg="#172B4D"
        ).pack(pady=(0, 12))

        ttk.Button(
            contenido,
            text="Consultar disponibilidad",
            command=self.abrir_habitaciones
        ).pack(fill="x", pady=5)

        ttk.Button(
            contenido,
            text="Registrar salida de huésped",
            command=self.buscar_salida
        ).pack(fill="x", pady=5)

    def abrir_habitaciones(self):
        VentanaUnidades(self, self.control)

    def buscar_salida(self):
        numero = simpledialog.askinteger(
            "Salida de huésped",
            "Ingrese el número de habitación:",
            parent=self,
            minvalue=1,
            maxvalue=10
        )

        if numero is None:
            return

        unidad = self.control.encontrar_unidad(numero)

        if unidad is None:
            messagebox.showerror("Error", "Habitación inexistente.")
        elif unidad.disponible:
            messagebox.showerror(
                "Sin ocupantes",
                "La habitación seleccionada está libre."
            )
        else:
            VentanaCierre(self, unidad)


# ======================== HABITACIONES ========================

class VentanaUnidades(tk.Toplevel):
    def __init__(self, ventana, control):
        super().__init__(ventana)

        self.ventana = ventana
        self.control = control

        self.title("Disponibilidad de habitaciones")
        self.resizable(False, False)
        self.transient(ventana)
        self.configure(bg="#F1F5FA")

        encabezado = tk.Frame(self, bg="#263F60", pady=12)
        encabezado.pack(fill="x")

        tk.Label(
            encabezado,
            text="HABITACIONES DEL HOTEL",
            font=("Segoe UI", 14, "bold"),
            bg="#263F60",
            fg="white"
        ).pack()

        tk.Label(
            self,
            text="Seleccione una habitación para realizar el registro.",
            bg="#F1F5FA",
            fg="#52677F",
            font=("Segoe UI", 9)
        ).pack(pady=12)

        panel = tk.Frame(self, bg="#F1F5FA", padx=12)
        panel.pack()

        for indice, unidad in enumerate(control.unidades):
            estado = "DISPONIBLE" if unidad.disponible else "OCUPADA"

            fondo = "#DCE8F5" if unidad.disponible else "#C5CED9"
            letra = "#173B63" if unidad.disponible else "#45566B"

            tarjeta = tk.Frame(
                panel,
                bg=fondo,
                width=145,
                height=88,
                highlightbackground="#AABBD0",
                highlightthickness=1
            )
            tarjeta.grid(
                row=indice // 3,
                column=indice % 3,
                padx=5,
                pady=5
            )
            tarjeta.grid_propagate(False)

            tk.Label(
                tarjeta,
                text=f"Habitación {unidad.numero}",
                font=("Segoe UI", 10, "bold"),
                bg=fondo,
                fg=letra
            ).pack(pady=(9, 2))

            tk.Label(
                tarjeta,
                text=f"${unidad.valor:,.0f} / día",
                font=("Segoe UI", 9),
                bg=fondo,
                fg=letra
            ).pack()

            tk.Button(
                tarjeta,
                text=estado,
                font=("Segoe UI", 8, "bold"),
                bg=fondo,
                fg=letra,
                relief="flat",
                cursor="hand2",
                command=lambda u=unidad: self.seleccionar(u)
            ).pack(pady=3)

        ttk.Button(
            self,
            text="Cerrar ventana",
            command=self.destroy
        ).pack(pady=13)

    def seleccionar(self, unidad):
        if not unidad.disponible:
            messagebox.showerror(
                "Habitación ocupada",
                "Esta habitación ya tiene un huésped.",
                parent=self
            )
            return

        self.destroy()
        VentanaIngreso(self.ventana, unidad)


# ======================== REGISTRO DE HUÉSPED ========================

class VentanaIngreso(tk.Toplevel):
    def __init__(self, ventana, unidad):
        super().__init__(ventana)

        self.unidad = unidad

        self.title("Nuevo registro")
        self.resizable(False, False)
        self.transient(ventana)
        self.grab_set()
        self.configure(bg="#F1F5FA")

        self.cedula_var = tk.StringVar()
        self.apellido_var = tk.StringVar()
        self.nombre_var = tk.StringVar()
        self.fecha_var = tk.StringVar(
            value=date.today().strftime(FORMATO_FECHA)
        )

        titulo = tk.Frame(self, bg="#263F60", pady=12)
        titulo.pack(fill="x")

        tk.Label(
            titulo,
            text=f"REGISTRO DE HABITACIÓN {unidad.numero}",
            font=("Segoe UI", 12, "bold"),
            bg="#263F60",
            fg="white"
        ).pack()

        formulario = ttk.Frame(self, padding=20)
        formulario.pack()

        ttk.Label(
            formulario,
            text=f"Tarifa por noche: ${unidad.valor:,.0f}"
        ).grid(row=0, column=0, columnspan=2, pady=(0, 14), sticky="w")

        campos = [
            ("Documento:", self.cedula_var),
            ("Apellidos:", self.apellido_var),
            ("Nombres:", self.nombre_var),
            ("Fecha de ingreso:", self.fecha_var)
        ]

        for fila, (texto, variable) in enumerate(campos, start=1):
            ttk.Label(
                formulario,
                text=texto
            ).grid(row=fila, column=0, sticky="w", pady=7)

            ttk.Entry(
                formulario,
                textvariable=variable,
                width=27
            ).grid(row=fila, column=1, padx=(12, 0), pady=7)

        ttk.Button(
            formulario,
            text="Confirmar hospedaje",
            command=self.guardar_persona
        ).grid(row=5, column=0, columnspan=2, pady=(15, 0), sticky="ew")

    def guardar_persona(self):
        cedula = self.cedula_var.get().strip()
        apellido = self.apellido_var.get().strip()
        nombre = self.nombre_var.get().strip()
        fecha = validar_fecha(self.fecha_var.get())

        if not all([cedula, apellido, nombre, self.fecha_var.get().strip()]):
            messagebox.showerror(
                "Datos faltantes",
                "Complete todos los espacios.",
                parent=self
            )
            return

        if fecha is None:
            messagebox.showerror(
                "Fecha inválida",
                "La fecha debe tener el formato AAAA-MM-DD.",
                parent=self
            )
            return

        if not cedula.isdigit():
            messagebox.showerror(
                "Documento inválido",
                "Ingrese solamente números en el documento.",
                parent=self
            )
            return

        persona = PersonaHospedada(nombre, apellido, cedula)
        self.unidad.registrar_ocupacion(persona, fecha)

        messagebox.showinfo(
            "Registro completado",
            f"Se registró a {persona.nombre_identificado()} "
            f"en la habitación {self.unidad.numero}.",
            parent=self
        )

        self.destroy()


# ======================== FINALIZAR HOSPEDAJE ========================

class VentanaCierre(tk.Toplevel):
    def __init__(self, ventana, unidad):
        super().__init__(ventana)

        self.unidad = unidad
        self.fecha_calculada = None
        self.total = 0

        self.title("Finalización de hospedaje")
        self.resizable(False, False)
        self.transient(ventana)
        self.grab_set()
        self.configure(bg="#F1F5FA")

        self.salida_var = tk.StringVar()

        principal = ttk.Frame(self, padding=18)
        principal.pack()

        ttk.Label(
            principal,
            text="RESUMEN DE CUENTA",
            font=("Segoe UI", 13, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=(0, 15))

        informacion = [
            ("Habitación:", unidad.numero),
            ("Valor diario:", f"${unidad.valor:,.0f}"),
            ("Fecha de ingreso:", unidad.ingreso.strftime(FORMATO_FECHA)),
            ("Huésped:", unidad.ocupante.nombre_identificado())
        ]

        for fila, (nombre, valor) in enumerate(informacion, start=1):
            ttk.Label(
                principal,
                text=nombre
            ).grid(row=fila, column=0, sticky="w", padx=5, pady=5)

            ttk.Label(
                principal,
                text=str(valor)
            ).grid(row=fila, column=1, sticky="w", padx=10, pady=5)

        ttk.Separator(principal).grid(
            row=5, column=0, columnspan=2, sticky="ew", pady=12
        )

        ttk.Label(
            principal,
            text="Fecha de salida (AAAA-MM-DD):"
        ).grid(row=6, column=0, sticky="w", pady=6)

        entrada = ttk.Entry(
            principal,
            textvariable=self.salida_var,
            width=19
        )
        entrada.grid(row=6, column=1, padx=8)
        entrada.bind("<KeyRelease>", self.verificar_fecha)

        self.resultado = ttk.Label(
            principal,
            text="Esperando fecha de salida..."
        )
        self.resultado.grid(
            row=7, column=0, columnspan=2, pady=13
        )

        acciones = ttk.Frame(principal)
        acciones.grid(row=8, column=0, columnspan=2, pady=8)

        self.boton_calcular = ttk.Button(
            acciones,
            text="Consultar cuenta",
            state="disabled",
            command=self.calcular_cuenta
        )
        self.boton_calcular.pack(side="left", padx=5)

        self.boton_cerrar = ttk.Button(
            acciones,
            text="Finalizar",
            state="disabled",
            command=self.confirmar_salida
        )
        self.boton_cerrar.pack(side="left", padx=5)

    def verificar_fecha(self, evento=None):
        fecha = validar_fecha(self.salida_var.get())

        if fecha is not None and fecha > self.unidad.ingreso:
            self.fecha_calculada = fecha
            self.boton_calcular.config(state="normal")
        else:
            self.fecha_calculada = None
            self.boton_calcular.config(state="disabled")
            self.boton_cerrar.config(state="disabled")
            self.resultado.config(text="Ingrese una fecha válida.")

    def calcular_cuenta(self):
        dias = self.unidad.dias_hospedados(self.fecha_calculada)
        self.total = self.unidad.cuenta_total(self.fecha_calculada)

        self.resultado.config(
            text=f"Total de días: {dias}\n"
                 f"Valor a pagar: ${self.total:,.0f}"
        )

        self.boton_cerrar.config(state="normal")

    def confirmar_salida(self):
        self.unidad.cerrar_ocupacion()

        messagebox.showinfo(
            "Salida finalizada",
            f"La habitación {self.unidad.numero} "
            "ahora se encuentra disponible.",
            parent=self
        )

        self.destroy()


# ======================== EJECUCIÓN ========================

if __name__ == "__main__":
    aplicacion = InicioHotel()
    aplicacion.mainloop()
