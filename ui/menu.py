from excepciones import FacturacionError
from gestor.gestor_facturacion import GestorFacturacion
from gestor.operaciones_caja import OperacionesCaja
from modelos.entidades import DetalleItem


class MenuConsola:
    def __init__(self) -> None:
        self.gestor = GestorFacturacion()
        self.caja = OperacionesCaja(self.gestor)

    def iniciar(self) -> None:
        while True:
            self._mostrar_cabecera()
            opcion = input("Seleccione una opción (1-6): ").strip()

            try:
                if opcion == "1":
                    self._opcion_registrar()
                elif opcion == "2":
                    self._opcion_emitir()
                elif opcion == "3":
                    self._opcion_buscar()
                elif opcion == "4":
                    self._opcion_dar_de_baja()
                elif opcion == "5":
                    self._opcion_listar_y_cierre()
                elif opcion == "6":
                    print("\nSaliendo del sistema. ¡Hasta pronto!")
                    break
                else:
                    print("\n[ERROR] Opción inválida. Elija un número del 1 al 6.")
            except FacturacionError as e:
                print(f"\n[ERROR DE NEGOCIO] {e}")
            except ValueError:
                print("\n[ERROR - ValueError] Entrada inválida: ingrese un valor numérico correcto.")
            except NotImplementedError as e:
                print(f"\n[PENDIENTE DE IMPLEMENTACIÓN] {e}")

    def _mostrar_cabecera(self) -> None:
        print("\n" + "=" * 62)
        print("   SISTEMA DE GESTIÓN DE COMPROBANTES - CONTASOFT PERÚ S.A.C.")
        print("=" * 62)
        print("1. Registrar Cliente / Producto")
        print("2. Emitir Comprobante (Boleta / Factura)")
        print("3. Buscar Comprobante por Serie y Número")
        print("4. Dar de Baja / Anular Comprobante")
        print("5. Listar Comprobantes y Cierre de Caja")
        print("6. Salir del Sistema")
        print("=" * 62)

    def _opcion_registrar(self) -> None:
        print("\n--- [OPCIÓN 1: REGISTRO DE CLIENTE Y PRODUCTO] ---")
        tipo = input("Tipo de registro (1: Cliente / 2: Producto): ").strip()

        if tipo == "1":
            documento = input("Ingrese RUC (11 dígitos) o DNI (8 dígitos): ").strip()
            nombre = input("Ingrese Nombre o Razón Social: ").strip()
            self.gestor.registrar_cliente(documento, nombre)
            print("[OK] Cliente registrado correctamente en el padrón.")
        elif tipo == "2":
            codigo = input("Ingrese código de producto (ej. P001): ").strip().upper()
            nombre = input("Ingrese nombre del producto: ").strip()
            precio = float(input("Ingrese precio unitario (S/): ").strip())
            self.gestor.registrar_producto(codigo, nombre, precio)
            print("[OK] Producto registrado correctamente en el catálogo.")
        else:
            print("[ERROR] Seleccione 1 para Cliente o 2 para Producto.")

    def _opcion_emitir(self) -> None:
        print("\n--- [OPCIÓN 2: EMISIÓN DE COMPROBANTE Y CÁLCULO] ---")
        tipo = input("Tipo de comprobante (1: Boleta / 2: Factura): ").strip()
        documento = input("Documento del cliente (DNI para Boleta / RUC para Factura): ").strip()
        cliente = self.gestor.obtener_cliente(documento)

        items: list[DetalleItem] = []
        while True:
            codigo = input("Código de producto (o 'FIN' para continuar): ").strip().upper()
            if codigo == "FIN":
                break
            producto = self.gestor.obtener_producto(codigo)
            cantidad = int(input("Cantidad: ").strip())
            items.append(DetalleItem(producto, cantidad))

            # HU10: Opción de modificar/revisar ítems antes de confirmar emisión
            mod = input("¿Desea quitar el último ítem ingresado? (S/N): ").strip().upper()
            if mod == "S" and items:
                items.pop()
                print("[INFO] Último ítem retirado antes de la emisión.")

        # HU01: Registro de pago antes de generar el comprobante
        metodo_pago = input("Método de pago (1: Efectivo / 2: Yape-Plin / 3: Tarjeta): ").strip()
        mapa_pagos = {"1": "Efectivo", "2": "Yape/Plin", "3": "Tarjeta"}
        pago_elegido = mapa_pagos.get(metodo_pago, "Efectivo")

        confirmar = input(f"¿Confirmar pago ({pago_elegido}) y emitir comprobante? (S/N): ").strip().upper()
        if confirmar != "S":
            print("[INFO] Emisión cancelada antes de confirmarse.")
            return

        comprobante = self.gestor.emitir_comprobante(tipo, cliente.documento, items, pago_elegido)
        print("-" * 55)
        print(comprobante.generar_resumen())
        print("-" * 55)

    def _opcion_buscar(self) -> None:
        print("\n--- [OPCIÓN 3: BÚSQUEDA DE COMPROBANTE] ---")
        serie_numero = input("Ingrese serie y número a buscar (ej. F001-0001): ").strip().upper()
        comp = self.caja.buscar_comprobante(serie_numero)
        print(
            f"[RESULTADO] {comp.serie_numero} | {comp.tipo_comprobante()} | "
            f"Doc: {comp.cliente.documento} | Total: S/ {comp.total:,.2f} | Estado: {comp.estado}"
        )

    def _opcion_dar_de_baja(self) -> None:
        print("\n--- [OPCIÓN 4: BAJA / ANULACIÓN DE COMPROBANTE] ---")
        serie_numero = input("Ingrese serie y número a dar de baja: ").strip().upper()
        print("Motivos frecuentes: 1. Error en digitación | 2. Devolución | 3. Otro")
        motivo_opt = input("Seleccione motivo (1-3): ").strip()
        if motivo_opt == "1":
            motivo = "Error en digitación de cantidad o datos"
        elif motivo_opt == "2":
            motivo = "Devolución total de mercadería"
        else:
            motivo = input("Especifique el motivo de baja: ").strip()

        comp = self.caja.anular_comprobante(serie_numero, motivo)
        print(f"[OK] Comprobante {comp.serie_numero} cambiado a estado: {comp.estado}")
        print(f"[INFO] Se descontó S/ {comp.total:,.2f} del saldo acumulado de caja.")

    def _opcion_listar_y_cierre(self) -> None:
        print("\n--- [OPCIÓN 5: LISTADO GENERAL Y CIERRE DE CAJA] ---")
        comprobantes = self.caja.listar_comprobantes()
        if not comprobantes:
            print("No existen comprobantes emitidos aún.")
            return

        print(f"{'SERIE-NRO':<12} {'TIPO':<10} {'DOC. CLIENTE':<14} {'TOTAL':<12} {'ESTADO':<10}")
        print("-" * 62)
        for c in comprobantes:
            print(
                f"{c.serie_numero:<12} {c.tipo_comprobante():<10} "
                f"{c.cliente.documento:<14} S/ {c.total:>8,.2f} {c.estado:<10}"
            )
        print("-" * 62)

        resumen = self.caja.calcular_cierre_caja()
        print(f"Total Bruto Emitido : S/ {resumen['total_bruto']:>10,.2f}")
        print(f"Total Descuento Baja: S/ {resumen['total_bajas']:>10,.2f}")
        print(f"SALDO NETO EN CAJA  : S/ {resumen['saldo_neto']:>10,.2f}")
