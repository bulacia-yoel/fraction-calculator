"""
Main view.

This module contains the graphical interface of the application.
It uses Tkinter to display the calculator, comparator, sorter,
results, errors, and operation history.
"""

import tkinter as tk
from tkinter import ttk

from controllers.fraction_controller import FractionController


class MainView:
    """
    Main graphical interface for the fraction calculator project.

    This class represents the View in the MVC architecture.
    It does not perform mathematical operations directly.
    """

    def __init__(self):
        """Initialize the main window and its components."""
        self.controller = FractionController()

        self.window = tk.Tk()
        self.window.title("Calculadora de Fracciones")
        self.window.geometry("820x680")
        self.window.resizable(False, False)
        self.window.configure(bg="#f4f1ee")

        self.first_fraction_entry = None
        self.second_fraction_entry = None
        self.result_label = None
        self.mixed_label = None
        self.decimal_label = None
        self.compare_label = None
        self.sort_entry = None
        self.sort_result_label = None
        self.history_listbox = None

        self._configure_styles()
        self._create_widgets()

    def _configure_styles(self):
        """Configure visual styles for the interface."""
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Main.TFrame",
            background="#f4f1ee",
        )

        style.configure(
            "Card.TFrame",
            background="#ffffff",
            relief="flat",
        )

        style.configure(
            "Title.TLabel",
            background="#f4f1ee",
            foreground="#2f2f2f",
            font=("Arial", 22, "bold"),
        )

        style.configure(
            "Subtitle.TLabel",
            background="#f4f1ee",
            foreground="#666666",
            font=("Arial", 11),
        )

        style.configure(
            "CardTitle.TLabel",
            background="#ffffff",
            foreground="#2f2f2f",
            font=("Arial", 14, "bold"),
        )

        style.configure(
            "Text.TLabel",
            background="#ffffff",
            foreground="#333333",
            font=("Arial", 10),
        )

        style.configure(
            "Result.TLabel",
            background="#ffffff",
            foreground="#1f2937",
            font=("Arial", 12, "bold"),
        )

        style.configure(
            "Error.TLabel",
            background="#ffffff",
            foreground="#b91c1c",
            font=("Arial", 11, "bold"),
        )

        style.configure(
            "TButton",
            font=("Arial", 10, "bold"),
            padding=8,
            background="#ddd6d0",
            foreground="#2f2f2f",
        )

        style.map(
            "TButton",
            background=[("active", "#c8beb7")],
        )

    def _create_widgets(self):
        """Create and organize all interface widgets."""
        main_frame = ttk.Frame(self.window, style="Main.TFrame")
        main_frame.pack(fill="both", expand=True, padx=24, pady=20)

        self._create_header(main_frame)
        self._create_calculator_card(main_frame)
        self._create_sorter_card(main_frame)
        self._create_history_card(main_frame)

    def _create_header(self, parent):
        """Create the application header."""
        title = ttk.Label(
            parent,
            text="Calculadora de Fracciones",
            style="Title.TLabel",
        )
        title.pack(anchor="w")

        subtitle = ttk.Label(
            parent,
            text=(
                "Calculadora, comparador y ordenador de fracciones "

            ),
            style="Subtitle.TLabel",
        )
        subtitle.pack(anchor="w", pady=(2, 16))

    def _create_calculator_card(self, parent):
        """Create the calculator and comparator section."""
        card = ttk.Frame(parent, style="Card.TFrame")
        card.pack(fill="x", pady=(0, 16), ipady=12)

        title = ttk.Label(
            card,
            text="Operaciones con Fracciones",
            style="CardTitle.TLabel",
        )
        title.pack(anchor="w", padx=18, pady=(14, 8))

        input_frame = ttk.Frame(card, style="Card.TFrame")
        input_frame.pack(fill="x", padx=18, pady=6)

        self._create_fraction_inputs(input_frame)
        self._create_operation_buttons(card)
        self._create_result_labels(card)

    def _create_fraction_inputs(self, parent):
        """Create input fields for the two fractions."""
        first_label = ttk.Label(
            parent,
            text="Primera fracción:",
            style="Text.TLabel",
        )
        first_label.grid(row=0, column=0, sticky="w", padx=(0, 8))

        self.first_fraction_entry = ttk.Entry(parent, width=20)
        self.first_fraction_entry.grid(row=1, column=0, padx=(0, 18))

        second_label = ttk.Label(
            parent,
            text="Segunda fracción:",
            style="Text.TLabel",
        )
        second_label.grid(row=0, column=1, sticky="w", padx=(0, 8))

        self.second_fraction_entry = ttk.Entry(parent, width=20)
        self.second_fraction_entry.grid(row=1, column=1, padx=(0, 18))

        hint_label = ttk.Label(
            parent,
            text="Ejemplo: 1/2, 3/4, -5/6 o 8",
            style="Text.TLabel",
        )
        hint_label.grid(row=1, column=2, sticky="w")

    def _create_operation_buttons(self, parent):
        """Create arithmetic and comparison buttons."""
        button_frame = ttk.Frame(parent, style="Card.TFrame")
        button_frame.pack(anchor="w", padx=18, pady=12)

        operations = ["+", "-", "*", "/"]

        for operator in operations:
            button = ttk.Button(
                button_frame,
                text=operator,
                command=lambda op=operator: self._calculate(op),
                width=8,
            )
            button.pack(side="left", padx=(0, 8))

        compare_button = ttk.Button(
            button_frame,
            text="Comparar",
            command=self._compare,
            width=12,
        )
        compare_button.pack(side="left", padx=(8, 8))

        clear_button = ttk.Button(
            button_frame,
            text="Limpiar",
            command=self._clear_calculator,
            width=10,
        )
        clear_button.pack(side="left")

    def _create_result_labels(self, parent):
        """Create labels used to show calculation results."""
        self.result_label = ttk.Label(
            parent,
            text="Resultado: -",
            style="Result.TLabel",
        )
        self.result_label.pack(anchor="w", padx=18, pady=(4, 2))

        self.mixed_label = ttk.Label(
            parent,
            text="Número mixto: -",
            style="Text.TLabel",
        )
        self.mixed_label.pack(anchor="w", padx=18, pady=2)

        self.decimal_label = ttk.Label(
            parent,
            text="Decimal: -",
            style="Text.TLabel",
        )
        self.decimal_label.pack(anchor="w", padx=18, pady=2)

        self.compare_label = ttk.Label(
            parent,
            text="Comparación: -",
            style="Text.TLabel",
        )
        self.compare_label.pack(anchor="w", padx=18, pady=(2, 10))

    def _create_sorter_card(self, parent):
        """Create the fraction sorter section."""
        card = ttk.Frame(parent, style="Card.TFrame")
        card.pack(fill="x", pady=(0, 16), ipady=12)

        title = ttk.Label(
            card,
            text="Ordenador de Fracciones",
            style="CardTitle.TLabel",
        )
        title.pack(anchor="w", padx=18, pady=(14, 8))

        instruction = ttk.Label(
            card,
            text="Ingrese fracciones separadas por comas.",
            style="Text.TLabel",
        )
        instruction.pack(anchor="w", padx=18)

        self.sort_entry = ttk.Entry(card, width=80)
        self.sort_entry.pack(anchor="w", padx=18, pady=(6, 10))

        button_frame = ttk.Frame(card, style="Card.TFrame")
        button_frame.pack(anchor="w", padx=18)

        ascending_button = ttk.Button(
            button_frame,
            text="Ordenar de menor a mayor",
            command=lambda: self._sort_fractions(False),
        )
        ascending_button.pack(side="left", padx=(0, 8))

        descending_button = ttk.Button(
            button_frame,
            text="Ordenar de mayor a menor",
            command=lambda: self._sort_fractions(True),
        )
        descending_button.pack(side="left", padx=(0, 8))

        clear_button = ttk.Button(
            button_frame,
            text="Limpiar ordenador",
            command=self._clear_sorter,
        )
        clear_button.pack(side="left")

        self.sort_result_label = ttk.Label(
            card,
            text="Fracciones ordenadas: -",
            style="Result.TLabel",
        )
        self.sort_result_label.pack(anchor="w", padx=18, pady=(12, 10))

    def _create_history_card(self, parent):
        """Create the operation history section."""
        card = ttk.Frame(parent, style="Card.TFrame")
        card.pack(fill="both", expand=True, ipady=12)

        title = ttk.Label(
            card,
            text="Historial de Operaciones",
            style="CardTitle.TLabel",
        )
        title.pack(anchor="w", padx=18, pady=(14, 8))

        self.history_listbox = tk.Listbox(
            card,
            height=8,
            bg="#fafafa",
            fg="#2f2f2f",
            font=("Arial", 10),
            relief="flat",
            highlightthickness=1,
            highlightbackground="#ddd6d0",
        )
        self.history_listbox.pack(fill="both", expand=True, padx=18, pady=6)

        clear_button = ttk.Button(
            card,
            text="Limpiar historial",
            command=self._clear_history,
        )
        clear_button.pack(anchor="e", padx=18, pady=(4, 12))

    def _calculate(self, operator):
        """
        Send calculation data to the controller and show the result.

        Args:
            operator (str): Arithmetic operator selected by the user.
        """
        first_text = self.first_fraction_entry.get()
        second_text = self.second_fraction_entry.get()

        response = self.controller.calculate(
            first_text,
            second_text,
            operator,
        )

        if response["success"]:
            self.result_label.configure(
                text=f"Resultado: {response['result']}",
                style="Result.TLabel",
            )
            self.mixed_label.configure(
                text=f"Número mixto: {response['mixed_number']}",
            )
            self.decimal_label.configure(
                text=f"Decimal: {response['decimal']}",
            )
            self.compare_label.configure(text="Comparación: -")
            self._add_to_history(response["operation"])
        else:
            self._show_calculator_error(response["error"])

    def _compare(self):
        """Compare two fractions using the controller."""
        first_text = self.first_fraction_entry.get()
        second_text = self.second_fraction_entry.get()

        response = self.controller.compare(first_text, second_text)

        if response["success"]:
            self.compare_label.configure(
                text=f"Comparación: {response['result']}",
                style="Result.TLabel",
            )
        else:
            self._show_calculator_error(response["error"])

    def _sort_fractions(self, descending):
        """
        Sort fractions using the controller.

        Args:
            descending (bool): Defines the sorting direction.
        """
        text = self.sort_entry.get()

        response = self.controller.order_fractions(
            text,
            descending=descending,
        )

        if response["success"]:
            self.sort_result_label.configure(
                text=f"Fracciones ordenadas: {response['result']}",
                style="Result.TLabel",
            )
            self._add_to_history(
                f"Fracciones ordenadas: {response['result']}"
            )
        else:
            self.sort_result_label.configure(
                text=f"Error: {response['error']}",
                style="Error.TLabel",
            )

    def _show_calculator_error(self, message):
        """
        Show an error message in the calculator section.

        Args:
            message (str): Error message to display.
        """
        self.result_label.configure(
            text=f"Error: {message}",
            style="Error.TLabel",
        )
        self.mixed_label.configure(text="Número mixto: -")
        self.decimal_label.configure(text="Decimal: -")
        self.compare_label.configure(text="Comparación: -")

    def _add_to_history(self, text):
        """
        Add a text item to the operation history.

        Args:
            text (str): Text to add to the history list.
        """
        self.history_listbox.insert(tk.END, text)

    def _clear_calculator(self):
        """Clear calculator inputs and result labels."""
        self.first_fraction_entry.delete(0, tk.END)
        self.second_fraction_entry.delete(0, tk.END)

        self.result_label.configure(
            text="Resultado: -",
            style="Result.TLabel",
        )
        self.mixed_label.configure(text="Número mixto: -")
        self.decimal_label.configure(text="Decimal: -")
        self.compare_label.configure(text="Comparación: -")

    def _clear_sorter(self):
        """Clear sorter input and result label."""
        self.sort_entry.delete(0, tk.END)

        self.sort_result_label.configure(
            text="Fracciones ordenadas: -",
            style="Result.TLabel",
        )

    def _clear_history(self):
        """Clear the operation history."""
        self.history_listbox.delete(0, tk.END)

    def run(self):
        """Run the Tkinter main loop."""
        self.window.mainloop()
