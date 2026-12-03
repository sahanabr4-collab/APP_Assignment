class Printer:
    def __init__(self, capacity, color_mode, printer_type):
        self.capacity = capacity
        self.color_mode = color_mode
        self.printer_type = printer_type
    def display(self):
        print(f"Capacity: {self.capacity} pages/min, Mode: {self.color_mode}, Type: {self.printer_type}")

if __name__ == "__main__":
    printer1 = Printer(20, "Color", "Inkjet")
    printer2 = Printer(35, "Monochrome", "Laser")
    printer3 = Printer(25, "Color", "Laser")
    for printer in (printer1, printer2, printer3):
        printer.display()
        print("Object identity:", id(printer))
